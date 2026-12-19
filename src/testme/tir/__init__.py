from __future__ import annotations

import ast
import copy
from typing import Any

from testme.api import Diagnostic, Location, TranslationResult

BUILTIN_CLASSES = frozenset({"Path"})
MAX_UNPACK = 4
MAX_COMP_GENERATORS = 2

IGNORED_IMPORT_ROOTS = frozenset({"testme", "json", "pathlib"})

EXCEPTION_TYPES = {
    "ValueError": "valueError",
    "TypeError": "typeError",
    "KeyError": "keyError",
    "IndexError": "indexError",
    "ZeroDivisionError": "zeroDivisionError",
    "RecursionError": "recursionError",
    "AttributeError": "attributeError",
}

CATCH_ALL_EXCEPTIONS = frozenset({"Exception", "BaseException"})


class _Unsupported(Exception):
    """A construct outside the modeled subset; reported as a TM1004 diagnostic."""

PURE_BUILTINS = frozenset(
    {
        "abs",
        "all",
        "any",
        "bool",
        "dict",
        "divmod",
        "enumerate",
        "filter",
        "float",
        "frozenset",
        "int",
        "isinstance",
        "len",
        "list",
        "map",
        "max",
        "min",
        "pow",
        "range",
        "reversed",
        "round",
        "set",
        "sorted",
        "str",
        "sum",
        "tuple",
        "zip",
    }
)

PURE_METHODS = frozenset(
    {
        "count",
        "endswith",
        "find",
        "get",
        "index",
        "items",
        "join",
        "keys",
        "lower",
        "replace",
        "split",
        "startswith",
        "strip",
        "upper",
        "values",
    }
)

PATH_METHOD_NAMES = frozenset(
    {
        "as_posix",
        "is_absolute",
        "is_relative_to",
        "joinpath",
        "relative_to",
        "with_name",
        "with_stem",
        "with_suffix",
    }
)

DISCARDABLE_CALLS = frozenset({"print"})

FORBIDDEN_CALLS = frozenset(
    {
        "__import__",
        "breakpoint",
        "compile",
        "delattr",
        "eval",
        "exec",
        "exit",
        "getattr",
        "globals",
        "hash",
        "id",
        "input",
        "iter",
        "locals",
        "next",
        "open",
        "print",
        "quit",
        "setattr",
        "vars",
    }
)

FORBIDDEN_NODES: tuple[tuple[type[ast.AST], str, str], ...] = (
    (ast.AsyncFunctionDef, "TM1001", "async functions are not supported"),
    (ast.Global, "TM1002", "global mutation is not pure"),
    (ast.Nonlocal, "TM1002", "nonlocal mutation is not pure"),
    (ast.Yield, "TM1001", "generators are not supported"),
    (ast.YieldFrom, "TM1001", "generators are not supported"),
    (ast.Await, "TM1001", "await is not supported"),
    (ast.AsyncFor, "TM1001", "async is not supported"),
    (ast.AsyncWith, "TM1001", "async is not supported"),
    (ast.Lambda, "TM1001", "lambdas are not supported in v1"),
    (ast.Match, "TM1001", "match statements are not supported"),
    (ast.Delete, "TM1002", "deletion mutates state"),
    (ast.NamedExpr, "TM1001", "assignment expressions are not supported"),
    (ast.Starred, "TM1001", "starred arguments are not supported"),
)

_BIN_OPS = {
    ast.Add: "add",
    ast.Sub: "sub",
    ast.Mult: "mul",
    ast.FloorDiv: "floordiv",
    ast.Div: "div",
    ast.Mod: "mod",
    ast.Pow: "pow",
    ast.LShift: "lshift",
    ast.RShift: "rshift",
    ast.BitOr: "bitor",
    ast.BitXor: "bitxor",
    ast.BitAnd: "bitand",
}

_UNARY_OPS = {ast.UAdd: "uadd", ast.USub: "usub", ast.Not: "not", ast.Invert: "invert"}

_BOOL_OPS = {ast.And: "and", ast.Or: "or"}

_COMPARE_OPS = {
    ast.Eq: "eq",
    ast.NotEq: "noteq",
    ast.Lt: "lt",
    ast.LtE: "lte",
    ast.Gt: "gt",
    ast.GtE: "gte",
    ast.In: "in",
    ast.NotIn: "notin",
    ast.Is: "is",
    ast.IsNot: "isnot",
}


def _location(filename: str, node: ast.AST) -> Location:
    return Location(
        file=filename,
        line=getattr(node, "lineno", 1),
        column=getattr(node, "col_offset", 0),
    )


def _diagnostic(filename: str, node: ast.AST, code: str, message: str, hint: str | None = None) -> Diagnostic:
    return Diagnostic(code=code, message=message, location=_location(filename, node), hint=hint)


def _dedupe(diagnostics: list[Diagnostic]) -> tuple[Diagnostic, ...]:
    seen: set[tuple[str, Location | None]] = set()
    unique: list[Diagnostic] = []
    for diagnostic in diagnostics:
        key = (diagnostic.code, diagnostic.location)
        if key not in seen:
            seen.add(key)
            unique.append(diagnostic)
    return tuple(unique)


def _is_law_decorator(node: ast.expr) -> bool:
    if isinstance(node, ast.Name):
        return node.id == "law"
    if isinstance(node, ast.Call):
        return _is_law_decorator(node.func)
    return False


