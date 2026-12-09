from testme import determinism as det


def test_canonical_json_sorts_keys_and_normalizes_unicode():
    assert det.canonical_json({"b": 1, "a": "e\u0301"}) == '{"a":"é","b":1}'


def test_canonical_json_rejects_nan():
    import pytest

    with pytest.raises(ValueError):
        det.canonical_json(float("nan"))


def test_cache_key_is_stable():
    kwargs = {
        "sources": {"m.py": "abc"},
        "law": {"name": "l"},
        "proof": "by rfl",
        "lean_version": "4",
        "python_version": "3.14",
    }
    assert det.cache_key(**kwargs) == det.cache_key(**kwargs)


def test_cache_key_changes_with_proof():
    base = {
        "sources": {"m.py": "abc"},
        "law": {"name": "l"},
        "lean_version": "4",
        "python_version": "3.14",
    }
    assert det.cache_key(proof="by rfl", **base) != det.cache_key(proof="by simp", **base)


def test_sha256_file(tmp_path):
    path = tmp_path / "a.txt"
    path.write_text("hello", encoding="utf-8")
    assert det.sha256_file(path) == det.sha256_text("hello")
