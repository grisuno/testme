"""The MVP of PLAN.md M3: the example laws really verify."""

from pathlib import Path

import pytest

from testme import api
from testme.kernel import find_lake, lean_project_dir

pytestmark = pytest.mark.lean

ROOT = Path(__file__).resolve().parents[1]
needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir(ROOT) is None,
    reason="Lean toolchain not installed",
)

APPEND_PROOF = """simp only [«test_suma_append:requires/2», Outcome.ok.injEq] at requires
obtain ⟨hl, hr⟩ := Value.and_true requires
have hl := Value.isIntList_eq_true_of_truthy hl
obtain ⟨xs, rfl⟩ := Value.isIntList_list hl
obtain ⟨ys, rfl⟩ := Value.isIntList_list hr
simp [«test_suma_append:ensures/2», suma, Value.sum, Value.sumList_append,
  Value.add, Value.beq_refl]"""

APPEND = api.Law(
    name="test_suma_append",
    requires="is_int_list(l) and is_int_list(r)",
    ensures="suma(l) + suma(r) == suma(l + r)",
    params=("l", "r"),
)

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


@needs_lean
def test_suma_append_verifies():
    result = api.verify(APPEND, proof=APPEND_PROOF, source=ROOT / "examples" / "suma.py")
    assert result.status == "verified", result.to_json()
    assert set(result.receipt["axioms"]) <= ALLOWED


@needs_lean
def test_sum_empty_verifies():
    law = api.Law(name="test_sum_empty", requires="True", ensures="suma([]) == 0")
    result = api.verify(law, proof="rfl", source=ROOT / "examples" / "suma.py")
    assert result.status == "verified", result.to_json()


@needs_lean
def test_buggy_suma_fails_the_law_without_weakening_it(tmp_path):
    buggy = tmp_path / "buggy.py"
    buggy.write_text("def suma(xs):\n    return sum(xs) + 1\n", encoding="utf-8")
    result = api.verify(APPEND, proof=APPEND_PROOF, source=buggy)
    assert result.status == "failed"


@needs_lean
def test_total_loop_verifies():
    law = api.Law(name="test_total", requires="True", ensures="total() == 6")
    result = api.verify(
        law,
        proof="simp [«test_total:ensures/0», total, Value.add, Value.beq]",
        source=ROOT / "examples" / "total.py",
    )
    assert result.status == "verified", result.to_json()


@needs_lean
def test_sum_all_dynamic_loop_verifies():
    law = api.Law(name="test_sum_all", requires="True", ensures="sum_all([1, 2, 3]) == 6")
    result = api.verify(
        law,
        proof="simp [«test_sum_all:ensures/0», sum_all, sum_all.«sum_all:loop0», Value.add, Value.beq]",
        source=ROOT / "examples" / "total.py",
    )
    assert result.status == "verified", result.to_json()


@needs_lean
def test_countdown_while_loop_verifies():
    law = api.Law(name="test_countdown", requires="True", ensures="countdown(3) == 0")
    result = api.verify(
        law,
        proof="simp [«test_countdown:ensures/0», countdown, countdown.«countdown:loop0», "
        "Value.gt, Value.sub, Value.truthy, Value.beq]",
        source=ROOT / "examples" / "total.py",
    )
    assert result.status == "verified", result.to_json()