def _check_function(node: ast.FunctionDef, defined: set[str], filename: str,
                     methods: set[str] = frozenset()) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []

    for decorator in node.decorator_list:
        if not _is_law_decorator(decorator):
            diagnostics.append(
                _diagnostic(filename, decorator, "TM1007", "only the `law` decorator is supported")
            )

    args = node.args
    if args.vararg is not None or args.kwarg is not None:
        diagnostics.append(
            _diagnostic(filename, node, "TM1001", "*args and **kwargs are not supported")
        )
    if any(not _is_static_default(default) for default in args.defaults) or any(
        default is not None for default in args.kw_defaults
    ):
        diagnostics.append(
            _diagnostic(
                filename,
                node,
                "TM1001",
                "only positional defaults built from literals are supported",
            )
        )

    local_names = {
        arg.arg for arg in [*args.posonlyargs, *args.args, *args.kwonlyargs]
    }
    body_nodes = [child for statement in node.body for child in ast.walk(statement)]

    diagnostics.extend(_check_local_mutation(node, filename))
    diagnostics.extend(_check_local_imports(node, filename, defined))

    for child in body_nodes:
        if isinstance(child, (ast.FunctionDef, ast.Lambda)) and child is not node:
            diagnostics.append(
                _diagnostic(filename, child, "TM1001", "nested functions are not supported")
            )
        for forbidden_type, code, message in FORBIDDEN_NODES:
            if isinstance(child, forbidden_type):
                diagnostics.append(_diagnostic(filename, child, code, message))
        if isinstance(child, ast.Call):
            diagnostics.extend(_check_call(child, defined, local_names, filename, methods))
        if isinstance(child, ast.Attribute) and child.attr.startswith("__") and not child.attr.endswith("__"):
            diagnostics.append(
                _diagnostic(filename, child, "TM1002", "private or dunder attribute access is not allowed")
            )
        if isinstance(child, (ast.For, ast.While)) and child.orelse:
            diagnostics.append(
                _diagnostic(filename, child, "TM1001", "loop else clauses are not supported",
                            hint="move the else branch after the loop")
            )
        if isinstance(child, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
            targets = child.targets if isinstance(child, ast.Assign) else [child.target]
            for target in targets:
                if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name):
                    local_names.add(target.value.id)
                elif isinstance(target, ast.Name):
                    local_names.add(target.id)
                elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
                    local_names.add(target.value.id)
                elif isinstance(target, (ast.Tuple, ast.List)) and all(
                    isinstance(element, ast.Name) for element in target.elts
                ):
                    local_names.update(element.id for element in target.elts)
                    if len(target.elts) > MAX_UNPACK:
                        diagnostics.append(
                            _diagnostic(
                                filename,
                                target,
                                "TM1001",
                                f"unpacking more than {MAX_UNPACK} names is not supported",
                            )
                        )
                elif isinstance(target, (ast.Tuple, ast.List)):
                    diagnostics.append(
                        _diagnostic(
                            filename,
                            target,
                            "TM1001",
                            "only plain names can be unpacked",
                            hint="unpack explicitly: first = call(); a = first[0]; b = first[1]",
                        )
                    )
                else:
                    diagnostics.append(
                        _diagnostic(
                            filename,
                            target,
                            "TM1002",
                            "only name or item assignment is supported (no attribute mutation)",
                            hint="bind the updated value to a new name instead",
                        )
                    )

    return diagnostics


def _check_local_imports(
    node: ast.FunctionDef, filename: str, defined: set[str]
) -> list[Diagnostic]:
    """Reject a local import whose names are used and not defined here.

    An unused local import has no effect on the pure semantics, so it is
    dropped. So is an import of a name the translation already defines (the
    closure carries that function's source under the same name): the alias
    is the identity. Anything else would need the imported module in the
    model and is rejected.
    """
    imported: set[str] = set()
    for child in ast.walk(node):
        if isinstance(child, (ast.Import, ast.ImportFrom)):
            for alias in child.names:
                imported.add((alias.asname or alias.name).split(".")[0])
    loaded = {
        child.id
        for child in ast.walk(node)
        if isinstance(child, ast.Name) and isinstance(child.ctx, ast.Load)
    }
    assigned = {
        target.id
        for child in ast.walk(node)
        if isinstance(child, (ast.Assign, ast.AugAssign, ast.AnnAssign, ast.For))
        for target in (
            child.targets if isinstance(child, ast.Assign)
            else [child.target] if not isinstance(child, ast.For)
            else [child.target]
        )
        if isinstance(target, ast.Name)
    }
    used = sorted(imported & loaded - (defined - assigned))
    if not used:
        return []
    return [
        _diagnostic(
            filename,
            node,
            "TM1006",
            f"local import names {used} are used: imports inside functions are not supported",
            hint="import at module level or inline the value",
        )
    ]


def _check_local_mutation(node: ast.FunctionDef, filename: str) -> list[Diagnostic]:
    """Reject mutation that would escape the local rebinding rewrite.

    `xs.append(v)` compiles to `xs = xs + [v]` and `xs[i] = v` to
    `xs = setItem xs i v`, which are only sound while no other name aliases
    the container and it is not being iterated at the time.
    """
    aliased: set[str] = set()
    iterated: set[str] = set()
    for child in ast.walk(node):
        if isinstance(child, ast.Assign) and len(child.targets) == 1:
            if isinstance(child.targets[0], ast.Name) and isinstance(child.value, ast.Name):
                aliased.add(child.value.id)
        if isinstance(child, ast.For) and isinstance(child.iter, ast.Name):
            iterated.add(child.iter.id)
    allowed = {
        id(statement.value)
        for statement in ast.walk(node)
        if isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Call)
        and isinstance(statement.value.func, ast.Attribute)
        and statement.value.func.attr == "append"
    }
    diagnostics: list[Diagnostic] = []
    mutations: list[tuple[ast.AST, str, bool]] = []
    for child in ast.walk(node):
        if isinstance(child, ast.Call) and isinstance(child.func, ast.Attribute):
            if child.func.attr == "append" and isinstance(child.func.value, ast.Name):
                mutations.append((child, child.func.value.id, id(child) in allowed))
        elif isinstance(child, ast.Assign):
            for target in child.targets:
                if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name):
                    mutations.append((target, target.value.id, True))
    for child, receiver, is_allowed in mutations:
        if not is_allowed:
            diagnostics.append(
                _diagnostic(filename, child, "TM1002", "append is only supported as a statement")
            )
        elif receiver in aliased:
            diagnostics.append(
                _diagnostic(
                    filename,
                    child,
                    "TM1002",
                    f"mutation of aliased container {receiver!r} is not pure",
                    hint="mutate through a single local name only",
                )
            )
        elif receiver in iterated:
            diagnostics.append(
                _diagnostic(
                    filename,
                    child,
                    "TM1002",
                    f"mutation while iterating {receiver!r} is not modeled",
                )
            )
    return diagnostics


