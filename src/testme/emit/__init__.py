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

DEFAULT_END = ".ok .none"

BINOPS = {
    "add": "add",
    "sub": "sub",
    "mul": "mul",
    "floordiv": "floordiv",
    "mod": "mod",
    "cdiv": "truncdiv",
    "cmod": "truncmod",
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


def _name(name: str) -> str:
    return "".join(c if c.isalnum() or c == "_" else "_" for c in name)


def _prefix_name(tir: dict, name: str) -> str:
    return _name(tir.get("prefix", "")) + _name(name)


def _is_call(node: dict) -> bool:
    return node.get("k") == "call" and node.get("fn", {}).get("k") in ("var", "builtin")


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
        raise _Unsupported(f"a {pytype} constant is not in the Lean value model yet",
                           hint="PLAN.md v1 leaves floats out; use int, str, bool or None")
    if k == "var":
        return _name(node["name"])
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
        if op == "is":
            return f"(Value.eq ({left}) ({right}))"
        if op == "isnot":
            return f"(Value.not (Value.eq ({left}) ({right})))"
        if op == "noteq":
            return f"(Value.not (Value.eq ({left}) ({right})))"
        mapped = CMPOPS.get(op)
        if mapped is None:
            raise _Unsupported(f"the comparison {op!r} is not modeled yet")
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
    if k == "builtin":
        return _builtin(node, tir)
    if k == "call":
        raise _Unsupported("only whole-statement calls are modeled (return f(...))",
                           hint="bind the result first: x = f(...)")
    raise _Unsupported(f"{k} expressions are not emitted yet")


BUILTINS = {
    "contains": "contains",
    "str_eq": "eq",
    "len": "len",
}


def _builtin(node: dict, tir: dict) -> str:
    name = node["name"]
    mapped = BUILTINS.get(name)
    if mapped is None:
        raise _Unsupported(f"the builtin {name!r} is not modeled yet")
    args = " ".join(f"({_expr(arg, tir)})" for arg in node["args"])
    return f"(Value.{mapped}{' ' + args if args else ''})"


def _call(node: dict, tir: dict) -> str:
    fn = node["fn"]
    name = _prefix_name(tir, fn["name"])
    if node.get("kwargs"):
        raise _Unsupported("keyword arguments are not modeled yet")
    args = " ".join(f"({_expr(arg, tir)})" for arg in node["args"])
    return f"({name}{' ' + args if args else ''})"


def _stmts(body: list, tir: dict, cont: str = DEFAULT_END) -> str:
    if not body:
        return cont
    first, rest = body[0], body[1:]
    k = first["k"]
    if k == "return":
        value = first["value"]
        if _is_call(value):
            return _call(value, tir)
        return f".ok {_expr(value, tir)}"
    if k == "let":
        value = first["value"]
        name = _name(first["name"])
        if _is_call(value):
            inner = _stmts(rest, tir, cont)
            return f"(match {_call(value, tir)} with\n  | .ok {name} => {inner}\n  | e => e)"
        return f"(let {name} := {_expr(value, tir)}; {_stmts(rest, tir, cont)})"
    if k == "augassign":
        op = BINOPS.get(first["op"])
        if op is None:
            raise _Unsupported(f"the operator {first['op']!r} is not modeled yet")
        name = _name(first["name"])
        return (f"(let {name} := Value.{op} {name} {_expr(first['value'], tir)}; "
                f"{_stmts(rest, tir, cont)})")
    if k == "if":
        after = _stmts(rest, tir, cont)
        return (f"(if Value.truthy ({_expr(first['test'], tir)}) then "
                f"{_stmts(first['body'], tir, after)} else {_stmts(first['orelse'], tir, after)})")
    if k == "assert":
        return (f"(if Value.truthy ({_expr(first['test'], tir)}) then {_stmts(rest, tir, cont)} "
                f"else .exc (.valueError \"assertion failed\"))")
    if k == "callstmt":
        call = first["call"]
        if call.get("k") != "call":
            raise _Unsupported("only calls are allowed as expression statements")
        return (f"(match {_call(call, tir)} with | .ok _ => {_stmts(rest, tir, cont)} | e => e)")
    if k in ("while", "for"):
        raise _Unsupported(f"{k} loops are not emitted yet",
                           hint="loops land with the fuel-based evaluator of PLAN.md")
    raise _Unsupported(f"{k} statements are not emitted yet")


def _function(fn: dict, tir: dict) -> str:
    params = " ".join(_name(p) for p in fn["params"])
    signature = f"({params} : Value)" if params else ""
    body = _stmts(fn["body"], tir)
    return f"def {_prefix_name(tir, fn['name'])} {signature} : Outcome :=\n  {body}\n".replace(
        "  \n", "\n")


def emit_module(tir: dict[str, Any]) -> EmitResult:
    if not tir or tir.get("schema") != "testme.tir/v1":
        return EmitResult(False, None, (Diagnostic("TM1003", "not a testme.tir/v1 module"),))
    functions = tir.get("functions", [])
    if not functions:
        return EmitResult(False, None, (Diagnostic("TM1003", "the module defines no function"),))
    parts: list[str] = []
    diagnostics: list[Diagnostic] = []
    for fn in functions:
        try:
            parts.append(_function(fn, tir))
        except _Unsupported as exc:
            diagnostics.append(Diagnostic(
                "TM1003", f"{fn['name']}: {exc.message}",
                hint=exc.hint))
    if diagnostics:
        return EmitResult(False, None, tuple(diagnostics))
    return EmitResult(True, "import Testme\n\nopen Testme\n\n" + "\n".join(parts), ())
