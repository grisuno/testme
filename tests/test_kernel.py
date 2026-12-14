"""Kernel orchestration: elaboration, axiom audit, statuses and exit codes."""

import pytest

from testme import api
from testme.kernel import (
    audit_declarations,
    check_source,
    declared_theorems,
    exit_code,
    find_lake,
    lean_project_dir,
    parse_axiom_reports,
    parse_axioms,
)

pytestmark = pytest.mark.lean

LEAN_AVAILABLE = find_lake() is not None and lean_project_dir() is not None
needs_lean = pytest.mark.skipif(not LEAN_AVAILABLE, reason="Lean toolchain not installed")


def test_parse_axioms_from_depends_on():
    output = "'t' depends on axioms: [propext, Classical.choice, Quot.sound]"
    assert parse_axioms(output) == ("Classical.choice", "Quot.sound", "propext")


def test_parse_axioms_from_no_axioms():
    assert parse_axioms("'t' does not depend on any axioms") == ()


def test_parse_axioms_absent():
    assert parse_axioms("some unrelated output") is None


def test_exit_codes_are_stable():
    assert exit_code("verified") == 0
    assert exit_code("failed") == 1
    assert exit_code("unsupported") == 2
    assert exit_code("toolchain_missing") == 3
    assert exit_code("exhausted") == 4


def test_preflight_rejects_sorry_before_the_kernel():
    result = check_source("theorem t : True := by sorry\n")
    assert result.status == "failed"
    assert result.diagnostics[0].code == "TM5001"


@needs_lean
def test_kernel_verifies_a_trivial_theorem():
    result = check_source("theorem t : True := by trivial\n", theorem="t")
    assert result.status == "verified", result.output
    assert result.axioms == ()


@needs_lean
def test_verify_end_to_end():
    result = api.verify(api.Law(name="refl", requires="True", ensures="True"), proof="exact requires")
    assert result.status == "verified", result.to_json()
    assert result.receipt["axioms"] == []


@needs_lean
def test_verify_reports_a_failed_law():
    result = api.verify(api.Law(name="nope", requires="True", ensures="False"), proof="exact requires")
    assert result.status == "failed"
    assert any(d.code == "TM3100" for d in result.diagnostics)


@needs_lean
def test_generated_module_elaborates(tmp_path):
    source = tmp_path / "m.py"
    source.write_text("def f(xs):\n    return len(xs)\n", encoding="utf-8")
    result = api.verify(
        api.Law(name="m", requires="True", ensures="True"),
        proof="exact requires",
        source=source,
    )
    assert result.status == "verified", result.to_json()


def test_verify_rejects_unknown_predicate_without_guessing():
    result = api.verify(
        api.Law(name="p", requires="is_str_list(l)", ensures="True", params=("l",)),
        proof="exact requires",
    )
    if result.status == "toolchain_missing":
        pytest.skip("Lean toolchain not installed")
    assert result.status == "unsupported"
    assert any(d.code == "TM1005" for d in result.diagnostics)


def test_parse_axiom_reports_per_declaration():
    output = (
        "'a' does not depend on any axioms\n"
        "'b' depends on axioms: [propext, sorryAx]\n"
    )
    reports = parse_axiom_reports(output)
    assert reports["a"] == ()
    assert reports["b"] == ("propext", "sorryAx")


def test_declared_theorems_tracks_namespaces_and_scopes():
    source = """
namespace A
theorem t1 : True := by trivial
namespace B
lemma «t 2» : True := by trivial
end B
mutual
theorem m1 : True := by trivial
end
section
private theorem s1 : True := by trivial
end
end A
theorem root : True := by trivial
"""
    assert declared_theorems(source) == ("A.t1", "A.B.«t 2»", "A.m1", "A.s1", "root")


def test_audit_declarations_preflight_rejects_sorry():
    report = audit_declarations("theorem t : True := by sorry\n")
    assert not report.ok
    assert report.findings[0].code == "TM5001"


@needs_lean
def test_audit_declarations_allows_permitted_axioms():
    report = audit_declarations("theorem t : True := by trivial\n")
    assert report.ok, report.to_json()
    assert report.declarations == (("t", ()),)


@needs_lean
def test_kernel_audit_rejects_admit_that_evades_the_regex():
    source = "theorem «sneaky» : True := by admit\n"
    assert "sorry" not in source
    report = audit_declarations(source)
    assert not report.ok
    assert any(f.code == "TM5100" and "sorryAx" in f.message for f in report.findings)


@needs_lean
def test_concrete_equality_closes_by_rfl():
    result = api.verify(api.Law(name="one", requires="True", ensures="1 == 1"), proof="rfl")
    assert result.status == "verified", result.to_json()


@needs_lean
def test_concrete_string_equality_closes_by_rfl():
    result = api.verify(
        api.Law(name="s", requires="True", ensures="'ab' == 'ab'"),
        proof="rfl",
    )
    assert result.status == "verified", result.to_json()


@needs_lean
def test_strict_recheck_rejects_implicit_binders():
    result = check_source("theorem t : x = x := rfl", theorem="t")
    assert not result.ok
    assert "autoImplicit" in result.output