def _check_call(node: ast.Call, defined: set[str], local_names: set[str], filename: str,
                methods: set[str] = frozenset()) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []
    func = node.func
    if isinstance(func, ast.Name):
        name = func.id
        if name in DISCARDABLE_CALLS:
            pass
        elif name in FORBIDDEN_CALLS:
            diagnostics.append(
                _diagnostic(filename, node, "TM1002", f"call to impure builtin {name!r} is not allowed")
            )
        elif name in EXCEPTION_TYPES or name in CATCH_ALL_EXCEPTIONS:
            pass
        elif name not in PURE_BUILTINS and name not in defined and name not in local_names:
            diagnostics.append(
                _diagnostic(
                    filename,
                    node,
                    "TM1005",
                    f"unknown callable {name!r}",
                    hint="define it in the same module or use a pure builtin",
                )
            )
    elif isinstance(func, ast.Attribute):
        if func.attr == "append" and isinstance(func.value, ast.Name):
            pass
        elif func.attr in ("dumps", "loads") and isinstance(func.value, ast.Name) and func.value.id == "json":
            pass
        elif func.attr not in PURE_METHODS and func.attr not in methods and func.attr not in PATH_METHOD_NAMES:
            diagnostics.append(
                _diagnostic(
                    filename,
                    node,
                    "TM1002",
                    f"method call {func.attr!r} is not in the pure allowlist",
                )
            )
    else:
        diagnostics.append(
            _diagnostic(filename, node, "TM1001", "only named or method calls are supported")
        )
    for keyword in node.keywords:
        if keyword.arg is None:
            diagnostics.append(
                _diagnostic(filename, node, "TM1001", "**kwargs expansion is not supported")
            )
    return diagnostics


