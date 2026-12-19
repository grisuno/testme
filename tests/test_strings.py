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


@needs_lean
def test_str_strip_lower_chain_verifies():
    source = "def norm(s):\n    return s.strip().lower()\n"
    law = api.Law(name="test_norm", requires="True", ensures="norm('  ABC ') == 'abc'", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_str_startswith_verifies():
    source = "def g(s):\n    return s.startswith('ab')\n"
    for ensures in ("g('abc') == True", "g('xbc') == False"):
        law = api.Law(name="test_startswith", requires="True", ensures=ensures, proof="rfl")
        result = api.verify(law, proof="rfl", source=source)
        assert result.status == "verified", result.to_json()


@needs_lean
def test_str_upper_endswith_verifies():
    source = "def h(s):\n    return s.upper().endswith('C')\n"
    law = api.Law(name="test_upper_endswith", requires="True", ensures="h('abc') == True", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()
