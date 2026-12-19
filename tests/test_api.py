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
    result = api.translate("def f(x):\n    return open(x)\n")
    assert not result.ok
    assert any(d.code == "TM1002" for d in result.diagnostics)
    assert result.tir is None


def test_reject_foreign_import():
    result = api.translate("import os\ndef f():\n    return 1\n")
    assert not result.ok
    assert any(d.code == "TM1006" for d in result.diagnostics)


def test_reject_nested_item_mutation():
    result = api.translate("def f(xs):\n    xs[0][1] = 1\n    return xs\n")
    assert not result.ok
    assert any(d.code == "TM1002" for d in result.diagnostics)


def test_class_with_only_pass_translates():
    result = api.translate("class C:\n    pass\n")
    assert result.ok, result.diagnostics
    assert result.tir["classes"] == [{"name": "C", "methods": [], "attributes": []}]


def test_class_level_names_translate():
    result = api.translate("class C:\n    x = 1\n")
    assert result.ok, result.diagnostics
    attribute = result.tir["classes"][0]["attributes"][0]
    assert attribute["name"] == "x"
    assert attribute["value"]["value"] == 1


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


def test_translate_list_comprehension_hoists_to_a_loop():
    result = api.translate("def f(xs):\n    return [x * 2 for x in xs]\n")
    assert result.ok, result.diagnostics
    body = result.tir["functions"][0]["body"]
    assert [statement["k"] for statement in body] == ["let", "for", "return"]
    assert body[1]["body"][0]["k"] == "augassign"


def test_translate_list_comprehension_with_a_filter():
    result = api.translate("def f(xs):\n    return [x for x in xs if x > 0]\n")
    assert result.ok, result.diagnostics


def test_comprehension_target_does_not_leak():
    result = api.translate("def f(xs):\n    x = 1\n    ys = [x for x in xs]\n    return x\n")
    assert result.ok, result.diagnostics
    loop = result.tir["functions"][0]["body"][2]
    assert loop["target"] == "_comp0_x"


def test_multi_generator_comprehension_translates():
    result = api.translate("def f(xs, ys):\n    return [(x, y) for x in xs for y in ys]\n")
    assert result.ok, result.diagnostics
    value = result.tir["functions"][0]["body"][0]["value"]
    assert value["k"] == "listcomp"
    assert len(value["clauses"]) == 2


def test_translate_fills_default_arguments():
    result = api.translate("def g(x, y=2):\n    return x + y\n\ndef f():\n    return g(1)\n")
    assert result.ok, result.diagnostics
    call = result.tir["functions"][1]["body"][0]["value"]
    assert call["args"] == [
        {"k": "const", "pytype": "int", "value": 1},
        {"k": "const", "pytype": "int", "value": 2},
    ]


def test_explicit_argument_wins_over_the_default():
    result = api.translate("def g(x, y=2):\n    return x + y\n\ndef f():\n    return g(1, 5)\n")
    assert result.ok, result.diagnostics
    assert result.tir["functions"][1]["body"][0]["value"]["args"][1]["value"] == 5


def test_reject_non_literal_default():
    result = api.translate("def f(xs=[]):\n    return xs\n")
    assert not result.ok
    assert any(d.code == "TM1001" for d in result.diagnostics)


def test_reject_keyword_only_default():
    result = api.translate("def f(*, x=1):\n    return x\n")
    assert not result.ok
    assert any(d.code == "TM1001" for d in result.diagnostics)


def test_translate_fstring_concatenates_parts():
    result = api.translate("def f(x):\n    return f'v={x}'\n")
    assert result.ok, result.diagnostics
    value = result.tir["functions"][0]["body"][0]["value"]
    assert value["k"] == "binop"
    assert value["op"] == "add"
    assert value["right"] == {
        "k": "builtin",
        "name": "str",
        "args": [{"k": "var", "name": "x"}],
        "kwargs": {},
    }


def test_reject_fstring_format_spec():
    result = api.translate("def f(x):\n    return f'{x:>5}'\n")
    assert not result.ok
    assert any(d.code == "TM1004" for d in result.diagnostics)


def test_reject_fstring_conversion():
    result = api.translate("def f(x):\n    return f'{x!r}'\n")
    assert not result.ok
    assert any(d.code == "TM1004" for d in result.diagnostics)


def test_local_import_unused_is_dropped():
    result = api.translate("def f():\n    import os\n    return 1\n")
    assert result.ok, result.diagnostics


def test_local_import_used_is_rejected():
    result = api.translate("def f():\n    import json\n    return json.loads('{}')\n")
    assert not result.ok
    assert any(d.code == "TM1006" for d in result.diagnostics)


def test_translate_generator_expression_materializes():
    result = api.translate("def f(xs):\n    return sum(x for x in xs)\n")
    assert result.ok, result.diagnostics
    kinds = [statement["k"] for statement in result.tir["functions"][0]["body"]]
    assert kinds == ["let", "for", "return"]


def test_translate_item_assignment():
    result = api.translate("def f(xs, i, v):\n    xs[i] = v\n    return xs\n")
    assert result.ok, result.diagnostics
    assert result.tir["functions"][0]["body"][0] == {
        "k": "setitem",
        "name": "xs",
        "index": {"k": "var", "name": "i"},
        "value": {"k": "var", "name": "v"},
    }


def test_attribute_assignment_translates():
    result = api.translate("def f(obj):\n    obj.x = 1\n    return obj\n")
    assert result.ok, result.diagnostics
    assert result.tir["functions"][0]["body"][0] == {
        "k": "setattr",
        "name": "obj",
        "attr": "x",
        "value": {"k": "const", "pytype": "int", "value": 1},
    }


def test_reject_item_mutation_of_an_aliased_container():
    result = api.translate("def f(xs):\n    ys = xs\n    xs[0] = 1\n    return ys\n")
    assert not result.ok
    assert any(d.code == "TM1002" for d in result.diagnostics)


def test_hoist_nested_function():
    result = api.translate(
        "def outer(a, b):\n"
        "    def biggest(x, y):\n"
        "        if x > y:\n"
        "            return x\n"
        "        return y\n"
        "    return biggest(a, b)\n"
    )
    assert result.ok, result.diagnostics
    names = [function["name"] for function in result.tir["functions"]]
    assert names == ["outer", "outer__biggest"]


def test_nested_function_capture_is_lifted():
    result = api.translate(
        "def outer(x):\n    def inner():\n        return x\n    return inner()\n"
    )
    assert result.ok
    inner = next(fn for fn in result.tir["functions"] if fn["name"] == "outer__inner")
    assert [param for param in inner["params"]] == ["x"]


def test_nested_function_capture_of_reassigned_local_translates():
    result = api.translate(
        "def outer():\n    x = 1\n    def inner():\n        return x\n    x = 2\n    return inner()\n"
    )
    assert result.ok, result.diagnostics


def test_reject_conditional_nested_function():
    result = api.translate(
        "def outer(flag):\n"
        "    if flag:\n"
        "        def inner():\n"
        "            return 1\n"
        "    return 1\n"
    )
    assert not result.ok
    assert any(d.code == "TM1001" for d in result.diagnostics)