def _expr(node: ast.expr) -> dict[str, Any]:
    if isinstance(node, ast.Constant):
        return {"k": "const", "pytype": type(node.value).__name__, "value": node.value}
    if isinstance(node, ast.Name):
        return {"k": "var", "name": node.id}
    if isinstance(node, ast.Attribute):
        if node.attr.startswith("_"):
            raise _Unsupported("private or dunder attribute access is not allowed")
        return {"k": "getattr", "value": _expr(node.value), "attr": node.attr}
    if isinstance(node, ast.BinOp):
        op = _BIN_OPS.get(type(node.op))
        if op is None:
            raise _Unsupported(f"the binary operator {type(node.op).__name__} is not modeled yet")
        return {
            "k": "binop",
            "op": op,
            "left": _expr(node.left),
            "right": _expr(node.right),
        }
    if isinstance(node, ast.UnaryOp):
        op = _UNARY_OPS.get(type(node.op))
        if op is None:
            raise _Unsupported(f"the unary operator {type(node.op).__name__} is not modeled yet")
        return {"k": "unop", "op": op, "operand": _expr(node.operand)}
    if isinstance(node, ast.BoolOp):
        return {
            "k": "boolop",
            "op": _BOOL_OPS[type(node.op)],
            "values": [_expr(value) for value in node.values],
        }
    if isinstance(node, ast.Compare):
        ops = []
        for op in node.ops:
            mapped = _COMPARE_OPS.get(type(op))
            if mapped is None:
                raise _Unsupported(f"the comparison {type(op).__name__} is not modeled yet")
            ops.append(mapped)
        return {
            "k": "compare",
            "left": _expr(node.left),
            "ops": ops,
            "comparators": [_expr(value) for value in node.comparators],
        }
    if isinstance(node, ast.IfExp):
        return {
            "k": "ifexp",
            "test": _expr(node.test),
            "body": _expr(node.body),
            "orelse": _expr(node.orelse),
        }
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Name) and func.id in PURE_BUILTINS:
            return {
                "k": "builtin",
                "name": func.id,
                "args": [_expr(arg) for arg in node.args],
                "kwargs": {keyword.arg: _expr(keyword.value) for keyword in node.keywords},
            }
        if (
            isinstance(func, ast.Attribute)
            and func.attr in ("dumps", "loads")
            and isinstance(func.value, ast.Name)
            and func.value.id == "json"
        ):
            target: dict[str, Any] = {"k": "var", "name": f"json.{func.attr}"}
        else:
            target = (
                {"k": "var", "name": func.id}
                if isinstance(func, ast.Name)
                else {"k": "attr", "value": _expr(func.value), "name": func.attr}
            )
        return {
            "k": "call",
            "fn": target,
            "args": [_expr(arg) for arg in node.args],
            "kwargs": {keyword.arg: _expr(keyword.value) for keyword in node.keywords},
        }
    if isinstance(node, ast.List):
        return {"k": "list", "items": [_expr(item) for item in node.elts]}
    if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
        clauses = []
        for generator in node.generators:
            if generator.is_async:
                raise _Unsupported("async comprehensions are not supported")
            if isinstance(generator.target, ast.Name):
                targets = [generator.target.id]
            elif isinstance(generator.target, ast.Tuple) and all(
                isinstance(element, ast.Name) for element in generator.target.elts
            ):
                targets = [element.id for element in generator.target.elts]
            else:
                raise _Unsupported("only plain names can be comprehension targets")
            clauses.append(
                {
                    "targets": targets,
                    "iter": _expr(generator.iter),
                    "ifs": [_expr(test) for test in generator.ifs],
                }
            )
        if len(clauses) > MAX_COMP_GENERATORS:
            raise _Unsupported(f"more than {MAX_COMP_GENERATORS} comprehension generators is not supported")
        if isinstance(node, ast.DictComp):
            return {"k": "dictcomp", "key": _expr(node.key), "value": _expr(node.value), "clauses": clauses}
        kind = {ast.ListComp: "listcomp", ast.SetComp: "setcomp", ast.GeneratorExp: "genexp"}[type(node)]
        return {"k": kind, "elt": _expr(node.elt), "clauses": clauses}
    if isinstance(node, ast.Tuple):
        return {"k": "tuple", "items": [_expr(item) for item in node.elts]}
    if isinstance(node, ast.Set):
        return {"k": "set", "items": [_expr(item) for item in node.elts]}
    if isinstance(node, ast.Dict):
        return {
            "k": "dict",
            "items": [
                {"key": _expr(key), "value": _expr(value)}
                for key, value in zip(node.keys, node.values, strict=True)
            ],
        }
    if isinstance(node, ast.JoinedStr):
        parts: list[dict[str, Any]] = []
        for value in node.values:
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                parts.append({"k": "const", "pytype": "str", "value": value.value})
            elif isinstance(value, ast.FormattedValue):
                if value.format_spec is not None or value.conversion not in (-1, None):
                    raise _Unsupported("f-string format specs and conversions are not supported")
                parts.append(
                    {"k": "builtin", "name": "str", "args": [_expr(value.value)], "kwargs": {}}
                )
            else:
                raise _Unsupported("unsupported f-string part")
        if not parts:
            return {"k": "const", "pytype": "str", "value": ""}
        combined = parts[0]
        for part in parts[1:]:
            combined = {"k": "binop", "op": "add", "left": combined, "right": part}
        return combined
    if isinstance(node, ast.Subscript):
        return {"k": "subscript", "value": _expr(node.value), "index": _expr(node.slice)}
    if isinstance(node, ast.Slice):
        return {
            "k": "slice",
            "lower": _expr(node.lower) if node.lower is not None else None,
            "upper": _expr(node.upper) if node.upper is not None else None,
            "step": _expr(node.step) if node.step is not None else None,
        }
    if isinstance(node, ast.Attribute):
        return {"k": "attr", "value": _expr(node.value), "name": node.attr}
    raise _Unsupported(f"unsupported expression: {type(node).__name__}")


