"""Emitting Lean from TIR.

Every function becomes a Lean definition over `Testme.Value` answering an
`Testme.Outcome`, so a Python original and a C port that lower to the same TIR
lower to the same Lean term. Statements are compiled by continuation: a
`return` ends the computation, an `if` joins both branches with the rest, and
a call to another function binds its `Outcome` with a `match` that propagates
an exception.

The emission is total: nothing is emitted for a construct the model does not
cover; the construct is reported as a diagnostic instead.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from testme.api import Diagnostic
from testme.tir import PATH_METHOD_NAMES

DEFAULT_END = ".ok .none"

BINOPS = {
    "add": "add",
    "sub": "sub",
    "mul": "mul",
    "floordiv": "floordiv",
    "mod": "mod",
    "cdiv": "truncdiv",
    "cmod": "truncmod",
    "div": "trueDiv",
}

CMPOPS = {
    "eq": "eq",
    "noteq": None,
    "lt": "lt",
    "lte": "le",
    "gt": "gt",
    "gte": "ge",
}


class _Unsupported(Exception):
    def __init__(self, message: str, hint: str | None = None):
        super().__init__(message)
        self.message = message
        self.hint = hint


@dataclass(frozen=True)
class EmitResult:
    ok: bool
    lean: str | None
    diagnostics: tuple[Diagnostic, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "lean": self.lean,
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
        }


def _char(c: str) -> str:
    if c == "'":
        return "'\\''"
    if c == "\\":
        return "'\\\\'"
    if c == "\n":
        return "'\\n'"
    if c == "\t":
        return "'\\t'"
    if c == "\r":
        return "'\\r'"
    if c == "\0":
        return "'\\x00'"
    if ord(c) < 0x20 or ord(c) == 0x7F:
        return f"'\\x{ord(c):02x}'"
    return f"'{c}'"


def _chars(text: str) -> str:
    if not text:
        return "[]"
    return "[" + ", ".join(_char(c) for c in text) + "]"


def _int(text: int) -> str:
    return f"({text})" if text < 0 else str(text)


def _float(value: float) -> str:
    """A binary64 literal as its exact dyadic: `m * 2^e` with `m` an integer."""
    numerator, denominator = value.as_integer_ratio()
    return f"(Value.mkFloat ({_int(numerator)}) (-{denominator.bit_length() - 1}))"


def _name(name: str) -> str:
    return "".join(c if c.isalnum() or c == "_" else "_" for c in name)


def _prefix_name(tir: dict, name: str) -> str:
    return _name(tir.get("prefix", "")) + _name(name)


PATH_METHODS = {
    name: "path" + "".join(part.capitalize() for part in name.split("_"))
    for name in PATH_METHOD_NAMES
}

STR_METHODS = {
    "lower": "strLower",
    "upper": "strUpper",
    "strip": "strStrip",
    "startswith": "strStartsWith",
    "endswith": "strEndsWith",
}


def _method_dispatch(tir: dict, target: str, name: str, args: list[str]) -> str:
    """The runtime dispatch of a method call by the receiver's class."""
    classes = tir.get("classes") or []
    receivers = [
        (entry["name"], _prefix_name(tir, method["function"]), method.get("kind", "method"))
        for entry in classes
        for method in entry["methods"]
        if method["name"] == name
    ]
    path_fn = PATH_METHODS.get(name)
    str_fn = STR_METHODS.get(name)
    dict_get = name == "get" and len(args) in (1, 2)
    if not receivers and path_fn is None and str_fn is None and not dict_get:
        raise _Unsupported(f"the method {name!r} is not modeled")
    rendered = (" " + " ".join(args)) if args else ""
    arms = []
    for cls, function, kind in receivers:
        if kind == "staticmethod":
            arms.append(f'| .object "{cls}" _ => {function}{rendered}')
        elif kind == "classmethod":
            arms.append(f'| .object "{cls}" _ => {function} (.object "{cls}" []){rendered}')
        else:
            arms.append(f'| .object "{cls}" _ => {function} {target}{rendered}')
    if path_fn is not None:
        arms.append(f'| .object "Path" _ => Value.{path_fn} {target}{rendered}')
    if str_fn is not None:
        arms.append(f'| .str _ => Value.{str_fn} {target}{rendered}')
    if dict_get:
        if len(args) == 1:
            arms.append(f"| .dict kvs => .ok (Value.dictGet kvs {args[0]})")
        else:
            arms.append(f"| .dict kvs => .ok (Value.dictGetOr kvs {args[0]} {args[1]})")
    joined = "\n  ".join(arms)
    return f'(match {target} with\n  {joined}\n  | _ => .exc (.attributeError "{name}"))'


def _is_call(node: dict) -> bool:
    return node.get("k") == "call" and node.get("fn", {}).get("k") in ("var", "attr")


