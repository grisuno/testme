import pytest

from testme.law import law


@law(requires="True", ensures="x == x")
def sample_law(x):
    return x


def test_metadata():
    spec = sample_law.__testme_law__
    assert spec.name == "sample_law"
    assert spec.params == ("x",)
    assert spec.requires == "True"
    assert spec.ensures == "x == x"


def test_skips_without_verify(monkeypatch):
    monkeypatch.delenv("TESTME_VERIFY", raising=False)
    with pytest.raises(pytest.skip.Exception):
        sample_law()


def test_verify_mode_without_toolchain_skips(monkeypatch):
    monkeypatch.setenv("TESTME_VERIFY", "1")
    with pytest.raises((pytest.skip.Exception, AssertionError)):
        sample_law()


class _FakeConfig:
    def __init__(self, rootpath, testme):
        self.rootpath = rootpath
        self._testme = testme

    def getoption(self, name):
        assert name == "--testme"
        return self._testme


class _FakeSession:
    def __init__(self, config):
        self.config = config


def test_sessionfinish_marks_tested(tmp_path):
    from testme import plugin

    readme = tmp_path / "README.md"
    readme.write_text("# Demo\n", encoding="utf-8")
    plugin.pytest_sessionfinish(_FakeSession(_FakeConfig(tmp_path, True)), 0)
    assert "Tested with [TestMe]" in readme.read_text(encoding="utf-8")


def test_sessionfinish_skips_without_flag(tmp_path):
    from testme import plugin

    readme = tmp_path / "README.md"
    readme.write_text("# Demo\n", encoding="utf-8")
    plugin.pytest_sessionfinish(_FakeSession(_FakeConfig(tmp_path, False)), 0)
    assert "Tested with [TestMe]" not in readme.read_text(encoding="utf-8")


def test_sessionfinish_skips_on_failure(tmp_path):
    from testme import plugin

    readme = tmp_path / "README.md"
    readme.write_text("# Demo\n", encoding="utf-8")
    plugin.pytest_sessionfinish(_FakeSession(_FakeConfig(tmp_path, True)), 1)
    assert "Tested with [TestMe]" not in readme.read_text(encoding="utf-8")
