from testme import audit


def test_allowed_axioms():
    report = audit.audit_axioms(["propext", "Classical.choice", "Quot.sound"])
    assert report.ok
    assert report.forbidden == ()


def test_forbidden_axiom():
    report = audit.audit_axioms(["propext", "myAxiom"])
    assert not report.ok
    assert report.forbidden == ("myAxiom",)
    assert report.findings[0].code == "TM5100"


def test_lean_source_patterns():
    report = audit.audit_lean_source("theorem t : True := by\n  sorry\n", filename="t.lean")
    assert not report.ok
    assert report.findings[0].code == "TM5001"
    assert report.findings[0].location.file == "t.lean"
    assert report.findings[0].location.line == 2


def test_lean_source_clean():
    assert audit.audit_lean_source("theorem t : True := by trivial\n").ok