def _statement(node: ast.stmt) -> dict[str, Any] | None:
    if isinstance(node, ast.Return):
        return {
            "k": "return",
            "value": _expr(node.value) if node.value is not None else {"k": "const", "pytype": "NoneType", "value": None},
        }
    if isinstance(node, ast.Assign):
        target = node.targets[0]
        if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name):
            return {
                "k": "setitem",
                "name": target.value.id,
                "index": _expr(target.slice),
                "value": _expr(node.value),
            }
        if isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
            return {
                "k": "setattr",
                "name": target.value.id,
                "attr": target.attr,
                "value": _expr(node.value),
            }
        if isinstance(target, (ast.Tuple, ast.List)):
            names: list[str] = []
            for element in target.elts:
                if not isinstance(element, ast.Name):
                    raise _Unsupported("only plain names can be unpacked")
                names.append(element.id)
            return {"k": "unpack", "names": names, "value": _expr(node.value)}
        if not isinstance(target, ast.Name):
            raise _Unsupported("only simple name assignment is supported")
        return {"k": "let", "name": target.id, "value": _expr(node.value)}
    if isinstance(node, ast.AugAssign):
        if not isinstance(node.target, ast.Name):
            raise _Unsupported("only simple name assignment is supported")
        op = _BIN_OPS.get(type(node.op))
        if op is None:
            raise _Unsupported(f"the binary operator {type(node.op).__name__} is not modeled yet")
        return {
            "k": "augassign",
            "name": node.target.id,
            "op": op,
            "value": _expr(node.value),
        }
    if isinstance(node, ast.AnnAssign):
        return {"k": "let", "name": node.target.id, "value": _expr(node.value), "annotation": ast.unparse(node.annotation)}
    if isinstance(node, ast.If):
        return {
            "k": "if",
            "test": _expr(node.test),
            "body": [item for statement in node.body if (item := _statement(statement)) is not None],
            "orelse": [item for statement in node.orelse if (item := _statement(statement)) is not None],
        }
    if isinstance(node, ast.While):
        return {
            "k": "while",
            "test": _expr(node.test),
            "body": [item for statement in node.body if (item := _statement(statement)) is not None],
        }
    if isinstance(node, ast.For):
        if not isinstance(node.target, ast.Name):
            raise _Unsupported("only simple loop targets are supported")
        return {
            "k": "for",
            "target": node.target.id,
            "iter": _expr(node.iter),
            "body": [item for statement in node.body if (item := _statement(statement)) is not None],
        }
    if isinstance(node, ast.With):
        if len(node.items) != 1:
            raise _Unsupported("only a single context item is modeled")
        item = node.items[0]
        if item.optional_vars is not None and not isinstance(item.optional_vars, ast.Name):
            raise _Unsupported("only `with ... as name` is modeled")
        return {
            "k": "with",
            "context": _expr(item.context_expr),
            "name": item.optional_vars.id if item.optional_vars is not None else None,
            "body": [
                lowered
                for statement in node.body
                if (lowered := _statement(statement)) is not None
            ],
        }
    if isinstance(node, ast.Try):
        if node.orelse or node.finalbody:
            raise _Unsupported("try/else and try/finally are not modeled yet")
        return {
            "k": "try",
            "body": [item for statement in node.body if (item := _statement(statement)) is not None],
            "handlers": [_handler(handler) for handler in node.handlers],
        }
    if isinstance(node, ast.Raise):
        value = getattr(node, "exc", None)
        if isinstance(value, ast.Call) and isinstance(value.func, ast.Name):
            ctor = EXCEPTION_TYPES.get(value.func.id)
            message = value.args[0] if value.args else None
        elif isinstance(value, ast.Name):
            ctor = EXCEPTION_TYPES.get(value.id)
            message = None
        else:
            ctor = None
            message = None
        if ctor is None or node.cause is not None:
            raise _Unsupported(
                "raise is only modeled for the known exception types",
                hint="raise ValueError(...), TypeError(...), ... or an except-bound exception",
            )
        return {"k": "raise", "exc": ctor, "message": _expr(message) if message is not None else None}
    if isinstance(node, ast.Assert):
        return {
            "k": "assert",
            "test": _expr(node.test),
            "message": _expr(node.msg) if node.msg is not None else None,
        }
    if isinstance(node, ast.Pass):
        return None
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        return None
    if isinstance(node, ast.Break):
        return {"k": "break"}
    if isinstance(node, ast.Continue):
        return {"k": "continue"}
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        call = node.value
        func = call.func
        if isinstance(func, ast.Name) and func.id in DISCARDABLE_CALLS:
            if call.keywords:
                raise _Unsupported(f"{func.id} keywords are not modeled yet")
            return {"k": "print", "args": [_expr(argument) for argument in call.args]}
        if (
            isinstance(func, ast.Attribute)
            and func.attr == "append"
            and isinstance(func.value, ast.Name)
            and len(call.args) == 1
            and not call.keywords
        ):
            return {
                "k": "augassign",
                "name": func.value.id,
                "op": "add",
                "value": {"k": "list", "items": [_expr(call.args[0])]},
            }
        return {"k": "callstmt", "call": _expr(call)}
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
        if node.value.value is Ellipsis or isinstance(node.value.value, str):
            return None
    raise _Unsupported(f"unsupported statement: {type(node).__name__}")


def _handler(node: ast.ExceptHandler) -> dict[str, Any]:
    """Lower one `except` clause to its matched exception types and body."""
    if node.type is None:
        types: list[str | None] = [None]
    elif isinstance(node.type, ast.Name):
        if node.type.id in CATCH_ALL_EXCEPTIONS:
            types = [None]
        elif node.type.id in EXCEPTION_TYPES:
            types = [EXCEPTION_TYPES[node.type.id]]
        else:
            raise _Unsupported(f"exception type {node.type.id!r} is not modeled")
    elif isinstance(node.type, ast.Tuple):
        types = []
        for element in node.type.elts:
            if isinstance(element, ast.Name) and element.id in EXCEPTION_TYPES:
                types.append(EXCEPTION_TYPES[element.id])
            elif isinstance(element, ast.Name) and element.id in CATCH_ALL_EXCEPTIONS:
                types.append(None)
            else:
                raise _Unsupported("exception tuples may only name modeled exception types")
    else:
        raise _Unsupported("unsupported except clause expression")
    return {
        "types": types,
        "name": node.name,
        "body": [item for statement in node.body if (item := _statement(statement)) is not None],
    }


def _rename_loads(node: ast.expr, old: str, new: str) -> ast.expr:
    """Rename `old` loads to `new`, without entering nested comprehensions."""

    class _Rename(ast.NodeTransformer):
        def visit_Name(self, name: ast.Name) -> ast.Name:
            if name.id == old and isinstance(name.ctx, ast.Load):
                return ast.copy_location(ast.Name(id=new, ctx=ast.Load()), name)
            return name

        def visit_ListComp(self, comp: ast.ListComp) -> ast.ListComp:
            return comp

    return _Rename().visit(node)


class _HoistFirstListComp(ast.NodeTransformer):
    """Hoist the first list comprehension of one statement into statements.

    Descends into expressions only: nested statement bodies are handled by
    the caller so generated loops land in the right block.
    """

    def __init__(self, counter: list[int]) -> None:
        self.counter = counter
        self.generated: list[ast.stmt] = []

    def visit_If(self, node: ast.If) -> ast.If:
        return node

    def visit_For(self, node: ast.For) -> ast.For:
        return node

    def visit_While(self, node: ast.While) -> ast.While:
        return node

    def visit_ListComp(self, node: ast.ListComp | ast.GeneratorExp) -> ast.expr:
        if self.generated:
            return node
        generator = node.generators[0]
        if len(node.generators) != 1:
            return node
        if not isinstance(generator.target, ast.Name):
            raise _Unsupported("only simple comprehension targets are supported")
        if generator.is_async:
            raise _Unsupported("async comprehensions are not supported")
        index = self.counter[0]
        self.counter[0] += 1
        accumulator = f"_comp{index}"
        target = f"_comp{index}_{generator.target.id}"
        element = _rename_loads(node.elt, generator.target.id, target)
        guards = [_rename_loads(condition, generator.target.id, target) for condition in generator.ifs]
        inner: ast.stmt = ast.Expr(
            value=ast.Call(
                func=ast.Attribute(
                    value=ast.Name(id=accumulator, ctx=ast.Load()), attr="append", ctx=ast.Load()
                ),
                args=[element],
                keywords=[],
            )
        )
        for guard in reversed(guards):
            inner = ast.If(test=guard, body=[inner], orelse=[])
        self.generated.append(
            ast.Assign(targets=[ast.Name(id=accumulator, ctx=ast.Store())], value=ast.List(elts=[], ctx=ast.Load()))
        )
        self.generated.append(
            ast.For(target=ast.Name(id=target, ctx=ast.Store()), iter=generator.iter, body=[inner], orelse=[])
        )
        return ast.copy_location(ast.Name(id=accumulator, ctx=ast.Load()), node)

    visit_GeneratorExp = visit_ListComp