def _expr(node: dict, tir: dict) -> str:
    k = node["k"]
    if k == "const":
        pytype = node.get("pytype") or type(node.get("value")).__name__
        value = node.get("value")
        if pytype == "bool":
            return f"Value.bool {'true' if value else 'false'}"
        if pytype == "int":
            return f"Value.int {_int(value)}"
        if pytype == "str":
            return f"Value.str {_chars(value)}"
        if pytype == "NoneType":
            return "Value.none"
        if pytype == "float":
            return _float(value)
        raise _Unsupported(f"a {pytype} constant is not in the Lean value model yet",
                           hint="use int, float, str, bool or None")
    if k == "var":
        return _name(node["name"])
    if k == "getattr":
        target = _expr(node["value"], tir)
        properties = [
            (entry["name"], _prefix_name(tir, method["function"]))
            for entry in tir.get("classes") or []
            for method in entry["methods"]
            if method["name"] == node["attr"] and method.get("kind") == "property"
        ]
        if properties:
            arms = "\n  ".join(
                f'| .object "{cls}" _ => (match {function} {target} with\n'
                f"      | .ok \u00abprop\u00bb => \u00abprop\u00bb\n"
                f"      | _ => Value.none)"
                for cls, function in properties
            )
            return (
                f"(match {target} with\n  {arms}\n"
                f'  | _ => Value.getAttr {target} "{node["attr"]}")'
            )
        return f'(Value.getAttr {target} "{node["attr"]}")'

    if k == "binop":
        op = BINOPS.get(node["op"])
        if op is None:
            raise _Unsupported(f"the operator {node['op']!r} is not modeled yet")
        return (f"(Value.{op} ({_expr(node['left'], tir)}) "
                f"({_expr(node['right'], tir)}))")
    if k == "unop":
        op = node["op"]
        if op == "usub":
            return f"(Value.neg ({_expr(node['operand'], tir)}))"
        if op == "not":
            return f"(Value.not ({_expr(node['operand'], tir)}))"
        if op == "uadd":
            return _expr(node["operand"], tir)
        raise _Unsupported(f"the operator {op!r} is not modeled yet")
    if k == "boolop":
        values = node["values"]
        if not values:
            return "Value.bool false"
        rest = values[1:]
        if not rest:
            return _expr(values[0], tir)
        first = _expr(values[0], tir)
        tail = _expr({"k": "boolop", "op": node["op"], "values": rest}, tir)
        if node["op"] == "and":
            return f"(if Value.truthy ({first}) then ({tail}) else ({first}))"
        return f"(if Value.truthy ({first}) then ({first}) else ({tail}))"
    if k == "compare":
        ops = node["ops"]
        comps = node["comparators"]
        if len(ops) != 1:
            raise _Unsupported("chained comparisons are not modeled yet")
        left = _expr(node["left"], tir)
        right = _expr(comps[0], tir)
        op = ops[0]
        if op == "in":
            return f"(Value.contains ({right}) ({left}))"
        if op == "notin":
            return f"(Value.not (Value.contains ({right}) ({left})))"
        if op in ("is", "isnot"):
            raise _Unsupported(
                f"identity comparison {op!r} is not modeled: use == on values",
                hint="object identity is not structural equality in v1",
            )
        if op == "noteq":
            return f"(Value.bool (!(Value.beq ({left}) ({right}))))"
        mapped = CMPOPS.get(op)
        if mapped is None:
            raise _Unsupported(f"the comparison {op!r} is not modeled yet")
        if mapped == "eq":
            return f"(Value.bool (Value.beq ({left}) ({right})))"
        return f"(Value.{mapped} ({left}) ({right}))"
    if k == "cboolop":
        # C: && and || answer 0 or 1
        values = node["values"]
        if not values:
            return "Value.int 0"
        acc = f"Value.truthy ({_expr(values[0], tir)})"
        for value in values[1:]:
            step = f"Value.truthy ({_expr(value, tir)})"
            acc = f"({acc} && {step})" if node["op"] == "and" else f"({acc} || {step})"
        return f"(Value.bool {acc})"
    if k == "ifexp":
        return (f"(if Value.truthy ({_expr(node['test'], tir)}) then "
                f"({_expr(node['body'], tir)}) else ({_expr(node['orelse'], tir)}))")
    if k in ("list", "tuple", "set"):
        kind = {"list": "list", "tuple": "tuple", "set": "fset"}[k]
        items = ", ".join(_expr(item, tir) for item in node["items"])
        return f"Value.{kind} [{items}]"
    if k in ("listcomp", "setcomp", "genexp", "dictcomp"):
        return _comprehension(node, tir)
    if k == "dict":
        pairs: list[str] = []
        for item in node["items"]:
            pairs.append(_expr(item["key"], tir))
            pairs.append(_expr(item["value"], tir))
        return f"Value.dict [{', '.join(pairs)}]"
    if k == "subscript":
        return f"(Value.getItem ({_expr(node['value'], tir)}) ({_expr(node['index'], tir)}))"
    if k == "builtin":
        return _builtin(node, tir)
    if k == "cast":
        signed = "true" if node["signed"] else "false"
        return f"(Value.wrap {node['bits']} {signed} ({_expr(node['value'], tir)}))"
    if k == "call":
        fn = node.get("fn", {})
        if fn.get("k") == "builtin":
            return _builtin(
                {
                    "k": "builtin",
                    "name": fn["name"],
                    "args": node["args"],
                    "kwargs": node.get("kwargs") or {},
                },
                tir,
            )
        raise _Unsupported("only whole-statement calls are modeled (return f(...))",
                           hint="bind the result first: x = f(...)")
    raise _Unsupported(f"{k} expressions are not emitted yet")


def _comprehension(node: dict, tir: dict) -> str:
    """Emit a comprehension as nested compFlatMap/compFilter folds."""
    clauses = node["clauses"]
    if node["k"] == "dictcomp":
        body = f"Value.tuple [({_expr(node['key'], tir)}), ({_expr(node['value'], tir)})]"
    else:
        body = _expr(node["elt"], tir)

    def build(index: int) -> str:
        if index >= len(clauses):
            return f"[{body}]"
        clause = clauses[index]
        names = [_name(name) for name in clause["targets"]]
        conditions = " && ".join(f"Value.truthy ({_expr(cond, tir)})" for cond in clause["ifs"])
        source = f"(Value.iterList ({_expr(clause['iter'], tir)}))"
        if len(names) == 1:
            target = names[0]
            if conditions:
                source = f"(Value.compFilter (fun {target} => {conditions}) {source})"
            return f"(Value.compFlatMap (fun {target} => {build(index + 1)}) {source})"
        unpacked = f"\u00abcomp{index}\u00bb"
        pattern = f"[{', '.join(names)}]"
        guarded = f"(if {conditions} then {build(index + 1)} else [])" if conditions else build(index + 1)
        return (
            f"(Value.compFlatMap (fun {unpacked} =>\n"
            f"    match {unpacked} with\n"
            f"    | .tuple {pattern} => {guarded}\n"
            f"    | .list {pattern} => {guarded}\n"
            f"    | _ => []) {source})"
        )

    inner = build(0)
    if node["k"] == "dictcomp":
        return f"(Value.dict (Value.pairsToKvs {inner}))"
    if node["k"] == "setcomp":
        return f"(Value.fset {inner})"
    return f"(Value.list {inner})"


