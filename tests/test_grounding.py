import pytest

from testme.grounding import LEAN_EVALUATORS, differential, ground_builtin
from testme.kernel import find_lake, lean_project_dir

pytestmark = pytest.mark.lean

needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir() is None,
    reason="Lean toolchain not installed",
)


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


def test_at_least_ten_lean_evaluators_are_registered():
    assert len(LEAN_EVALUATORS) >= 10


@needs_lean
def test_ground_len_against_the_lean_model():
    report = ground_builtin("len", n=25, seed=1, lean_evaluator=LEAN_EVALUATORS["len"])
    assert report.ok, report.to_json()
    assert report.checked == 25


@needs_lean
def test_ground_sum_against_the_lean_model():
    report = ground_builtin("sum", n=25, seed=1, lean_evaluator=LEAN_EVALUATORS["sum"])
    assert report.ok, report.to_json()


@needs_lean
def test_ground_reversed_against_the_lean_model():
    report = ground_builtin("reversed", n=25, seed=1, lean_evaluator=LEAN_EVALUATORS["reversed"])
    assert report.ok, report.to_json()


@needs_lean
def test_a_wrong_model_diverges():
    report = ground_builtin("sum", n=10, seed=1, lean_evaluator=LEAN_EVALUATORS["len"])
    assert report.status == "diverged"
    assert report.divergences


@needs_lean
def test_grounding_scale_acceptance():
    report = ground_builtin("len", n=1000, seed=0, lean_evaluator=LEAN_EVALUATORS["len"])
    assert report.ok, report.to_json()["divergences"][:1]
    assert report.checked == 1000
