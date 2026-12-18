"""A2.4 first slice: loops with a literal bound unroll; the rest is rejected."""

from pathlib import Path

import pytest

from testme import api
from testme.emit import MAX_UNROLL, emit_module
from testme.kernel import find_lake, lean_project_dir
from testme.tir import translate_source

ROOT = Path(__file__).resolve().parents[1]
needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir(ROOT) is None,
    reason="Lean toolchain not installed",
)


def emit(source):
    translated = translate_source(source)
    assert translated.ok, translated.diagnostics
    return emit_module(translated.tir)


def test_for_over_a_list_literal_unrolls():
    result = emit("def f():\n    s = 0\n    for x in [1, 2]:\n        s = s + x\n    return s\n")
    assert result.ok
    assert result.lean.count("let x :=") == 2


def test_for_over_a_tuple_literal_unrolls():
    result = emit("def f():\n    s = 0\n    for x in (1, 2, 3):\n        s = s + x\n    return s\n")
    assert result.ok
    assert result.lean.count("let x :=") == 3


def test_for_over_range_unrolls():
    result = emit("def f():\n    s = 0\n    for i in range(3):\n        s = s + i\n    return s\n")
    assert result.ok
    assert result.lean.count("let i :=") == 3


def test_for_over_a_dynamic_iterable_recurses_structurally():
    result = emit("def f(xs):\n    s = 0\n    for x in xs:\n        s = s + x\n    return s\n")
    assert result.ok
    assert "let rec «f:loop0»" in result.lean
    assert ".list (x :: «f:loop0:rest»)" in result.lean


def test_return_inside_a_loop_body_is_rejected():
    result = emit("def f(xs):\n    for x in xs:\n        return x\n    return 0\n")
    assert not result.ok
    assert result.diagnostics[0].code == "TM1003"


def test_nested_loops_are_rejected():
    result = emit("def f(xs, ys):\n    for x in xs:\n        for y in ys:\n            pass\n    return 0\n")
    assert not result.ok
    assert result.diagnostics[0].code == "TM1003"


def test_range_over_the_unroll_cap_is_rejected():
    result = emit(f"def f():\n    for i in range({MAX_UNROLL + 1}):\n        pass\n    return 0\n")
    assert not result.ok
    assert result.diagnostics[0].code == "TM1003"


def test_for_else_is_rejected():
    translated = translate_source(
        "def f():\n    for x in [1]:\n        pass\n    else:\n        pass\n    return 0\n"
    )
    assert not translated.ok
    assert any(d.code == "TM1001" for d in translated.diagnostics)


def test_while_emits_a_fuel_recursor():
    result = emit("def f(n):\n    while n > 0:\n        n = n - 1\n    return n\n")
    assert result.ok
    assert "let rec «f:loop0»" in result.lean
    assert ".exhausted" in result.lean
    assert "match «f:loop0:fuel» with" in result.lean


def test_while_state_must_be_bound_before_the_loop():
    result = emit("def f():\n    while x > 0:\n        x = x - 1\n    return x\n")
    assert not result.ok
    assert result.diagnostics[0].code == "TM1003"


def test_while_else_is_rejected():
    translated = translate_source(
        "def f(n):\n    while n > 0:\n        n = n - 1\n    else:\n        pass\n    return n\n"
    )
    assert not translated.ok


def test_break_exits_the_while_with_its_state():
    result = emit("def f(n):\n    while n > 0:\n        n = n - 1\n        if n == 0:\n            break\n    return n\n")
    assert result.ok
    assert ".ok (.tuple [n])" in result.lean


def test_continue_reenters_the_while_test():
    result = emit("def f(n):\n    while n > 0:\n        n = n - 1\n        continue\n    return n\n")
    assert result.ok
    assert "(«f:loop0» «f:loop0:pred» n)" in result.lean


def test_break_exits_the_for_with_its_state():
    result = emit("def f(xs):\n    s = 0\n    for x in xs:\n        s = s + 1\n        break\n    return s\n")
    assert result.ok
    assert ".ok (.tuple [s])" in result.lean


def test_break_in_an_unrolled_loop_skips_later_iterations():
    result = emit("def f():\n    s = 0\n    for x in [1, 2]:\n        if x > 1:\n            break\n        s = s + x\n    return s\n")
    assert result.ok


def test_append_is_a_local_rebinding():
    translated = translate_source("def f():\n    xs = []\n    xs.append(1)\n    return xs\n")
    assert translated.ok, translated.diagnostics
    statement = translated.tir["functions"][0]["body"][1]
    assert statement == {
        "k": "augassign",
        "name": "xs",
        "op": "add",
        "value": {"k": "list", "items": [{"k": "const", "pytype": "int", "value": 1}]},
    }


def test_append_on_an_aliased_list_is_rejected():
    translated = translate_source("def f(xs):\n    ys = xs\n    xs.append(1)\n    return ys\n")
    assert not translated.ok
    assert any(d.code == "TM1002" for d in translated.diagnostics)


def test_append_while_iterating_the_same_list_is_rejected():
    translated = translate_source("def f(xs):\n    for x in xs:\n        xs.append(x)\n    return xs\n")
    assert not translated.ok
    assert any(d.code == "TM1002" for d in translated.diagnostics)


def test_append_in_an_expression_is_rejected():
    translated = translate_source("def f(xs):\n    y = xs.append(1)\n    return y\n")
    assert not translated.ok
    assert any(d.code == "TM1002" for d in translated.diagnostics)


@needs_lean
def test_append_break_and_continue_verify_with_the_kernel():
    source = (
        "def evens(xs):\n"
        "    out = []\n"
        "    for x in xs:\n"
        "        if x > 3:\n"
        "            break\n"
        "        if x < 0:\n"
        "            continue\n"
        "        out.append(x)\n"
        "    return out\n"
    )
    proof = (
        "simp [\u00abtest_evens:ensures/0\u00bb, evens, evens.\u00abevens:loop0\u00bb, Value.beq, "
        "Value.gt, Value.lt, Value.truthy, Value.neg, Value.add, beqList_refl]"
    )
    law = api.Law(name="test_evens", requires="True", ensures="evens([1, -1, 2, 5, 3]) == [1, 2]", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_list_comprehension_verifies_with_the_kernel():
    source = "def doubled(xs):\n    return [x * 2 for x in xs]\n"
    proof = (
        "simp [\u00abtest_doubled:ensures/0\u00bb, doubled, doubled.\u00abdoubled:loop0\u00bb, "
        "Value.add, Value.beq, Value.mul, beqList_refl]"
    )
    law = api.Law(name="test_doubled", requires="True", ensures="doubled([1, 2, 3]) == [2, 4, 6]", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()