BUILTINS = {
    "bool": "truthyOf",
    "float": "floatOf",
    "max": "intMax",
    "min": "intMin",
    "frozenset": "fset",
    "contains": "contains",
    "is_int_list": "isIntList",
    "str_eq": "eq",
    "len": "len",
    "str": "strOf",
    "sum": "sum",
    "is_int": "isInt",
}

LAW_PREDICATES = frozenset({"is_int", "is_int_list"})


def _isinstance(target: dict, classes: dict, tir: dict) -> str:
    """Tag check against the class names: classes are not values in the model."""
    if classes.get("k") == "var":
        names = [classes["name"]]
    elif classes.get("k") == "tuple":
        names = [item["name"] for item in classes["items"] if item.get("k") == "var"]
        if len(names) != len(classes["items"]):
            raise _Unsupported("isinstance needs plain class names")
    else:
        raise _Unsupported("isinstance needs plain class names")
    rendered = _expr(target, tir)
    scalar_arms = {
        "str": "| .str _ => Value.bool true",
        "int": "| .int _ => Value.bool true",
        "bool": "| .bool _ => Value.bool true",
        "float": "| .float _ _ => Value.bool true",
        "list": "| .list _ => Value.bool true",
        "tuple": "| .tuple _ => Value.bool true",
        "dict": "| .dict _ => Value.bool true",
        "frozenset": "| .fset _ => Value.bool true",
        "Path": "| .path _ => Value.bool true",
    }
    arms = []
    for class_name in names:
        if class_name in scalar_arms:
            arms.append(scalar_arms[class_name])
        else:
            arms.append(f'| .object "{class_name}" _ => Value.bool true')
    arms.append("| _ => Value.bool false")
    return f"(match {rendered} with\n  " + "\n  ".join(arms) + ")"


def _builtin(node: dict, tir: dict) -> str:
    name = node["name"]
    if name == "isinstance" and len(node.get("args") or []) == 2:
        return _isinstance(node["args"][0], node["args"][1], tir)
    if name == "frozenset" and len(node.get("args") or []) == 1 and node["args"][0].get("k") == "set":
        return _expr(node["args"][0], tir)
    if name in ("min", "max") and len(node.get("args") or []) != 2:
        raise _Unsupported(f"{name} over an iterable is not modeled yet",
                           hint="pass exactly two values")
    mapped = BUILTINS.get(name)
    if mapped is None:
        raise _Unsupported(f"the builtin {name!r} is not modeled yet")
    if node.get("kwargs"):
        raise _Unsupported(f"keyword arguments to {name!r} are not modeled yet")
    args = " ".join(f"({_expr(arg, tir)})" for arg in node["args"])
    return f"(Value.{mapped}{' ' + args if args else ''})"


def _has_call(node: Any) -> bool:
    """Whether an expression contains a call anywhere inside it."""
    if isinstance(node, list):
        return any(_has_call(item) for item in node)
    if not isinstance(node, dict):
        return False
    if node.get("k") == "call":
        return True
    return any(_has_call(value) for value in node.values())


def _call(node: dict, tir: dict) -> str:
    """Emit a call statement, hoisting calls nested in its arguments."""
    counter = [0]
    bindings: list[tuple[str, dict]] = []
    args = [_rewrite_calls(arg, counter, bindings) for arg in node.get("args") or []]
    fn = node["fn"]
    if fn.get("k") == "attr" and _has_call(fn.get("value") or {}):
        fn = {**fn, "value": _rewrite_calls(fn["value"], counter, bindings)}
    inner = _call_plain({**node, "fn": fn, "args": args}, tir)
    for name, call in reversed(bindings):
        inner = f"(match {_call_plain(call, tir)} with\n  | .ok {name} => {inner}\n  | e => e)"
    return inner


def _call_plain(node: dict, tir: dict) -> str:
    fn = node["fn"]
    classes = tir.get("classes") or []
    if fn.get("k") == "var":
        for entry in classes:
            if entry["name"] == fn["name"]:
                if node.get("kwargs"):
                    raise _Unsupported("keyword arguments are not modeled yet")
                args = " ".join(f"({_expr(arg, tir)})" for arg in node.get("args") or [])
                init = next((m for m in entry["methods"] if m["name"] == "__init__"), None)
                defaults = entry.get("attributes") or []
                fields = ", ".join(
                    f'Value.str {_chars(attribute["name"])}, {_expr(attribute["value"], tir)}'
                    for attribute in defaults
                )
                instance = f'(.object "{entry["name"]}" [{fields}])'
                if init is None:
                    if args:
                        raise _Unsupported(
                            f"the class {entry['name']!r} takes no arguments without __init__"
                        )
                    return f'(.ok {instance})'
                call = f'{_prefix_name(tir, init["function"])} {instance}'
                return f'({call} {args})' if args else f'({call})'
        if fn["name"] == "Path":
            if node.get("kwargs"):
                raise _Unsupported("keyword arguments are not modeled yet")
            args = node.get("args") or []
            if len(args) != 1:
                raise _Unsupported("Path(...) takes exactly one argument")
            return f'(Value.pathNew ({_expr(args[0], tir)}))'
    if fn.get("k") == "attr":
        if node.get("kwargs"):
            raise _Unsupported("keyword arguments are not modeled yet")
        args = [f"({_expr(arg, tir)})" for arg in node.get("args") or []]
        if fn["value"].get("k") == "var":
            for entry in classes:
                if entry["name"] == fn["value"]["name"]:
                    method = next(
                        (m for m in entry["methods"] if m["name"] == fn["name"]), None
                    )
                    if method is None or method.get("kind") == "property":
                        raise _Unsupported(
                            f"the method {fn['name']!r} of {entry['name']!r} is not callable"
                        )
                    function = _prefix_name(tir, method["function"])
                    rendered = (" " + " ".join(args)) if args else ""
                    if method.get("kind") == "classmethod":
                        return f'({function} (.object "{entry["name"]}" []){rendered})'
                    return f"({function}{rendered})"
        return _method_dispatch(tir, _expr(fn["value"], tir), fn["name"], args)
    if fn.get("k") != "var":
        raise _Unsupported("only calls to named functions are modeled")
    if fn["name"] in ("json.dumps", "json.loads"):
        if node.get("kwargs"):
            raise _Unsupported("keyword arguments are not modeled yet")
        args = node.get("args") or []
        if len(args) != 1:
            raise _Unsupported(f"{fn['name']} takes exactly one argument")
        builder = "jsonDumps" if fn["name"] == "json.dumps" else "jsonLoads"
        return f"(Value.{builder} ({_expr(args[0], tir)}))"
    name = _prefix_name(tir, fn["name"])
    if node.get("kwargs"):
        raise _Unsupported("keyword arguments are not modeled yet")
    args = " ".join(f"({_expr(arg, tir)})" for arg in node["args"])
    return f"({name}{' ' + args if args else ''})"


