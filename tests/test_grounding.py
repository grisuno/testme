from testme.grounding import differential, ground_builtin


def test_differential_detects_divergence():
    divergences = differential(lambda xs: len(xs), lambda xs: len(set(xs)), [[1, 1], [1, 2]])
    assert len(divergences) == 1
    assert divergences[0]["index"] == 0
    assert divergences[0]["left"]["value"] == "2"


def test_ground_without_lean_is_explicit():
    report = ground_builtin("len", n=10, seed=1, lean_evaluator=None)
    assert not report.ok
    assert report.status == "toolchain_missing"


def test_ground_with_reference_model():
    report = ground_builtin("len", n=25, seed=1, lean_evaluator=len)
    assert report.ok
    assert report.checked == 25


def test_ground_unknown_builtin():
    report = ground_builtin("nosuchbuiltin", n=5)
    assert report.status == "unsupported"
