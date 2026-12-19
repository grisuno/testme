"""Comprehension expressions over the modeled values, checked by the kernel."""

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


@needs_lean
def test_multi_generator_list_comp_verifies():
    source = "def pairs(xs, ys):\n    return [(x, y) for x in xs for y in ys]\n"
    law = api.Law(name="test_pairs", requires="True", ensures="pairs([1], [2, 3]) == [(1, 2), (1, 3)]", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_dict_comp_verifies():
    source = "def index(names):\n    return {n: len(n) for n in names}\n"
    law = api.Law(name="test_index", requires="True", ensures="index(['ab', 'c']) == {'ab': 2, 'c': 1}", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_set_comp_verifies():
    source = "def uniq(xs):\n    return {x for x in xs}\n"
    law = api.Law(name="test_uniq", requires="True", ensures="uniq([1, 2]) == {1, 2}", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()