def _rewrite_calls(node: Any, counter: list[int], bindings: list[tuple[str, dict]],
                   strict: bool = True) -> Any:
    """Bind every call to a function of the module, left to right.

    A call under `and`/`or`/a conditional would be evaluated unconditionally,
    so it is rejected instead of changing the meaning of the expression.
    """
    if isinstance(node, list):
        return [_rewrite_calls(item, counter, bindings, strict) for item in node]
    if not isinstance(node, dict):
        return node
    k = node.get("k")
    if k == "call" and node.get("fn", {}).get("k") in ("var", "attr"):
        if not strict:
            raise _Unsupported("a call in a short-circuit position is not modeled yet")
        rewritten = dict(node)
        rewritten["args"] = [
            _rewrite_calls(arg, counter, bindings, strict) for arg in node.get("args", [])
        ]
        name = f"_t{counter[0]}"
        counter[0] += 1
        bindings.append((name, rewritten))
        return {"k": "var", "name": name}
    child_strict = strict and k not in ("boolop", "ifexp")
    return {
        key: _rewrite_calls(value, counter, bindings, child_strict)
        if isinstance(value, (dict, list))
        else value
        for key, value in node.items()
    }


def _outcome_expr(node: dict, tir: dict) -> str:
    counter = [0]
    bindings: list[tuple[str, dict]] = []
    rewritten = _rewrite_calls(node, counter, bindings)
    body = f".ok ({_expr(rewritten, tir)})"
    for name, call in reversed(bindings):
        body = f"(match {_call(call, tir)} with\n  | .ok {name} => {body}\n  | e => e)"
    return body


def _references(body: list) -> set[str]:
    found: set[str] = set()

    def walk(node: Any) -> None:
        if isinstance(node, list):
            for item in node:
                walk(item)
        elif isinstance(node, dict):
            if node.get("k") == "var":
                found.add(node["name"])
            for value in node.values():
                walk(value)

    walk(body)
    return found


