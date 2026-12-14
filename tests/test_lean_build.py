import shutil
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.lean

LEAN_DIR = Path(__file__).resolve().parents[1] / "Lean"


def _lake() -> str | None:
    found = shutil.which("lake")
    if found is not None:
        return found
    candidate = Path.home() / ".elan" / "bin" / "lake"
    return str(candidate) if candidate.is_file() else None


@pytest.mark.skipif(_lake() is None, reason="Lean toolchain not installed")
def test_lean_library_builds():
    result = subprocess.run(
        [_lake(), "build"],
        cwd=LEAN_DIR,
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert result.returncode == 0, result.stderr or result.stdout
