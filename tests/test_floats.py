"""binary64 floats as canonical dyadics with explicit rounding, kernel checked."""

from __future__ import annotations

from pathlib import Path

import pytest

from testme import api
from testme.kernel import find_lake, lean_project_dir

ROOT = Path(__file__).resolve().parents[1]
needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir(ROOT) is None,
    reason="Lean toolchain not installed",
)


def _verify(name: str, ensures: str, proof: str = "rfl") -> None:
    law = api.Law(name=name, requires="True", ensures=ensures, proof=proof)
    result = api.verify(law, proof=proof)
    assert result.status == "verified", result.to_json()


def test_translate_float_constant():
    result = api.translate("def f():\n    return 1.5\n")
    assert result.ok, result.diagnostics
    assert result.tir["functions"][0]["body"][0]["value"] == {
        "k": "const",
        "pytype": "float",
        "value": 1.5,
    }


@needs_lean
def test_exact_sum():
    _verify("test_exact_sum", "1.5 + 2.25 == 3.75")


@needs_lean
def test_classic_rounding():
    """`0.1 + 0.2` is the rounded sum, not the decimal 0.3."""
    _verify("test_classic_rounding", "0.1 + 0.2 == 0.30000000000000004")


@needs_lean
def test_addition_is_not_associative_left():
    """Witness: `(2^53 + 1) - 2^53` rounds to 0."""
    _verify("test_assoc_left", "(9007199254740992.0 + 1.0) - 9007199254740992.0 == 0.0")


@needs_lean
def test_addition_is_not_associative_right():
    """The other grouping of the same witness gives 1."""
    _verify("test_assoc_right", "9007199254740992.0 + (1.0 - 9007199254740992.0) == 1.0")


@needs_lean
def test_ties_to_even():
    """Halfway between 1.0 and the next float rounds to the even significand."""
    _verify("test_ties_to_even", "1.0 + 1.1102230246251565e-16 == 1.0")


@needs_lean
def test_mixed_int_float():
    _verify("test_mixed_int_float", "1 + 0.5 == 1.5")


@needs_lean
def test_overflow_saturates_to_infinity():
    _verify("test_overflow", "1e308 * 10 > 1e308")


@needs_lean
def test_subnormal_product_is_exact():
    _verify("test_subnormal", "3.0 * 5e-324 == 1.5e-323")