def _stmts(body: list, tir: dict, cont: str = DEFAULT_END,
           owner: str = "fn", loops: list[int] | None = None,
           bound: set[str] | None = None, brk: str | None = None,
           cont_loop: str | None = None) -> str:
    if loops is None:
        loops = [0]
    if bound is None:
        bound = set()
    if not body:
        return cont
    first, rest = body[0], body[1:]
    k = first["k"]
    if k == "return":
        value = first["value"]
        if _is_call(value):
            return _call(value, tir)
        if _has_call(value):
            counter = [0]
            bindings = []
            rewritten = _rewrite_calls(value, counter, bindings)
            inner = f".ok ({_expr(rewritten, tir)})"
            for name, call in reversed(bindings):
                inner = f"(match {_call_plain(call, tir)} with\n  | .ok {name} => {inner}\n  | e => e)"
            return inner
        return f".ok ({_expr(value, tir)})"
    if k == "break":
        if brk is None:
            raise _Unsupported("break outside a loop")
        return f"({brk})"
    if k == "raise":
        message = _exception_message(first.get("message"))
        return f'.exc (.{first["exc"]} "{message}")'
    if k == "try":
        if _has_early_exit(first["body"]):
            raise _Unsupported(
                "return, break or continue inside a try body is not modeled yet",
                hint="move the control flow out of the try block",
            )
        rest = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)
        writes: set[str] = set()
        _try_writes(first["body"], writes)
        state = [_name(name) for name in sorted(writes)]
        marker = f".ok (Value.tuple [{', '.join(state)}])" if state else ".ok Value.none"
        body = _stmts(first["body"], tir, marker, owner=owner, loops=loops, bound=set(bound))
        index = loops[0]
        loops[0] += 1
        exc_name = f"«try{index}:exc»"
        msg_name = f"«try{index}:msg»"
        handlers = _handlers(first["handlers"], tir, rest, owner=owner, loops=loops,
                             bound=bound, brk=brk, cont_loop=cont_loop,
                             exc_name=exc_name, msg_name=msg_name)
        ok_pattern = f".ok (.tuple [{', '.join(state)}])" if state else ".ok _"
        fallback = '| .ok _ => .exc (.valueError "try state")\n' if state else ""
        return (f"(match ({body} : Outcome) with\n"
                f"| {ok_pattern} => {rest}\n"
                f"{fallback}"
                f"| .exc {exc_name} => ({handlers})\n"
                f"| .exhausted => .exhausted)")
    if k == "continue":
        if cont_loop is None:
            raise _Unsupported("continue outside a loop")
        return f"({cont_loop})"
    if k == "let":
        value = first["value"]
        name = _name(first["name"])
        inner_bound = bound | {first["name"]}
        if _is_call(value):
            inner = _stmts(rest, tir, cont, owner=owner, loops=loops,
                           bound=inner_bound, brk=brk, cont_loop=cont_loop)
            return f"(match {_call(value, tir)} with\n  | .ok {name} => {inner}\n  | e => e)"
        if _has_call(value):
            counter = [0]
            bindings = []
            rewritten = _rewrite_calls(value, counter, bindings)
            inner = (f"(let {name} := {_expr(rewritten, tir)}; "
                     f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=inner_bound, brk=brk, cont_loop=cont_loop)})")
            for binding_name, call in reversed(bindings):
                inner = (f"(match {_call_plain(call, tir)} with\n  | .ok {binding_name} => {inner}\n  | e => e)")
            return inner
        return (f"(let {name} := {_expr(value, tir)}; "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=inner_bound, brk=brk, cont_loop=cont_loop)})")
    if k == "unpack":
        counter = [0]
        unpack_bindings: list[tuple[str, dict]] = []
        original = first["value"]
        names = [_name(name) for name in first["names"]]
        inner = _stmts(rest, tir, cont, owner=owner, loops=loops,
                      bound=bound | set(first["names"]), brk=brk, cont_loop=cont_loop)
        if _is_call(original):
            scrutinee = _call(original, tir)
        else:
            value = _rewrite_calls(original, counter, unpack_bindings)
            scrutinee = f"(.ok ({_expr(value, tir)}) : Outcome)"
        pattern = f"[{', '.join(names)}]"
        arms = [
            f"  | .ok (.tuple {pattern}) => {inner}",
            f"  | .ok (.list {pattern}) => {inner}",
            '  | .ok _ => .exc (.valueError "unpack length mismatch")',
            "  | e => e",
        ]
        result = f"(match {scrutinee} with\n" + "\n".join(arms) + ")"
        for name, call in reversed(unpack_bindings):
            result = f"(match {_call_plain(call, tir)} with\n  | .ok {name} => {result}\n  | e => e)"
        return result
    if k == "with":
        if _has_early_exit(first["body"]):
            raise _Unsupported(
                "return, break or continue inside a with body is not modeled yet",
                hint="move the control flow out of the with block",
            )
        index = loops[0]
        loops[0] += 1
        mgr = f"«with{index}:mgr»"
        rest_code = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)
        enter_call = _method_dispatch(tir, mgr, "__enter__", [])
        exit_call = _method_dispatch(tir, mgr, "__exit__", ["Value.none", "Value.none", "Value.none"])
        exc_call = _method_dispatch(
            tir, mgr, "__exit__",
            ["Value.none", f"(Value.str (PyExc.message «with{index}:exc»).toList)", "Value.none"],
        )
        verdict = f"«with{index}:verdict»"
        may_suppress = _exit_may_suppress(tir, first["context"])
        suppress = (f"(match {exc_call} with\n"
                    f"| .ok {verdict} =>\n"
                    f"  (match Value.truthy {verdict} with\n"
                    f"  | true => (show Outcome from {rest_code})\n"
                    f"  | false => Outcome.exc «with{index}:exc»)\n"
                    f"| e => e)")
        if not may_suppress:
            suppress = (f"(match {exc_call} with"
                        f" | .ok _ => Outcome.exc «with{index}:exc» | e => e)")
        writes: set[str] = set()
        _try_writes(first["body"], writes)
        if may_suppress and writes - bound:
            names = ", ".join(sorted(writes - bound))
            raise _Unsupported(
                f"names first bound inside the with body ({names}) are not "
                "visible if __exit__ suppresses the exception",
                hint="bind them before the with block, or make __exit__ return False",
            )
        state = [_name(name) for name in sorted(writes)]
        marker = f".ok (Value.tuple [{', '.join(state)}])" if state else ".ok Value.none"
        body = _stmts(first["body"], tir, marker, owner=owner, loops=loops,
                      bound=set(bound), brk=brk, cont_loop=cont_loop)
        bind = _name(first["name"]) if first.get("name") else "_"
        context = first["context"]
        ctx = _call(context, tir) if _is_call(context) else f".ok ({_expr(context, tir)})"
        ok_pattern = f".ok (.tuple [{', '.join(state)}])" if state else ".ok _"
        return (f"(match ({ctx} : Outcome) with\n"
                f"| .ok {mgr} =>\n"
                f"  (match {enter_call} with\n"
                f"  | .ok {bind} =>\n"
                f"    (match ({body} : Outcome) with\n"
                f"    | {ok_pattern} => (match {exit_call} with | .ok _ => {rest_code} | e => e)\n"
                + ('    | .ok _ => .exc (.valueError \"with state\")\n' if state else "")
                + f"    | .exc «with{index}:exc» => {suppress}\n"
                f"    | .exhausted => .exhausted)\n"
                f"  | e => e)\n"
                f"| e => e)")
    if k == "setattr":
        target = _name(first["name"])
        rest_code = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)
        return (f'(let {target} := Value.setAttr ({_expr(first["value"], tir)}) '
                f'(.str "{first["attr"]}".toList) {target}; {rest_code})')
    if k == "setitem":
        name = _name(first["name"])
        return (f"(let {name} := Value.setItem {name} ({_expr(first['index'], tir)}) ({_expr(first['value'], tir)}); "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)})")
    if k == "augassign":
        op = BINOPS.get(first["op"])
        if op is None:
            raise _Unsupported(f"the operator {first['op']!r} is not modeled yet")
        name = _name(first["name"])
        return (f"(let {name} := Value.{op} {name} ({_expr(first['value'], tir)}); "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)})")
    if k == "if":
        after = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)
        return (f"(if Value.truthy ({_expr(first['test'], tir)}) then "
                f"{_stmts(first['body'], tir, after, owner=owner, loops=loops, bound=set(bound), brk=brk, cont_loop=cont_loop)} else "
                f"{_stmts(first['orelse'], tir, after, owner=owner, loops=loops, bound=set(bound), brk=brk, cont_loop=cont_loop)})")
    if k == "assert":
        return (f"(if Value.truthy ({_expr(first['test'], tir)}) then "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)} "
                f"else .exc (.valueError \"assertion failed\"))")
    if k == "print":
        rest_code = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)
        for argument in reversed(first["args"]):
            rest_code = f"(let _ := ({_expr(argument, tir)}); {rest_code})"
        return rest_code
    if k == "callstmt":
        call = first["call"]
        if call.get("k") != "call":
            raise _Unsupported("only calls are allowed as expression statements")
        return (f"(match {_call(call, tir)} with | .ok _ => "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)} | e => e)")
    if k == "for":
        if "iter" not in first:
            raise _Unsupported(
                "C-style for loops are not modeled yet",
                hint="they land with the fuel-based evaluator of PLAN.md")
        target = _name(first["target"])
        items = _unroll(first["iter"])
        if items is not None:
            after = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound, brk=brk, cont_loop=cont_loop)
            result = after
            for item in reversed(items):
                body_code = _stmts(first["body"], tir, result, owner=owner, loops=loops, bound=bound,
                                   brk=after, cont_loop=result)
                result = f"(let {target} := {_expr(item, tir)}; {body_code})"
            return result
        writes: set[str] = set()
        _loop_writes(first["body"], writes)
        if first["target"] in _references(rest):
            writes.add(first["target"])
        missing = sorted(writes - bound)
        if missing:
            raise _Unsupported(
                f"loop state {missing} must be bound before the loop",
                hint="initialize it before the loop; an unbound name after an empty loop is an error")
        state = [_name(name) for name in sorted(writes)]
        index = loops[0]
        loops[0] += 1
        helper = f"\u00ab{owner}:loop{index}\u00bb"
        rest_name = f"\u00ab{owner}:loop{index}:rest\u00bb"
        xs_name = f"\u00ab{owner}:loop{index}:xs\u00bb"
        params = "".join(f" ({name} : Value)" for name in state)
        threaded = " ".join(state)
        packed = ", ".join(state)
        pattern = f"[{packed}]"
        next_iteration = f"({helper} (.list {rest_name}) {threaded})"
        body_expr = _stmts(first["body"], tir, next_iteration,
                           owner=owner, loops=loops, bound=set(bound),
                           brk=f".ok (.tuple {pattern})", cont_loop=next_iteration)
        after = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound | writes)
        return (
            f"(let rec {helper} ({xs_name} : Value){params} : Outcome :=\n"
            f"  match {xs_name} with\n"
            f"  | .list [] => .ok (.tuple {pattern})\n"
            f"  | .list ({target} :: {rest_name}) => {body_expr}\n"
            f"  | _ => .exc (.typeError \"object is not iterable\")\n"
            f"match {helper} ({_expr(first['iter'], tir)}) {threaded} with\n"
            f"| .ok (.tuple {pattern}) => {after}\n"
            f"| .ok _ => .exc (.valueError \"loop state\")\n"
            f"| e => e)")
    if k == "while":
        writes: set[str] = set()
        _loop_writes(first["body"], writes)
        missing = sorted(writes - bound)
        if missing:
            raise _Unsupported(
                f"loop state {missing} must be bound before the loop",
                hint="initialize it before the loop; fuel runs out instead of diverging")
        state = [_name(name) for name in sorted(writes)]
        index = loops[0]
        loops[0] += 1
        helper = f"\u00ab{owner}:loop{index}\u00bb"
        fuel_name = f"\u00ab{owner}:loop{index}:fuel\u00bb"
        pred_name = f"\u00ab{owner}:loop{index}:pred\u00bb"
        params = "".join(f" ({name} : Value)" for name in state)
        threaded = " ".join(state)
        packed = ", ".join(state)
        pattern = f"[{packed}]"
        next_iteration = f"({helper} {pred_name} {threaded})"
        body_expr = _stmts(first["body"], tir, next_iteration,
                           owner=owner, loops=loops, bound=set(bound),
                           brk=f".ok (.tuple {pattern})", cont_loop=next_iteration)
        after = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound | writes)
        return (
            f"(let rec {helper} ({fuel_name} : Nat){params} : Outcome :=\n"
            f"  match {fuel_name} with\n"
            f"  | 0 => .exhausted\n"
            f"  | {pred_name} + 1 =>\n"
            f"    if Value.truthy ({_expr(first['test'], tir)}) then {body_expr}\n"
            f"    else .ok (.tuple {pattern})\n"
            f"match {helper} {MAX_FUEL} {threaded} with\n"
            f"| .ok (.tuple {pattern}) => {after}\n"
            f"| .ok _ => .exc (.valueError \"loop state\")\n"
            f"| e => e)")
    raise _Unsupported(f"{k} statements are not emitted yet")


