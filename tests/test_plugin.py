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
