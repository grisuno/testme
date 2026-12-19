"""Item read/assignment over the modeled values, checked by the kernel."""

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
def test_list_item_update_verifies():
    source = "def bump(scores, index):\n    scores[index] = scores[index] + 1\n    return scores\n"
    law = api.Law(name="test_bump", requires="True", ensures="bump([1, 2], 0) == [2, 2]", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_dict_item_update_verifies():
    source = "def remember(table, key, value):\n    table[key] = value\n    return table\n"
    proof = "simp [\u00abtest_remember:ensures/0\u00bb, remember, Value.setItem, Value.dictSet, Value.beq, beqList_refl]"
    law = api.Law(name="test_remember", requires="True", ensures="remember({}, 'a', 1) == {'a': 1}", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_tuple_membership_verifies():
    source = "def pick(a, b, x):\n    return x in (a, b)\n"
    proof = "simp [\u00abtest_pick:ensures/0\u00bb, pick, Value.contains] <;> rfl"
    law = api.Law(name="test_pick", requires="True", ensures="pick(1, 2, 2) == True", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_dict_membership_verifies():
    source = "def has_key(table, key):\n    return key in table\n"
    proof = "simp [\u00abtest_has_key:ensures/0\u00bb, has_key, Value.contains, Value.eq] <;> rfl"
    law = api.Law(name="test_has_key", requires="True", ensures="has_key({'a': 1}, 'a') == True", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_module_constant_verifies():
    source = "LIMIT = 3\n\n\ndef within(n):\n    return n < LIMIT\n"
    law = api.Law(name="test_within", requires="True", ensures="within(2) == True", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_dict_get_with_default_verifies():
    source = "def f(d):\n    return d.get('a', 0)\n"
    for ensures in ("f({'a': 5}) == 5", "f({}) == 0"):
        law = api.Law(name="test_dict_get", requires="True", ensures=ensures, proof="rfl")
        result = api.verify(law, proof="rfl", source=source)
        assert result.status == "verified", result.to_json()


@needs_lean
def test_dict_get_without_default_verifies():
    source = "def f(d):\n    return d.get('a')\n"
    law = api.Law(name="test_dict_get_one", requires="True", ensures="f({'a': 5}) == 5", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_tuple_unpacking_from_call_verifies():
    source = "def pair():\n    return 1, 2\n\n\ndef use():\n    a, b = pair()\n    return a + b\n"
    law = api.Law(name="test_unpack_call", requires="True", ensures="use() == 3", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_tuple_unpacking_from_list_verifies():
    source = "def use(xs):\n    a, b = xs\n    return a\n"
    law = api.Law(name="test_unpack_list", requires="True", ensures="use([5, 6]) == 5", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_tuple_swap_verifies():
    source = "def swap(a, b):\n    a, b = b, a\n    return a\n"
    law = api.Law(name="test_swap", requires="True", ensures="swap(1, 2) == 2", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()
