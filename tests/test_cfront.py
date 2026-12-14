"""Tests for the C front end and the Lean emitter."""

import pytest

import testme.api as tm
from testme.emit import emit_module

CLAMP_C = """
long long clamp(long long value, long long low, long long high) {
    if (value < low) return low;
    if (value > high) return high;
    return value;
}
"""

CLAMP_PY = """
def clamp(value: int, low: int, high: int) -> int:
    if value < low:
        return low
    if value > high:
        return high
    return value
"""

HAS_AT_C = """
int has_at(const char *text) {
    return strchr(text, '@') != NULL;
}
"""

HAS_AT_PY = """
def has_at(text: str) -> bool:
    return "@" in text
"""


def test_c_translation_accepts_the_subset():
    result = tm.translate_c(CLAMP_C)
    assert result.ok, result.diagnostics
    assert result.functions == ("clamp",)
    assert result.tir["lang"] == "c"


def test_c_translation_rejects_pointers_arithmetic():
    result = tm.translate_c("int f(char *p) { return *(p + 1); }\n")
    assert not result.ok
    assert any("indexing" in d.message or "unexpected" in d.message
               for d in result.diagnostics) or result.diagnostics


def test_c_translation_rejects_structs():
    result = tm.translate_c("struct point { int x; };\nint f(struct point p) { return 0; }\n")
    assert not result.ok


def test_c_divisions_are_truncating():
    result = tm.translate_c("long long f(long long a, long long b) { return a / b; }\n")
    assert result.ok
    body = result.tir["functions"][0]["body"][0]
    assert body["value"]["op"] == "cdiv"


def test_python_division_is_floor():
    result = tm.translate("def f(a: int, b: int) -> int:\n    return a // b\n")
    assert result.ok
    body = result.tir["functions"][0]["body"][0]
    assert body["value"]["op"] == "floordiv"


def test_clamp_lowers_identically():
    c = emit_module(tm.translate_c(CLAMP_C).tir)
    py = emit_module(tm.translate(CLAMP_PY).tir)
    assert c.ok and py.ok
    assert c.lean == py.lean


def test_has_at_lowers_identically():
    c = emit_module(tm.translate_c(HAS_AT_C).tir)
    py = emit_module(tm.translate(HAS_AT_PY).tir)
    assert c.ok and py.ok
    assert c.lean == py.lean


def test_wide_unsigned_is_typed_and_wrapped():
    result = tm.translate_c("unsigned int f(unsigned int x) { return x + 1; }")
    assert result.ok, result.diagnostics
    body = result.tir["functions"][0]["body"]
    assert body[0]["value"]["k"] == "cast"
    assert body[1]["value"]["k"] == "cast"


def test_emit_rejects_floats():
    result = tm.translate("def f(x: float) -> float:\n    return x + 1.5\n")
    assert result.ok
    emitted = emit_module(result.tir)
    assert not emitted.ok
    assert any("float" in d.message for d in emitted.diagnostics)


def test_emit_rejects_loops_for_now():
    result = tm.translate("def f(xs: list[int]) -> int:\n    for x in xs:\n        return x\n    return 0\n")
    assert result.ok
    emitted = emit_module(result.tir)
    assert not emitted.ok
    assert emitted.diagnostics[0].code == "TM1003"


def test_prefix_separates_the_two_sides():
    tir = dict(tm.translate_c(CLAMP_C).tir, prefix="c_")
    emitted = emit_module(tir)
    assert emitted.ok
    assert "def c_clamp" in emitted.lean