EXCEPTION_CONSTRUCTORS = (
    "typeError",
    "valueError",
    "indexError",
    "keyError",
    "zeroDivisionError",
    "recursionError",
    "attributeError",
)


def _lean_string(text: str) -> str:
    """Escape a Python string for a Lean string literal."""
    return (
        text.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "\\r")
        .replace("\t", "\\t")
    )


def _exception_message(node: dict | None) -> str:
    """Render the raised message: only a literal string survives the model."""
    if node is not None and node.get("k") == "const" and node.get("pytype") == "str":
        return _lean_string(str(node.get("value") or ""))
    return ""


def _has_early_exit(body: list) -> bool:
    """Return whether a statement list can leave its enclosing block."""
    for statement in body:
        k = statement["k"]
        if k in ("return", "break", "continue"):
            return True
        if k == "if" and (_has_early_exit(statement["body"]) or _has_early_exit(statement["orelse"])):
            return True
        if k in ("for", "while") and _has_early_exit(statement["body"]):
            return True
        if k == "try" and (
            _has_early_exit(statement["body"])
            or any(_has_early_exit(handler["body"]) for handler in statement["handlers"])
        ):
            return True
    return False


def _handlers(handlers: list, tir: dict, rest: str, *, owner: str, loops: list[int],
              bound: set[str], brk: str | None, cont_loop: str | None,
              exc_name: str, msg_name: str) -> str:
    """Emit the ordered `except` arms of a try statement."""
    arms: list[str] = []
    covered: set[str] = set()
    for handler in handlers:
        body = _stmts(handler["body"], tir, rest, owner=owner, loops=loops,
                      bound=set(bound), brk=brk, cont_loop=cont_loop)
        name = handler.get("name")
        if name:
            body = f"(let {_name(name)} := Value.str {msg_name}.toList; {body})"
        types = handler["types"]
        targets = list(EXCEPTION_CONSTRUCTORS) if None in types else [
            ctor for ctor in EXCEPTION_CONSTRUCTORS if ctor in types
        ]
        for ctor in targets:
            if ctor in covered:
                continue
            covered.add(ctor)
            arms.append(f"| .{ctor} {msg_name} => {body}")
    if len(covered) < len(EXCEPTION_CONSTRUCTORS):
        arms.append(f"| _ => .exc {exc_name}")
    return (f"match {exc_name} with\n" + "\n".join(arms))


