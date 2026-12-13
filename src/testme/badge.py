from __future__ import annotations

from pathlib import Path

FOOTER_START = "<!-- testme-footer -->"
FOOTER_END = "<!-- /testme-footer -->"
BADGE_URL = "https://github.com/grisuno/testme"

README_CANDIDATES = (
    "README.md",
    "README.rst",
    "Readme.md",
    "readme.md",
)


def footer_line() -> str:
    return f"Tested with [TestMe]({BADGE_URL})"


def footer_block() -> str:
    return f"{FOOTER_START}\n\n---\n\n{footer_line()}\n\n{FOOTER_END}"


def _find_readme(repo_path: str | Path) -> Path | None:
    root = Path(repo_path)
    for name in README_CANDIDATES:
        candidate = root / name
        if candidate.is_file() and not candidate.is_symlink():
            return candidate
    return None


def ensure_tested_footer(repo_path: str | Path) -> bool:
    """Append or refresh the anchored TestMe footer in the project README.

    Returns True when the README was created or modified, False otherwise.
    """
    readme = _find_readme(repo_path)
    if readme is None:
        return False
    try:
        content = readme.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    block = footer_block()
    plain_line = footer_line()
    if FOOTER_START in content and FOOTER_END in content:
        start = content.find(FOOTER_START)
        end = content.find(FOOTER_END) + len(FOOTER_END)
        current = content[start:end]
        if current.strip() == block.strip():
            return False
        updated = content[:start].rstrip("\n") + "\n\n" + block + "\n" + content[end:].lstrip("\n")
        try:
            readme.write_text(updated.rstrip("\n") + "\n", encoding="utf-8")
        except OSError:
            return False
        return True
    if plain_line in content:
        updated = content.replace(plain_line, block, 1)
        try:
            readme.write_text(updated.rstrip("\n") + "\n", encoding="utf-8")
        except OSError:
            return False
        return True
    updated = content.rstrip("\n") + "\n\n" + block + "\n"
    try:
        readme.write_text(updated, encoding="utf-8")
    except OSError:
        return False
    return True
