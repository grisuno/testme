import json

from testme.cli import main


def test_version(capsys):
    assert main(["version"]) == 0
    assert capsys.readouterr().out.strip().startswith("testme ")


def test_help_topic(capsys):
    assert main(["help", "translate"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["signature"].startswith("tm.translate")


def test_translate_ok(tmp_path, capsys):
    path = tmp_path / "m.py"
    path.write_text("def double(x):\n    return x * 2\n", encoding="utf-8")
    assert main(["translate", str(path), "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert payload["functions"] == ["double"]


def test_translate_rejected(tmp_path, capsys):
    path = tmp_path / "m.py"
    path.write_text("import os\n", encoding="utf-8")
    assert main(["translate", str(path)]) == 2
    assert "rejected" in capsys.readouterr().out


def test_verify_prints_receipt(capsys):
    code = main(["verify", "--requires", "True", "--ensures", "True", "--proof", "exact requires"])
    payload = json.loads(capsys.readouterr().out)
    assert payload["receipt"]["schema"] == "testme.receipt/v1"
    assert code in {0, 3}


def test_audit_lean(tmp_path, capsys):
    path = tmp_path / "t.lean"
    path.write_text("theorem t : True := by sorry\n", encoding="utf-8")
    assert main(["audit", str(path)]) == 2
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is False


def test_ground_unknown(capsys):
    assert main(["ground", "nosuchbuiltin"]) == 2
    payload = json.loads(capsys.readouterr().out)
    assert payload["status"] == "unsupported"


def test_cache_stats(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("TESTME_CACHE_DIR", str(tmp_path / "cache"))
    assert main(["cache", "stats"]) == 0
    assert json.loads(capsys.readouterr().out) == {"entries": 0, "bytes": 0}


def test_receipt_is_identical_across_cli_and_api(capsys):
    from testme import api

    law = api.Law(name="id", requires="True", ensures="True", proof="exact requires")
    direct = api.verify(law)
    code = main(["verify", "--name", "id", "--requires", "True", "--ensures", "True", "--proof", "exact requires"])
    payload = json.loads(capsys.readouterr().out)
    assert code in {0, 3}
    assert payload["receipt"] == direct.receipt