def _returns(body: list) -> list:
    """Every `return` value expression reachable in a statement list."""
    found: list = []
    for statement in body:
        k = statement["k"]
        if k == "return":
            found.append(statement["value"])
        elif k == "if":
            found.extend(_returns(statement["body"]))
            found.extend(_returns(statement["orelse"]))
        elif k in ("for", "while"):
            found.extend(_returns(statement["body"]))
        elif k == "try":
            found.extend(_returns(statement["body"]))
            for handler in statement["handlers"]:
                found.extend(_returns(handler["body"]))
        elif k == "with":
            found.extend(_returns(statement["body"]))
    return found


def _literal_falsy(expr: dict) -> bool:
    """Whether a return expression is a literal Python-falsy constant."""
    if expr.get("k") != "const":
        return False
    return (expr.get("pytype") == "NoneType"
            or (expr.get("pytype") == "bool" and expr.get("value") is False))


def _exit_may_suppress(tir: dict, context: dict) -> bool:
    """Whether `__exit__` may return a truthy verdict.

    Conservative: an unknown manager class, or any non-literal return,
    counts as suppressing. Literal `False`/`None` returns never suppress.
    """
    classes = {entry["name"] for entry in tir.get("classes", [])}
    callee = context.get("fn") or {}
    if context.get("k") != "call" or callee.get("k") != "var" or callee.get("name") not in classes:
        return True
    for fn in tir.get("functions", []):
        if fn["name"] == f"{callee['name']}.__exit__":
            returns = _returns(fn["body"])
            return not all(_literal_falsy(value) for value in returns)
    return True


def _try_writes(body: list, writes: set[str]) -> None:
    """Collect every name a try body may rebind, so the marker carries state."""
    for statement in body:
        k = statement["k"]
        if k in ("let", "augassign", "setitem"):
            writes.add(statement["name"])
        elif k == "if":
            _try_writes(statement["body"], writes)
            _try_writes(statement["orelse"], writes)
        elif k in ("for", "while"):
            _try_writes(statement["body"], writes)
        elif k == "try":
            _try_writes(statement["body"], writes)


def _loop_writes(body: list, writes: set[str]) -> None:
    for statement in body:
        k = statement["k"]
        if k in ("let", "augassign", "setitem"):
            writes.add(statement["name"])
        elif k == "if":
            _loop_writes(statement["body"], writes)
            _loop_writes(statement["orelse"], writes)
        elif k in ("for", "while"):
            raise _Unsupported("nested loops are not modeled yet",
                               hint="they land with the fuel-based evaluator of PLAN.md")
        elif k == "try":
            _loop_writes(statement["body"], writes)
            for handler in statement["handlers"]:
                _loop_writes(handler["body"], writes)
        elif k == "return":
            continue
        elif k not in ("assert", "callstmt", "print", "break", "continue", "raise"):
            raise _Unsupported(f"{k} inside a loop body is not modeled yet")


MAX_UNROLL = 100

MAX_FUEL = 1000


def _unroll(node: dict) -> list[dict] | None:
    """The static iterations of a loop, or None when the bound is not literal."""
    if node.get("k") in ("list", "tuple"):
        return node["items"]
    if node.get("k") == "builtin" and node.get("name") == "range":
        args = node.get("args") or []
        if len(args) != 1:
            return None
        bound = args[0]
        if bound.get("k") != "const" or bound.get("pytype") != "int":
            return None
        count = bound["value"]
        if not isinstance(count, int) or count < 0 or count > MAX_UNROLL:
            return None
        return [{"k": "const", "pytype": "int", "value": index} for index in range(count)]
    return None


def _function(fn: dict, tir: dict) -> str:
    params = " ".join(_name(p) for p in fn["params"])
    signature = f"({params} : Value)" if params else ""
    end = ".ok .none"
    if fn["name"].endswith(".__init__") and fn["params"]:
        end = f".ok {_name(fn['params'][0])}"
    body = _stmts(fn["body"], tir, end, owner=fn["name"], bound=set(fn["params"]))
    return f"def {_prefix_name(tir, fn['name'])} {signature} : Outcome :=\n  {body}\n".replace(
        "  \n", "\n")


def law_ident(name: str) -> str:
    return _name(name) or "law"


def _law_def(ident: str, kind: str, arity: int, expr: dict, params: tuple[str, ...],
             context: dict) -> str:
    signature = " ".join(f"({_name(p)} : Value)" for p in params)
    head = f"def «{ident}:{kind}/{arity}»"
    if signature:
        head += f" {signature}"
    return f"{head} : Outcome :=\n  {_outcome_expr(expr, context)}\n"


