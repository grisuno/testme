from testme.sandbox import run_code


def test_run_emits_canonical_value():
    result = run_code("import testme.api as tm\ntm.emit({'b': 1, 'a': [1, 2]})\n")
    assert result.ok, result.error
    assert result.emitted == ({"a": [1, 2], "b": 1},)


def test_blocks_open():
    result = run_code("open('/etc/passwd')\n")
    assert not result.ok
    assert result.status == "sandbox_violation"
    assert result.exit_code == 4


def test_blocks_foreign_import():
    result = run_code("import socket\n")
    assert result.status == "sandbox_violation"


def test_blocks_dunder_access():
    result = run_code("x = (1).__class__\n")
    assert result.status == "sandbox_violation"


def test_user_exception_is_reported():
    result = run_code("raise ValueError('boom')\n")
    assert not result.ok
    assert result.error is not None
    assert result.error["type"] == "ValueError"


def test_syntax_error_is_structured():
    result = run_code("def f(:\n")
    assert result.status == "sandbox_violation"
    assert result.error["diagnostics"][0]["code"] == "TM4002"


def test_timeout_is_bounded():
    result = run_code("while True:\n    pass\n", timeout_s=1)
    assert not result.ok
    assert result.status in {"timeout", "error"}
