from testme import api
from testme import determinism as det


def test_translate_pure_function():
    result = api.translate("def double(x):\n    return x * 2\n")
    assert result.ok
    assert result.functions == ("double",)
    assert result.tir is not None
    assert result.tir["schema"] == "testme.tir/v1"
    assert result.tir["functions"][0]["body"][0]["k"] == "return"


def test_translate_from_path(tmp_path):
    path = tmp_path / "m.py"
    path.write_text("def identity(x):\n    return x\n", encoding="utf-8")
    result = api.translate(path)
    assert result.ok
    assert result.module == "m"


def test_reject_impure_builtin():
    result = api.translate("def f(x):\n    print(x)\n")
    assert not result.ok
    assert any(d.code == "TM1002" for d in result.diagnostics)
    assert result.tir is None


def test_reject_foreign_import():
    result = api.translate("import os\ndef f():\n    return 1\n")
    assert not result.ok
    assert any(d.code == "TM1006" for d in result.diagnostics)


def test_reject_mutation():
    result = api.translate("def f(xs):\n    xs[0] = 1\n    return xs\n")
    assert not result.ok
    assert any(d.code == "TM1002" for d in result.diagnostics)


def test_reject_class():
    result = api.translate("class C:\n    pass\n")
    assert not result.ok


def test_reject_syntax_error():
    result = api.translate("def f(:\n")
    assert not result.ok
    assert result.diagnostics[0].code == "TM1000"


def test_reject_unknown_callable():
    result = api.translate("def f(x):\n    return mystery(x)\n")
    assert not result.ok
    assert any(d.code == "TM1005" for d in result.diagnostics)


def test_verify_accepts_source_text():
    law = api.Law(name="sum_empty", requires="True", ensures="suma([]) == 0", proof="rfl")
    result = api.verify(law, source="def suma(xs):\n    return sum(xs)\n")
    assert result.status in {"verified", "toolchain_missing"}
    assert not any(d.code == "TM2003" for d in result.diagnostics)


def test_verify_is_structured_and_deterministic():
    law = api.Law(name="id", requires="True", ensures="True", proof="exact requires")
    first = api.verify(law)
    second = api.verify(law)
    assert first.status in {"toolchain_missing", "verified"}
    assert first.receipt["schema"] == det.RECEIPT_SCHEMA
    assert first.receipt["status"] == first.status
    assert first.receipt["result_sha256"]
    assert det.canonical_json(first.receipt) == det.canonical_json(second.receipt)


def test_receipt_shape_matches_schema_contract():
    receipt = api.verify(api.Law(name="id", requires="True", ensures="True", proof="exact requires")).receipt
    required = {
        "schema",
        "status",
        "law",
        "sources",
        "cache_key",
        "toolchain",
        "axioms",
        "diagnostics",
        "result_sha256",
    }
    assert required <= set(receipt)


def test_verify_reports_missing_proof():
    result = api.verify(api.Law(name="id", requires="True", ensures="x == x"))
    assert any(d.code == "TM3002" for d in result.diagnostics)


def test_check_axioms():
    assert api.check_axioms("theorem t : True := by trivial").ok
    assert not api.check_axioms("theorem t : True := by sorry").ok


def test_cache_stats(tmp_path, monkeypatch):
    monkeypatch.setenv("TESTME_CACHE_DIR", str(tmp_path / "cache"))
    assert api.cache.stats() == {"entries": 0, "bytes": 0}
    (tmp_path / "cache").mkdir()
    (tmp_path / "cache" / "x").write_text("y", encoding="utf-8")
    assert api.cache.stats()["entries"] == 1
    assert api.cache.invalidate()["removed"]["entries"] == 1


def test_help_topics():
    assert "translate" in api.help()["sdk"]
    assert api.help("translate")["signature"].startswith("tm.translate")
    assert api.help("nope")["error"]["code"] == "TM0001"


def test_verify_rejects_vacuous_requires():
    result = api.verify(api.Law(name="id", requires="False", ensures="True", proof="exact requires"))
    assert any(d.code == "TM5011" for d in result.diagnostics)
