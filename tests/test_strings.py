"""String builtins: `str()` grounding and f-string laws through the kernel."""

from pathlib import Path

import pytest

from testme import api
from testme.kernel import find_lake, lean_project_dir

ROOT = Path(__file__).resolve().parents[1]
needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir(ROOT) is None,
    reason="Lean toolchain not installed",
)


@needs_lean
def test_fstring_law_verifies_for_an_int():
    source = "def label(x):\n    return f'v={x}'\n"
    law = api.Law(name="test_label", requires="True", ensures="label(3) == 'v=3'", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_fstring_law_verifies_for_a_string():
    source = "def tag(name):\n    return f'<{name}>'\n"
    law = api.Law(name="test_tag", requires="True", ensures="tag('a') == '<a>'", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()
