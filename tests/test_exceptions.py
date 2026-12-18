"""try/except/raise lowering and its kernel semantics."""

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

CLASSIFY = (
    "def classify(n):\n"
    "    label = 'many'\n"
    "    try:\n"
    "        if n > 10:\n"
    "            raise ValueError('big')\n"
    "        label = 'few'\n"
    "    except ValueError:\n"
    "        label = 'many'\n"
    "    return label\n"
)


def test_translate_try_except_records_handlers():
    result = api.translate(
        "def f(x):\n    try:\n        raise ValueError(x)\n    except ValueError:\n        return 0\n    return 1\n"
    )
    assert result.ok, result.diagnostics
    body = result.tir["functions"][0]["body"]
    assert body[0]["k"] == "try"
    assert body[0]["handlers"][0]["types"] == ["valueError"]


def test_translate_bare_except_is_a_catch_all():
    result = api.translate(
        "def f():\n    try:\n        raise KeyError('x')\n    except Exception:\n        return 0\n    return 1\n"
    )
    assert result.ok, result.diagnostics
    assert result.tir["functions"][0]["body"][0]["handlers"][0]["types"] == [None]


def test_translate_except_tuple_and_binding():
    result = api.translate(
        "def f():\n    try:\n        raise KeyError('x')\n    except (ValueError, KeyError) as error:\n        return str(error)\n    return 1\n"
    )
    assert result.ok, result.diagnostics
    handler = result.tir["functions"][0]["body"][0]["handlers"][0]
    assert handler["types"] == ["valueError", "keyError"]
    assert handler["name"] == "error"


def test_reject_try_finally():
    result = api.translate("def f():\n    try:\n        x = 0\n    finally:\n        x = 1\n    return x\n")
    assert not result.ok
    assert any(d.code == "TM1004" for d in result.diagnostics)


def test_reject_unmodeled_exception_type():
    result = api.translate(
        "def f():\n    try:\n        raise OSError('x')\n    except OSError:\n        return 0\n    return 1\n"
    )
    assert not result.ok


@needs_lean
def test_raised_exception_is_caught_with_state():
    law = api.Law(
        name="test_classify_big",
        requires="True",
        ensures="classify(20) == 'many'",
        proof="simp [\u00abtest_classify_big:ensures/0\u00bb, classify, Value.gt, Value.truthy, Value.beq_refl]",
    )
    result = api.verify(law, proof=law.proof, source=CLASSIFY)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_normal_path_keeps_body_rebindings():
    law = api.Law(
        name="test_classify_small",
        requires="True",
        ensures="classify(1) == 'few'",
        proof="simp [\u00abtest_classify_small:ensures/0\u00bb, classify, Value.gt, Value.truthy, Value.beq_refl]",
    )
    result = api.verify(law, proof=law.proof, source=CLASSIFY)
    assert result.status == "verified", result.to_json()
