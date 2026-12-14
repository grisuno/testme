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


def test_blocks_module_escape_through_api():
    for code in (
        "import testme.api as tm\ntm.subprocess.run(['sh', '-c', 'id'])\n",
        "import testme.api as tm\ntm.shutil.rmtree('/')\n",
        "import testme.api as tm\ngetattr(tm, 'subprocess')\n",
        "import testme.api as tm\ntm.os.posix_spawn('/bin/true', [], {})\n",
        "import testme.api as tm\ntm.Path('/tmp/x').write_text('pwned')\n",
        "import testme.api as tm\ntm._os.system('id')\n",
        "from testme.api import _os\n",
        "import testme.api as tm\ntm.verify.__globals__\n",
        "x = '{0.__class__}'\ny = x.format(1)\n",
        "import testme.api as tm\nx = tm.verify\nx.__module__\n",
    ):
        result = run_code(code)
        assert not result.ok, code
        assert result.status == "sandbox_violation", code
