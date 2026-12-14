"""Mining ReadMenator's graph into canonical law candidates."""

import json
import shutil
from pathlib import Path

import pytest

from testme import determinism as det
from testme.mine import mine, mine_graph

FIXTURE = Path(__file__).parent / "fixtures" / "readmenator" / "suma_graph.json"


def _graph():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def _by_name(report):
    return {candidate.name: candidate for candidate in report.candidates}


def test_suma_is_pure_and_exercised_by_its_test():
    report = mine_graph(_graph())
    assert report.ok
    suma = _by_name(report)["suma"]
    assert suma.pure
    assert suma.tests == ("test_suma_append",)
    assert suma.closure == ("suma",)


def test_tests_are_not_candidates():
    report = mine_graph(_graph())
    assert "test_suma_append" not in _by_name(report)


def test_impure_calls_are_not_candidates():
    graph = {
        "nodes": [
            {
                "id": "m.py",
                "symbols": [
                    {"name": "safe", "kind": "function"},
                    {"name": "reads", "kind": "function"},
                    {"name": "uses_reads", "kind": "function"},
                ],
            }
        ],
        "edges": [
            {"source": "m.py::reads", "target": "m.py::open", "relation": "calls"},
            {"source": "m.py::uses_reads", "target": "m.py::reads", "relation": "calls"},
        ],
    }
    assert {candidate.name for candidate in mine_graph(graph).candidates} == {"safe"}


def test_closure_is_topological_and_includes_the_function():
    graph = {
        "nodes": [
            {
                "id": "m.py",
                "symbols": [
                    {"name": "a", "kind": "function"},
                    {"name": "b", "kind": "function"},
                    {"name": "c", "kind": "function"},
                ],
            }
        ],
        "edges": [
            {"source": "m.py::a", "target": "m.py::b", "relation": "calls"},
            {"source": "m.py::b", "target": "m.py::c", "relation": "calls"},
        ],
    }
    closure = _by_name(mine_graph(graph))["a"].closure
    assert closure == ("c", "b", "a")


def test_c_front_builtins_are_pure():
    graph = {
        "nodes": [
            {
                "id": "m.c",
                "symbols": [{"name": "has_at", "kind": "function"}],
            }
        ],
        "edges": [{"source": "m.c::has_at", "target": "m.c::strchr", "relation": "calls"}],
    }
    assert [candidate.name for candidate in mine_graph(graph).candidates] == ["has_at"]


def test_report_is_canonical_json_stable():
    first = det.canonical_json(mine_graph(_graph()).to_json())
    second = det.canonical_json(mine_graph(_graph()).to_json())
    assert first == second
    assert json.loads(first)["schema"] == "testme.candidates/v1"


def test_non_graph_json_is_rejected():
    report = mine_graph({})
    assert not report.ok
    assert report.diagnostics[0].code == "TM7002"


@pytest.mark.skipif(shutil.which("readmenator") is None, reason="ReadMenator not installed")
def test_mine_runs_readmenator_on_a_directory(tmp_path):
    example = Path(__file__).resolve().parents[1] / "examples" / "suma.py"
    (tmp_path / "suma.py").write_text(example.read_text(encoding="utf-8"), encoding="utf-8")
    report = mine(tmp_path)
    assert report.ok, report.to_json()
    assert not (tmp_path / "graph.json").exists()
    suma = _by_name(report)["suma"]
    assert suma.tests == ("test_sum_empty", "test_suma_append")
    assert suma.closure == ("suma",)
