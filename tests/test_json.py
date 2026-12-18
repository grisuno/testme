"""json.dumps over modeled values and print discarding, kernel checked."""

from __future__ import annotations

from pathlib import Path

import pytest

from testme import api
from testme.emit import emit_module
from testme.kernel import find_lake, lean_project_dir

ROOT = Path(__file__).resolve().parents[1]
needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir(ROOT) is None,
    reason="Lean toolchain not installed",
)

JSON_SIMP = (
    "Value.jsonDumps, Value.toJsonString?, Value.arrayItems, Value.objectItems, "
    "Value.jsonJoin, Value.jsonKey, Value.quote, Value.escapeChar, Value.hex4, "
    "Value.beq, beqList_refl"
)

LOADS_SIMP = (
    "Value.jsonLoads, Value.jsonValue, Value.jsonArray, Value.jsonObject, "
    "Value.jsonNumber, Value.jsonNumberTail, Value.jsonExponent, Value.jsonDecimal, "
    "Value.jsonSkipWs, Value.jsonLiteral, Value.jsonStringBody, Value.jsonHex4, "
    "Value.jsonHexVal, Value.jsonDigitList, Value.jsonDigitVal, Value.dictOfPairs, "
    "Value.dictSet, Value.roundToFloat, Value.mkFloat, Value.normFuel, Value.ratioExp, "
    "Value.smallExp, Value.raiseRatioExp, Value.lowerRatioExp, Value.roundHalfEven, "
    "Value.floatRepr, Value.beq, beqList_refl"
)


def test_print_is_discarded():
    result = api.translate("def f(x):\n    print('seen', x)\n    return x\n")
    assert result.ok, result.diagnostics
    assert result.tir["functions"][0]["body"][0] == {
        "k": "print",
        "args": [
            {"k": "const", "pytype": "str", "value": "seen"},
            {"k": "var", "name": "x"},
        ],
    }


def test_reject_print_keywords():
    result = api.translate("def f(x):\n    print(x, file=None)\n    return x\n")
    assert not result.ok
    assert any(d.code == "TM1004" for d in result.diagnostics)


@needs_lean
def test_json_list_verifies():
    source = "def encode(items):\n    return json.dumps(items)\n"
    proof = f"simp [\u00abtest_encode:ensures/0\u00bb, encode, {JSON_SIMP}] <;> rfl"
    law = api.Law(name="test_encode", requires="True", ensures="encode([1, 2]) == '[1, 2]'", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_json_dict_verifies():
    source = "def label(name):\n    return json.dumps({\"name\": name})\n"
    proof = f"simp [\u00abtest_label:ensures/0\u00bb, label, {JSON_SIMP}]"
    law = api.Law(
        name="test_label",
        requires="True",
        ensures="label('a') == '{\"name\": \"a\"}'",
        proof=proof,
    )
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_print_verifies():
    source = "def noisy(x):\n    print('seen', x)\n    return x + 1\n"
    proof = "simp [\u00abtest_noisy:ensures/0\u00bb, noisy, Value.add, Value.beq]"
    law = api.Law(name="test_noisy", requires="True", ensures="noisy(1) == 2", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


def test_json_loads_translates():
    result = api.translate("def f(s):\n    return json.loads(s)\n")
    assert result.ok, result.diagnostics
    ret = result.tir["functions"][0]["body"][0]
    assert ret["value"]["fn"] == {"k": "var", "name": "json.loads"}


def test_json_loads_emits():
    result = api.translate("def f(s):\n    return json.loads(s)\n")
    assert result.ok, result.diagnostics
    emitted = emit_module(result.tir)
    assert emitted.ok, emitted.diagnostics
    assert "Value.jsonLoads" in emitted.lean


def test_reject_loads_kwargs():
    result = api.translate("def f(s):\n    return json.loads(s, parse_float=int)\n")
    assert result.ok, result.diagnostics
    emitted = emit_module(result.tir)
    assert not emitted.ok


@needs_lean
def test_json_loads_list_verifies():
    source = "def decode(text):\n    return json.loads(text)\n"
    proof = "rfl"
    law = api.Law(name="test_decode", requires="True", ensures="decode('[1, 2]') == [1, 2]", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_json_loads_dict_duplicate_keys_verifies():
    source = "def decode(text):\n    return json.loads(text)\n"
    proof = "rfl"
    law = api.Law(
        name="test_decode_dup",
        requires="True",
        ensures='decode(\'{"a": 1, "a": 2}\') == {"a": 2}',
        proof=proof,
    )
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_json_dumps_float_verifies():
    source = "def encode(x):\n    return json.dumps(x)\n"
    proof = f"simp [\u00abtest_encode_float:ensures/0\u00bb, encode, Value.mkFloat, Value.normFuel, {JSON_SIMP}, Value.floatRepr] <;> rfl"
    law = api.Law(name="test_encode_float", requires="True", ensures="encode(1.5) == '1.5'", proof=proof)
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_json_loads_float_roundtrip_verifies():
    source = "def decode(text):\n    return json.loads(text)\n"
    proof = "rfl"
    law = api.Law(
        name="test_decode_float",
        requires="True",
        ensures="decode('0.1000000000000000055511151231257827021181583404541015625') == 0.1",
        proof=proof,
    )
    result = api.verify(law, proof=proof, source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_json_roundtrip_list_verifies():
    source = "import json\n\ndef rt(v):\n    return json.loads(json.dumps(v))\n"
    law = api.Law(
        name="test_roundtrip_list",
        requires="True",
        ensures="rt([1, 2]) == [1, 2]",
        proof="rfl",
        max_heartbeats=4000000,
    )
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_json_roundtrip_str_verifies():
    source = "import json\n\ndef rt(v):\n    return json.loads(json.dumps(v))\n"
    law = api.Law(
        name="test_roundtrip_str",
        requires="True",
        ensures="rt('hi') == 'hi'",
        proof="rfl",
        max_heartbeats=4000000,
    )
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()