def _hoist_comprehensions(statements: list[ast.stmt], counter: list[int]) -> list[ast.stmt]:
    """Rewrite list comprehensions into prelude loops plus an accumulator."""
    result: list[ast.stmt] = []
    for statement in statements:
        while True:
            hoister = _HoistFirstListComp(counter)
            statement = hoister.visit(statement)
            if not hoister.generated:
                break
            result.extend(hoister.generated)
        if isinstance(statement, ast.If):
            statement.body = _hoist_comprehensions(statement.body, counter)
            statement.orelse = _hoist_comprehensions(statement.orelse, counter)
        elif isinstance(statement, (ast.For, ast.While)):
            statement.body = _hoist_comprehensions(statement.body, counter)
            statement.orelse = _hoist_comprehensions(statement.orelse, counter)
        result.append(statement)
    return result


def _is_static_default(node: ast.expr) -> bool:
    """Return whether a default value is a pure literal expression."""
    if isinstance(node, ast.Constant):
        return True
    if isinstance(node, ast.Tuple):
        return all(_is_static_default(item) for item in node.elts)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        return _is_static_default(node.operand)
    return False


class _InjectDefaults(ast.NodeTransformer):
    """Complete calls that omit trailing positional arguments."""

    def __init__(self, defaults: dict[str, list[ast.expr]], arity: dict[str, int]) -> None:
        self.defaults = defaults
        self.arity = arity

    def visit_Call(self, node: ast.Call) -> ast.expr:
        node = self.generic_visit(node)
        if not isinstance(node.func, ast.Name) or node.keywords:
            return node
        defaults = self.defaults.get(node.func.id)
        if not defaults:
            return node
        arity = self.arity.get(node.func.id)
        if arity is None:
            return node
        given = len(node.args)
        if given >= arity:
            return node
        missing = arity - given
        if missing > len(defaults):
            return node
        extra = [copy.deepcopy(default) for default in defaults[-missing:]]
        return ast.copy_location(ast.Call(func=node.func, args=[*node.args, *extra], keywords=[]), node)


