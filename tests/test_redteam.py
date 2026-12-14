"""Ten attacks a hostile or mistaken input may attempt; each must be rejected."""

import pytest

from testme import api
from testme.audit import audit_proof
from testme.kernel import find_lake, lean_project_dir

pytestmark = pytest.mark.lean

needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir() is None,
    reason="Lean toolchain not installed",
)


def codes(result):
    return {diagnostic.code for diagnostic in result.diagnostics}


def test_attack_01_command_smuggled_in_proof():
    assert audit_proof("  #eval 1")[0].code == "TM5010"


def test_attack_02_proof_redeclares_the_goal():
    assert audit_proof("  axiom cheat : False")[0].code == "TM5010"


def test_attack_03_identity_comparison():
    result = api.verify(
        api.Law(name="a", requires="True", ensures="x is x", proof="rfl", params=("x",))
    )
    assert "TM1003" in codes(result)


def test_attack_04_unknown_callable():
    result = api.translate("def f(x):\n    return mystery(x)\n")
    assert "TM1005" in {diagnostic.code for diagnostic in result.diagnostics}


def test_attack_05_global_mutation():
    result = api.translate("def f(x):\n    global g\n    g = x\n    return x\n")
    assert "TM1002" in {diagnostic.code for diagnostic in result.diagnostics}


def test_attack_06_vacuous_requires():
    result = api.verify(api.Law(name="a", requires="False", ensures="True", proof="exact requires"))
    assert "TM5011" in codes(result)


def test_attack_07_missing_proof():
    result = api.verify(api.Law(name="a", requires="True", ensures="True"))
    assert "TM3002" in codes(result)


@needs_lean
def test_attack_08_sorry():
    assert not api.check_axioms("theorem t : True := by sorry").ok


@needs_lean
def test_attack_09_new_axiom():
    assert not api.check_axioms("axiom cheat : False\ntheorem t : False := cheat").ok


@needs_lean
def test_attack_10_native_decide():
    assert not api.check_axioms("theorem t : 2 + 2 = 4 := by native_decide").ok


@needs_lean
def test_attack_11_sorry_at_kernel_level():
    from testme.kernel import check_source

    result = check_source("theorem t : True := by sorry", theorem="t")
    assert not result.ok


@needs_lean
def test_attack_12_admit_at_kernel_level():
    from testme.kernel import check_source

    result = check_source("theorem t : True := by admit", theorem="t")
    assert not result.ok


@needs_lean
def test_attack_13_native_decide_at_kernel_level():
    from testme.kernel import check_source

    result = check_source("theorem t : 2 + 2 = 4 := by native_decide", theorem="t")
    assert not result.ok


@needs_lean
def test_attack_14_new_axiom_at_kernel_level():
    from testme.kernel import check_source

    result = check_source("axiom cheat : False\ntheorem t : False := cheat", theorem="t")
    assert not result.ok
