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
    return node.get("k") == "call" and node.get("fn", {}).get("k") == "var"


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
    if k == "dict":
        pairs: list[str] = []
        for item in node["items"]:
            pairs.append(_expr(item["key"], tir))
            pairs.append(_expr(item["value"], tir))
        return f"Value.dict [{', '.join(pairs)}]"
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


BUILTINS = {
    "contains": "contains",
    "is_int_list": "isIntList",
    "str_eq": "eq",
    "len": "len",
    "sum": "sum",
}

LAW_PREDICATES = frozenset({"is_int_list"})


def _builtin(node: dict, tir: dict) -> str:
    name = node["name"]
    mapped = BUILTINS.get(name)
    if mapped is None:
        raise _Unsupported(f"the builtin {name!r} is not modeled yet")
    if node.get("kwargs"):
        raise _Unsupported(f"keyword arguments to {name!r} are not modeled yet")
    args = " ".join(f"({_expr(arg, tir)})" for arg in node["args"])
    return f"(Value.{mapped}{' ' + args if args else ''})"


def _call(node: dict, tir: dict) -> str:
    fn = node["fn"]
    if fn.get("k") != "var":
        raise _Unsupported("only calls to named functions are modeled")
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
    if k == "call" and node.get("fn", {}).get("k") == "var":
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
           bound: set[str] | None = None) -> str:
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
        return f".ok ({_expr(value, tir)})"
    if k == "let":
        value = first["value"]
        name = _name(first["name"])
        inner_bound = bound | {first["name"]}
        if _is_call(value):
            inner = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=inner_bound)
            return f"(match {_call(value, tir)} with\n  | .ok {name} => {inner}\n  | e => e)"
        return (f"(let {name} := {_expr(value, tir)}; "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=inner_bound)})")
    if k == "augassign":
        op = BINOPS.get(first["op"])
        if op is None:
            raise _Unsupported(f"the operator {first['op']!r} is not modeled yet")
        name = _name(first["name"])
        return (f"(let {name} := Value.{op} {name} {_expr(first['value'], tir)}; "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound)})")
    if k == "if":
        after = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound)
        return (f"(if Value.truthy ({_expr(first['test'], tir)}) then "
                f"{_stmts(first['body'], tir, after, owner=owner, loops=loops, bound=set(bound))} else "
                f"{_stmts(first['orelse'], tir, after, owner=owner, loops=loops, bound=set(bound))})")
    if k == "assert":
        return (f"(if Value.truthy ({_expr(first['test'], tir)}) then "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound)} "
                f"else .exc (.valueError \"assertion failed\"))")
    if k == "callstmt":
        call = first["call"]
        if call.get("k") != "call":
            raise _Unsupported("only calls are allowed as expression statements")
        return (f"(match {_call(call, tir)} with | .ok _ => "
                f"{_stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound)} | e => e)")
    if k == "for":
        if "iter" not in first:
            raise _Unsupported(
                "C-style for loops are not modeled yet",
                hint="they land with the fuel-based evaluator of PLAN.md")
        target = _name(first["target"])
        items = _unroll(first["iter"])
        if items is not None:
            result = _stmts(rest, tir, cont, owner=owner, loops=loops, bound=bound)
            for item in reversed(items):
                result = (f"(let {target} := {_expr(item, tir)}; "
                          f"{_stmts(first['body'], tir, result, owner=owner, loops=loops, bound=bound)})")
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
        helper = f"«{owner}:loop{index}»"
        rest_name = f"«{owner}:loop{index}:rest»"
        xs_name = f"«{owner}:loop{index}:xs»"
        params = "".join(f" ({name} : Value)" for name in state)
        threaded = " ".join(state)
        packed = ", ".join(state)
        pattern = f"[{packed}]"
        body_expr = _stmts(first["body"], tir, f"({helper} (.list {rest_name}) {threaded})",
                           owner=owner, loops=loops, bound=set(bound))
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
        helper = f"«{owner}:loop{index}»"
        fuel_name = f"«{owner}:loop{index}:fuel»"
        pred_name = f"«{owner}:loop{index}:pred»"
        params = "".join(f" ({name} : Value)" for name in state)
        threaded = " ".join(state)
        packed = ", ".join(state)
        pattern = f"[{packed}]"
        body_expr = _stmts(first["body"], tir, f"({helper} {pred_name} {threaded})",
                           owner=owner, loops=loops, bound=set(bound))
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


def _loop_writes(body: list, writes: set[str]) -> None:
    for statement in body:
        k = statement["k"]
        if k in ("let", "augassign"):
            writes.add(statement["name"])
        elif k == "if":
            _loop_writes(statement["body"], writes)
            _loop_writes(statement["orelse"], writes)
        elif k in ("for", "while"):
            raise _Unsupported("nested loops are not modeled yet",
                               hint="they land with the fuel-based evaluator of PLAN.md")
        elif k == "return":
            raise _Unsupported("return inside a loop body is not modeled yet",
                               hint="bind the result and return after the loop")
        elif k not in ("assert", "callstmt"):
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
    body = _stmts(fn["body"], tir, owner=fn["name"], bound=set(fn["params"]))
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
    defined = frozenset(fn["name"] for fn in context.get("functions", []))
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
    parts = [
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


def emit_module(tir: dict[str, Any]) -> EmitResult:
    if not tir or tir.get("schema") != "testme.tir/v1":
        return EmitResult(False, None, (Diagnostic("TM1003", "not a testme.tir/v1 module"),))
    functions = tir.get("functions", [])
    if not functions:
        return EmitResult(False, None, (Diagnostic("TM1003", "the module defines no function"),))
    parts: list[str] = []
    diagnostics: list[Diagnostic] = []
    for fn in functions:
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
