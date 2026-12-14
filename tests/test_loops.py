"""A2.4 first slice: loops with a literal bound unroll; the rest is rejected."""

from testme.emit import MAX_UNROLL, emit_module
from testme.tir import translate_source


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


def test_break_is_rejected():
    translated = translate_source("def f(n):\n    while n > 0:\n        break\n    return n\n")
    assert not translated.ok