def _proof_block(proof: str) -> str:
    lines = proof.strip().splitlines() or ["trivial"]
    return "\n".join(f"  {line}" for line in lines)


def emit_law(
    law: Any,
    *,
    params: tuple[str, ...] = (),
    tir: dict[str, Any] | None = None,
    proof: str | None = None,
    include_header: bool = True,
) -> EmitResult:
    """Emit `requires`/`ensures` definitions and the theorem statement.

    The statement comes from the translator; the proof is the only text the
    user supplies. A law without a proof is rejected, never emitted as
    `sorry`.
    """
    from testme.tir import translate_expression

    context = tir or {}
    defined = frozenset(fn["name"] for fn in context.get("functions", [])) | {
        entry["name"] for entry in context.get("classes", [])
    }
    variables = frozenset(params)
    ident = law_ident(law.name)
    arity = len(params)
    extra = LAW_PREDICATES - defined
    requires, requires_diagnostics = translate_expression(
        law.requires, defined=defined, variables=variables, builtins=extra,
        filename=f"<{ident}:requires>",
    )
    ensures, ensures_diagnostics = translate_expression(
        law.ensures, defined=defined, variables=variables, builtins=extra,
        filename=f"<{ident}:ensures>",
    )
    diagnostics = requires_diagnostics + ensures_diagnostics
    if diagnostics:
        return EmitResult(False, None, diagnostics)
    proof_text = proof if proof is not None else law.proof
    if proof_text is None or not proof_text.strip():
        return EmitResult(False, None, (
            Diagnostic("TM3002", "no proof supplied for law",
                       hint="pass proof=... or set proof= in @law"),
        ))
    from testme.audit import audit_proof

    proof_findings = audit_proof(proof_text, filename=f"<{ident}:proof>")
    if proof_findings:
        return EmitResult(False, None, proof_findings)
    assert requires is not None and ensures is not None
    if requires.get("k") == "const" and not requires.get("value"):
        return EmitResult(False, None, (
            Diagnostic(
                "TM5011",
                "requires is unsatisfiable: the law would be vacuously true",
                hint="state a reachable domain in requires",
            ),
        ))
    try:
        requires_def = _law_def(ident, "requires", arity, requires, params, context)
        ensures_def = _law_def(ident, "ensures", arity, ensures, params, context)
    except _Unsupported as exc:
        return EmitResult(False, None, (Diagnostic("TM1003", exc.message, hint=exc.hint),))
    options = ["set_option maxRecDepth 10000"]
    if getattr(law, "max_heartbeats", None):
        options.append(f"set_option maxHeartbeats {int(law.max_heartbeats)}")
    parts = [
        *options,
        "namespace TestmeLaws",
        "",
        requires_def,
        ensures_def,
    ]
    binders = " ".join(f"({_name(p)} : Value)" for p in params)
    args = " ".join(_name(p) for p in params)
    application = f" {args}" if args else ""
    theorem = (
        f"theorem «{ident}»{(' ' + binders) if binders else ''}\n"
        f"    (requires : «{ident}:requires/{arity}»{application} = .ok (.bool true)) :\n"
        f"    «{ident}:ensures/{arity}»{application} = .ok (.bool true) := by\n"
        f"{_proof_block(proof_text)}\n"
    )
    parts.extend([theorem, "end TestmeLaws"])
    body = "\n".join(parts)
    if include_header:
        body = "import Testme\n\nopen Testme\n\n" + body
    return EmitResult(True, body, ())


def _call_dependencies(function: dict[str, Any]) -> set[str]:
    names: set[str] = set()
    stack: list[Any] = [function]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            if node.get("k") == "call":
                target = node.get("fn")
                if isinstance(target, dict) and target.get("k") == "var":
                    names.add(target["name"])
            stack.extend(node.values())
        elif isinstance(node, list):
            stack.extend(node)
    return names


def _order_functions(functions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Order functions so callees come first (Lean needs them declared)."""
    known = {function["name"] for function in functions}
    dependencies = {
        function["name"]: (_call_dependencies(function) & known) - {function["name"]}
        for function in functions
    }
    ordered: list[dict[str, Any]] = []
    done: set[str] = set()
    pending = list(functions)
    while pending:
        ready = next(
            (function for function in pending if dependencies[function["name"]] <= done), None
        )
        if ready is None:
            ordered.extend(pending)
            break
        ordered.append(ready)
        done.add(ready["name"])
        pending.remove(ready)
    return ordered


def emit_module(tir: dict[str, Any]) -> EmitResult:
    if not tir or tir.get("schema") != "testme.tir/v1":
        return EmitResult(False, None, (Diagnostic("TM1003", "not a testme.tir/v1 module"),))
    functions = tir.get("functions", [])
    if not functions and not tir.get("assignments"):
        return EmitResult(False, None, (Diagnostic("TM1003", "the module defines no function"),))
    parts: list[str] = []
    diagnostics: list[Diagnostic] = []
    for assignment in tir.get("assignments", []):
        try:
            parts.append(
                f"def {_name(assignment['name'])} : Value :=\n"
                f"  {_expr(assignment['value'], tir)}"
            )
        except _Unsupported as exc:
            diagnostics.append(Diagnostic(
                "TM1003", f"{assignment['name']}: {exc.message}",
                hint=exc.hint))
    for fn in _order_functions(functions):
        if any(decorator == "law" or decorator.startswith("law(")
               for decorator in fn.get("decorators", ())):
            continue
        try:
            parts.append(_function(fn, tir))
        except _Unsupported as exc:
            diagnostics.append(Diagnostic(
                "TM1003", f"{fn['name']}: {exc.message}",
                hint=exc.hint))
    if diagnostics:
        return EmitResult(False, None, tuple(diagnostics))
    return EmitResult(True, "import Testme\n\nopen Testme\n\n" + "\n".join(parts), ())
