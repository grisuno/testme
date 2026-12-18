"""Nested functions (hoisted, no capture), checked by the kernel."""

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

SOURCE = (
    "def outer(a, b):\n"
    "    def biggest(x, y):\n"
    "        if x > y:\n"
    "            return x\n"
    "        return y\n"
    "    return biggest(a, b)\n"
)

PROOF = "simp [\u00abtest_outer:ensures/0\u00bb, outer, outer__biggest, Value.gt, Value.lt, Value.truthy, Value.beq]"


@needs_lean
def test_nested_function_verifies():
    law = api.Law(name="test_outer", requires="True", ensures="outer(1, 2) == 2", proof=PROOF)
    result = api.verify(law, proof=PROOF, source=SOURCE)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_forward_call_orders_definitions():
    source = "def first(x):\n    return second(x)\n\ndef second(x):\n    return x + 1\n"
    proof = "simp [\u00abtest_first:ensures/0\u00bb, first, second, Value.add, Value.beq]"
    law = api.Law(name="test_first", requires="True", ensures="first(1) == 2", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()