def _function(node: ast.FunctionDef) -> dict[str, Any]:
    params = [
        arg.arg for arg in [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
    ]
    statements = _hoist_comprehensions(list(node.body), [0])
    body = [item for statement in statements if (item := _statement(statement)) is not None]
    return {
        "k": "def",
        "name": node.name,
        "params": params,
        "decorators": [ast.unparse(decorator) for decorator in node.decorator_list],
        "body": body,
    }


def _rewrite_builtins(node: Any, names: frozenset[str]) -> Any:
    if isinstance(node, list):
        return [_rewrite_builtins(item, names) for item in node]
    if not isinstance(node, dict):
        return node
    if (
        node.get("k") == "call"
        and node.get("fn", {}).get("k") == "var"
        and node["fn"].get("name") in names
    ):
        return {
            "k": "builtin",
            "name": node["fn"]["name"],
            "args": [_rewrite_builtins(arg, names) for arg in node.get("args", [])],
            "kwargs": {
                key: _rewrite_builtins(value, names)
                for key, value in (node.get("kwargs") or {}).items()
            },
        }
    return {key: _rewrite_builtins(value, names) for key, value in node.items()}


def translate_expression(
    source: str,
    *,
    defined: frozenset[str] = frozenset(),
    variables: frozenset[str] = frozenset(),
    builtins: frozenset[str] = frozenset(),
    filename: str = "<expression>",
) -> tuple[dict[str, Any] | None, tuple[Diagnostic, ...]]:
    """Parse one Python expression into TIR, or reject it with diagnostics.

    `defined` names the callables of the enclosing module and `variables` the
    bound parameters, so an unknown callable is rejected instead of emitted as
    a free Lean identifier.
    """
    try:
        tree = ast.parse(source, mode="eval", filename=filename)
    except SyntaxError as exc:
        return None, (
            Diagnostic(
                "TM1000",
                f"syntax error: {exc.msg}",
                Location(filename, exc.lineno or 1, exc.offset or 0),
            ),
        )
    diagnostics: list[Diagnostic] = []
    allowed = set(defined) | set(builtins)
    for child in ast.walk(tree):
        if isinstance(child, ast.Call):
            diagnostics.extend(_check_call(child, allowed, set(variables), filename))
        elif isinstance(child, ast.Lambda):
            diagnostics.append(_diagnostic(filename, child, "TM1001", "lambdas are not supported in v1"))
    if diagnostics:
        return None, _dedupe(diagnostics)
    try:
        expression = _expr(tree.body)
    except (TypeError, KeyError) as exc:
        return None, (Diagnostic("TM1004", f"unsupported expression: {exc}"),)
    return _rewrite_builtins(expression, builtins), ()


_NESTED_SEPARATOR = "__"


def _pairs(node: ast.AST) -> Any:
    for child in ast.iter_child_nodes(node):
        yield node, child
        yield from _pairs(child)


def _argument_names(function: ast.FunctionDef) -> set[str]:
    args = function.args
    return {argument.arg for argument in [*args.posonlyargs, *args.args, *args.kwonlyargs]}


def _stored_names(node: ast.AST) -> set[str]:
    return {
        child.id
        for child in ast.walk(node)
        if isinstance(child, ast.Name) and isinstance(child.ctx, ast.Store)
    }


def _hoist_nested_functions(
    root: ast.FunctionDef, filename: str, taken: set[str]
) -> tuple[list[ast.FunctionDef], list[Diagnostic]]:
    """Hoist nested `def`s to top-level functions when they capture nothing.

    A nested function declared directly in a body is renamed to
    `<parent>__<name>` and translated as its own function. It may call itself,
    its siblings and module functions, but it may not read a local of an
    enclosing function: the model has no closures.

    Args:
        root: Top-level function to process (mutated in place).
        filename: File name reported in diagnostics.
        taken: Names already defined at module level.

    Returns:
        The hoisted functions and the diagnostics that reject the shape.
    """
    diagnostics: list[Diagnostic] = []
    entries: list[tuple[ast.FunctionDef, str, list[ast.FunctionDef]]] = []
    mapping: dict[str, str] = {}

    def visit(parent: ast.FunctionDef, prefix: str, ancestors: list[ast.FunctionDef]) -> None:
        for statement in parent.body:
            if isinstance(statement, ast.FunctionDef):
                continue
            for child in ast.walk(statement):
                if isinstance(child, ast.FunctionDef):
                    diagnostics.append(
                        _diagnostic(
                            filename,
                            child,
                            "TM1001",
                            "only nested functions declared directly in a function body are supported",
                        )
                    )
        for child in [statement for statement in parent.body if isinstance(statement, ast.FunctionDef)]:
            if child.decorator_list:
                diagnostics.append(
                    _diagnostic(filename, child, "TM1002", "nested functions cannot be decorated")
                )
            if child.name in mapping:
                diagnostics.append(
                    _diagnostic(filename, child, "TM1002", "duplicate nested function name")
                )
            hoisted_name = f"{prefix}{_NESTED_SEPARATOR}{child.name}"
            mapping[child.name] = hoisted_name
            entries.append((child, hoisted_name, [*ancestors, parent]))
            visit(child, hoisted_name, [*ancestors, parent])

    visit(root, root.name, [])

    all_functions = [root, *(entry[0] for entry in entries)]
    params = {name for function in all_functions for name in _argument_names(function)}
    stored = _stored_names(root)
    for original, hoisted_name in mapping.items():
        if original in params or original in stored or hoisted_name in taken:
            diagnostics.append(
                _diagnostic(
                    filename,
                    root,
                    "TM1002",
                    f"nested function name '{original}' is ambiguous in its scope",
                )
            )

    if diagnostics:
        return [], diagnostics

    for node in ast.walk(root):
        if isinstance(node, ast.Name) and node.id in mapping:
            node.id = mapping[node.id]

    hoisted_names = set(mapping.values())
    for parent, child in _pairs(root):
        if (
            isinstance(child, ast.Name)
            and isinstance(child.ctx, ast.Load)
            and child.id in hoisted_names
            and not (isinstance(parent, ast.Call) and parent.func is child)
        ):
            diagnostics.append(
                _diagnostic(filename, child, "TM1002", "nested functions can only be called")
            )

    for child, hoisted_name, ancestors in reversed(entries):
        bound = _argument_names(child) | _stored_names(child)
        loads = {
            node.id
            for node in ast.walk(child)
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
        }
        captured: set[str] = set()
        for ancestor in ancestors:
            captured |= (loads - bound) & (_argument_names(ancestor) | _stored_names(ancestor))
        if not captured:
            continue
        names = sorted(captured)
        if set(names) & bound:
            diagnostics.append(
                _diagnostic(
                    filename,
                    child,
                    "TM1001",
                    f"captured names shadow parameters of {child.name}: {', '.join(names)}",
                    hint="rename the parameter or the enclosing local",
                )
            )
            continue
        if (
            child.args.posonlyargs
            or child.args.kwonlyargs
            or child.args.defaults
            or child.args.kw_defaults
        ):
            diagnostics.append(
                _diagnostic(
                    filename,
                    child,
                    "TM1001",
                    "nested functions with defaults cannot capture enclosing locals",
                    hint="pass the value as an explicit parameter",
                )
            )
            continue
        calls = [
            node
            for node in ast.walk(root)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == hoisted_name
        ]
        if any(call.keywords for call in calls):
            diagnostics.append(
                _diagnostic(
                    filename,
                    child,
                    "TM1001",
                    "calls to a lifted nested function cannot use keyword arguments",
                )
            )
            continue
        for call in calls:
            call.args = [ast.Name(id=name, ctx=ast.Load()) for name in names] + call.args
        child.args.args = [ast.arg(arg=name) for name in names] + child.args.args

    if diagnostics:
        return [], diagnostics

    for child, hoisted_name, _ in entries:
        child.name = hoisted_name
    for node in ast.walk(root):
        if isinstance(node, ast.FunctionDef):
            node.body = [
                statement for statement in node.body if not isinstance(statement, ast.FunctionDef)
            ]

    return [child for child, _, _ in entries], []


def translate_source(source: str, module: str = "<string>", filename: str | None = None) -> TranslationResult:
    name = filename or module
    try:
        tree = ast.parse(source, filename=name)
    except SyntaxError as exc:
        diagnostic = Diagnostic(
            "TM1000",
            f"syntax error: {exc.msg}",
            Location(name, exc.lineno or 1, exc.offset or 0),
        )
        return TranslationResult(ok=False, module=module, functions=(), tir=None, diagnostics=(diagnostic,))

    diagnostics: list[Diagnostic] = []
    functions: list[ast.FunctionDef] = []
    classes: dict[str, list[dict[str, str]]] = {}
    assignments: list[dict[str, Any]] = []

    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            root = (
                node.names[0].name.split(".")[0]
                if isinstance(node, ast.Import)
                else (node.module or "").split(".")[0]
            )
            if root not in IGNORED_IMPORT_ROOTS:
                diagnostics.append(
                    _diagnostic(
                        name,
                        node,
                        "TM1006",
                        "only testme imports are allowed at module level",
                    )
                )
        elif isinstance(node, ast.FunctionDef):
            functions.append(node)
        elif isinstance(node, ast.ClassDef):
            methods: list[dict[str, str]] = []
            attributes: list[dict[str, Any]] = []
            for statement in node.body:
                if isinstance(statement, ast.Assign) and len(statement.targets) == 1 and isinstance(statement.targets[0], ast.Name):
                    try:
                        attributes.append({"name": statement.targets[0].id, "value": _expr(statement.value)})
                    except _Unsupported as exc:
                        diagnostics.append(_diagnostic(name, statement, "TM1004", f"{statement.targets[0].id}: {exc}"))
                    continue
                if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
                    if statement.value is not None:
                        try:
                            attributes.append({"name": statement.target.id, "value": _expr(statement.value)})
                        except _Unsupported as exc:
                            diagnostics.append(_diagnostic(name, statement, "TM1004", f"{statement.target.id}: {exc}"))
                    continue
                if isinstance(statement, ast.FunctionDef):
                    method_name = f"{node.name}.{statement.name}"
                    kinds = {
                        decorator.id
                        for decorator in statement.decorator_list
                        if isinstance(decorator, ast.Name)
                        and decorator.id in ("property", "staticmethod", "classmethod")
                    }
                    if kinds:
                        statement.decorator_list = [
                            decorator
                            for decorator in statement.decorator_list
                            if not (isinstance(decorator, ast.Name) and decorator.id in kinds)
                        ]
                    kind = kinds.pop() if kinds else "method"
                    methods.append({"name": statement.name, "function": method_name, "kind": kind})
                    statement.name = method_name
                    functions.append(statement)
                elif isinstance(statement, (ast.Pass, ast.Expr)) and (
                    isinstance(statement, ast.Pass)
                    or isinstance(statement.value, ast.Constant)
                ):
                    continue
                else:
                    diagnostics.append(
                        _diagnostic(
                            name,
                            statement,
                            "TM1001",
                            f"unsupported class body construct: {type(statement).__name__}",
                        )
                    )
            classes[node.name] = {"methods": methods, "attributes": attributes}
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        elif (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        ) or (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.value is not None
        ):
            target = node.targets[0] if isinstance(node, ast.Assign) else node.target
            try:
                assignments.append({"name": target.id, "value": _expr(node.value)})
            except _Unsupported as exc:
                diagnostics.append(_diagnostic(name, node, "TM1004", f"{target.id}: {exc}"))
        else:
            diagnostics.append(
                _diagnostic(
                    name,
                    node,
                    "TM1001",
                    f"unsupported top-level construct: {type(node).__name__}",
                )
            )

    taken = {function.name for function in functions}
    hoisted: list[ast.FunctionDef] = []
    for function in list(functions):
        nested, nested_diagnostics = _hoist_nested_functions(function, name, taken)
        diagnostics.extend(nested_diagnostics)
        hoisted.extend(nested)
    functions.extend(hoisted)

    defined = (
        {function.name for function in functions}
        | set(classes)
        | {assignment["name"] for assignment in assignments}
        | BUILTIN_CLASSES
    )
    methods = {method["name"] for entries in classes.values() for method in entries["methods"]}
    for function in functions:
        diagnostics.extend(_check_function(function, defined, name, methods))

    if diagnostics:
        return TranslationResult(
            ok=False,
            module=module,
            functions=tuple(function.name for function in functions),
            tir=None,
            diagnostics=_dedupe(diagnostics),
        )

    defaults = {
        function.name: function.args.defaults for function in functions if function.args.defaults
    }
    arity = {
        function.name: len([*function.args.posonlyargs, *function.args.args]) for function in functions
    }
    if defaults:
        injector = _InjectDefaults(defaults, arity)
        for function in functions:
            injector.visit(function)

    translated: list[dict[str, Any]] = []
    for function in functions:
        try:
            translated.append(_function(function))
        except _Unsupported as exc:
            diagnostics.append(
                _diagnostic(name, function, "TM1004", f"{function.name}: {exc}")
            )
    if diagnostics:
        return TranslationResult(
            ok=False,
            module=module,
            functions=tuple(function.name for function in functions),
            tir=None,
            diagnostics=_dedupe(diagnostics),
        )

    tir = {
        "schema": "testme.tir/v1",
        "module": module,
        "functions": translated,
        "assignments": assignments,
        "classes": [
            {"name": cls_name, "methods": entries["methods"], "attributes": entries["attributes"]}
            for cls_name, entries in classes.items()
        ],
    }
    return TranslationResult(
        ok=True,
        module=module,
        functions=tuple(function.name for function in functions),
        tir=tir,
        diagnostics=(),
    )
