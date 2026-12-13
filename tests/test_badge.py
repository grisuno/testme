from testme.badge import (
    BADGE_URL,
    FOOTER_END,
    FOOTER_START,
    ensure_tested_footer,
    footer_block,
    footer_line,
)


def test_footer_line_is_english_without_emoji():
    line = footer_line()
    assert line == "Tested with [TestMe](https://github.com/grisuno/testme)"
    assert line.isascii()
    assert BADGE_URL in line


def test_footer_block_is_anchored():
    block = footer_block()
    assert block.startswith(FOOTER_START)
    assert block.endswith(FOOTER_END)
    assert "Tested with [TestMe]" in block


def test_ensure_footer_appends_when_missing(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text("# Demo\n", encoding="utf-8")
    assert ensure_tested_footer(tmp_path) is True
    content = readme.read_text(encoding="utf-8")
    assert FOOTER_START in content and FOOTER_END in content
    assert "Tested with [TestMe]" in content


def test_ensure_footer_is_idempotent(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text("# Demo\n", encoding="utf-8")
    assert ensure_tested_footer(tmp_path) is True
    assert ensure_tested_footer(tmp_path) is False


def test_ensure_footer_wraps_plain_line(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text(
        "# Demo\n\nTested with [TestMe](https://github.com/grisuno/testme)\n",
        encoding="utf-8",
    )
    assert ensure_tested_footer(tmp_path) is True
    content = readme.read_text(encoding="utf-8")
    assert content.count("Tested with [TestMe]") == 1
    assert FOOTER_START in content


def test_ensure_footer_missing_readme(tmp_path):
    assert ensure_tested_footer(tmp_path / "empty") is False
