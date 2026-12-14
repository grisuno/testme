from __future__ import annotations

import ast
from typing import Any

from testme.api import Diagnostic, Location, TranslationResult

IGNORED_IMPORT_ROOTS = frozenset({"testme"})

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
    (ast.ClassDef, "TM1001", "classes are not supported in v1"),
    (ast.Global, "TM1002", "global mutation is not pure"),
    (ast.Nonlocal, "TM1002", "nonlocal mutation is not pure"),
    (ast.Yield, "TM1001", "generators are not supported"),
    (ast.YieldFrom, "TM1001", "generators are not supported"),
    (ast.Await, "TM1001", "await is not supported"),
    (ast.AsyncFor, "TM1001", "async is not supported"),
    (ast.AsyncWith, "TM1001", "async is not supported"),
    (ast.Lambda, "TM1001", "lambdas are not supported in v1"),
    (ast.With, "TM1001", "context managers are not supported in v1"),
    (ast.Try, "TM1005", "try/except is not supported yet"),
    (ast.Raise, "TM1005", "explicit raise is not supported yet"),
    (ast.Match, "TM1001", "match statements are not supported"),
    (ast.Delete, "TM1002", "deletion mutates state"),
    (ast.Break, "TM1001", "break is not supported"),
    (ast.Continue, "TM1001", "continue is not supported"),
    (ast.ListComp, "TM1001", "comprehensions are not supported yet"),
    (ast.SetComp, "TM1001", "comprehensions are not supported yet"),
    (ast.DictComp, "TM1001", "comprehensions are not supported yet"),
    (ast.GeneratorExp, "TM1001", "generator expressions are not supported"),
    (ast.JoinedStr, "TM1001", "f-strings are not supported"),
    (ast.NamedExpr, "TM1001", "assignment expressions are not supported"),
    (ast.Starred, "TM1001", "starred arguments are not supported"),
    (ast.Import, "TM1006", "imports inside functions are not supported"),
    (ast.ImportFrom, "TM1006", "imports inside functions are not supported"),
)

_BIN_OPS = {
    ast.Add: "add",
    ast.Sub: "sub",
    ast.Mult: "mul",
    ast.FloorDiv: "floordiv",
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


def _check_function(node: ast.FunctionDef, defined: set[str], filename: str) -> list[Diagnostic]:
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
    if args.defaults or any(default is not None for default in args.kw_defaults):
        diagnostics.append(
            _diagnostic(filename, node, "TM1001", "default argument values are not supported in v1")
        )

    local_names = {
        arg.arg for arg in [*args.posonlyargs, *args.args, *args.kwonlyargs]
    }
    body_nodes = [child for statement in node.body for child in ast.walk(statement)]

    for child in body_nodes:
        if isinstance(child, (ast.FunctionDef, ast.Lambda)) and child is not node:
            diagnostics.append(
                _diagnostic(filename, child, "TM1001", "nested functions are not supported")
            )
        for forbidden_type, code, message in FORBIDDEN_NODES:
            if isinstance(child, forbidden_type):
                diagnostics.append(_diagnostic(filename, child, code, message))
        if isinstance(child, ast.Call):
            diagnostics.extend(_check_call(child, defined, local_names, filename))
        if isinstance(child, ast.Attribute) and child.attr.startswith("_"):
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
                if not isinstance(target, ast.Name):
                    diagnostics.append(
                        _diagnostic(
                            filename,
                            target,
                            "TM1002",
                            "only simple name assignment is supported (no subscript or attribute mutation)",
                            hint="bind the updated value to a new name instead",
                        )
                    )
                else:
                    local_names.add(target.id)

    return diagnostics


def _check_call(node: ast.Call, defined: set[str], local_names: set[str], filename: str) -> list[Diagnostic]:
    diagnostics: list[Diagnostic] = []
    func = node.func
    if isinstance(func, ast.Name):
        name = func.id
        if name in FORBIDDEN_CALLS:
            diagnostics.append(
                _diagnostic(filename, node, "TM1002", f"call to impure builtin {name!r} is not allowed")
            )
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
        if func.attr not in PURE_METHODS:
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
    if isinstance(node, ast.BinOp):
        return {
            "k": "binop",
            "op": _BIN_OPS[type(node.op)],
            "left": _expr(node.left),
            "right": _expr(node.right),
        }
    if isinstance(node, ast.UnaryOp):
        return {"k": "unop", "op": _UNARY_OPS[type(node.op)], "operand": _expr(node.operand)}
    if isinstance(node, ast.BoolOp):
        return {
            "k": "boolop",
            "op": _BOOL_OPS[type(node.op)],
            "values": [_expr(value) for value in node.values],
        }
    if isinstance(node, ast.Compare):
        return {
            "k": "compare",
            "left": _expr(node.left),
            "ops": [_COMPARE_OPS[type(op)] for op in node.ops],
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
        target: dict[str, Any] = (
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
    raise TypeError(f"unsupported expression: {type(node).__name__}")


def _statement(node: ast.stmt) -> dict[str, Any] | None:
    if isinstance(node, ast.Return):
        return {
            "k": "return",
            "value": _expr(node.value) if node.value is not None else {"k": "const", "pytype": "NoneType", "value": None},
        }
    if isinstance(node, ast.Assign):
        target = node.targets[0]
        return {"k": "let", "name": target.id, "value": _expr(node.value)}
    if isinstance(node, ast.AugAssign):
        return {
            "k": "augassign",
            "name": node.target.id,
            "op": _BIN_OPS[type(node.op)],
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
        return {
            "k": "for",
            "target": node.target.id,
            "iter": _expr(node.iter),
            "body": [item for statement in node.body if (item := _statement(statement)) is not None],
        }
    if isinstance(node, ast.Assert):
        return {
            "k": "assert",
            "test": _expr(node.test),
            "message": _expr(node.msg) if node.msg is not None else None,
        }
    if isinstance(node, ast.Pass):
        return None
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
        if node.value.value is Ellipsis or isinstance(node.value.value, str):
            return None
    raise TypeError(f"unsupported statement: {type(node).__name__}")


def _function(node: ast.FunctionDef) -> dict[str, Any]:
    params = [
        arg.arg for arg in [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
    ]
    body = [item for statement in node.body if (item := _statement(statement)) is not None]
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
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        else:
            diagnostics.append(
                _diagnostic(
                    name,
                    node,
                    "TM1001",
                    f"unsupported top-level construct: {type(node).__name__}",
                )
            )

    defined = {function.name for function in functions}
    for function in functions:
        diagnostics.extend(_check_function(function, defined, name))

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
        "functions": [_function(function) for function in functions],
    }
    return TranslationResult(
        ok=True,
        module=module,
        functions=tuple(function.name for function in functions),
        tir=tir,
        diagnostics=(),
    )
