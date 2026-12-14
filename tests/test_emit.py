"""The Lean emitter routes modeled builtins through the `Value` runtime."""

import testme.api as tm
from testme.emit import emit_module


def _lean(source):
    result = tm.translate(source)
    assert result.ok, result.diagnostics
    emitted = emit_module(result.tir)
    return emitted


def test_builtin_in_return_position():
    emitted = _lean("def f(xs):\n    return len(xs)\n")
    assert emitted.ok, emitted.diagnostics
    assert "(Value.len (xs))" in emitted.lean
    assert "(len (xs))" not in emitted.lean


def test_builtin_in_expression_position():
    emitted = _lean("def f(xs):\n    return len(xs) + 1\n")
    assert emitted.ok, emitted.diagnostics
    assert "(Value.len (xs))" in emitted.lean
    assert "(len (xs))" not in emitted.lean


def test_builtin_in_let_position():
    emitted = _lean("def f(xs):\n    n = len(xs)\n    return n\n")
    assert emitted.ok, emitted.diagnostics
    assert "(Value.len (xs))" in emitted.lean
    assert "(len (xs))" not in emitted.lean


def test_unmodeled_builtin_is_rejected_not_emitted():
    emitted = _lean("def f(xs):\n    return min(xs)\n")
    assert not emitted.ok
    assert emitted.lean is None
    assert any(d.code == "TM1003" and "min" in d.message for d in emitted.diagnostics)


def test_builtin_keyword_arguments_are_rejected():
    emitted = _lean("def f(xs):\n    return len(xs, foo=1)\n")
    assert not emitted.ok
    assert any(d.code == "TM1003" and "keyword" in d.message for d in emitted.diagnostics)


def test_identity_comparison_is_rejected():
    emitted = _lean("def f(a, b):\n    return a is b\n")
    assert not emitted.ok
    assert any(d.code == "TM1003" and "identity" in d.message for d in emitted.diagnostics)
