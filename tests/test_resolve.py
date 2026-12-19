"""Import resolution and diagnostic robustness of the law closure."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

from testme import api, resolve
from testme.kernel import find_lake, lean_project_dir

ROOT = Path(__file__).resolve().parents[1]
needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir(ROOT) is None,
    reason="Lean toolchain not installed",
)


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_import_table_maps_from_import(tmp_path):
    origin = _write(tmp_path / "tests" / "test_x.py", "")
    tree = ast.parse("from pkg.mod import fn as alias\nimport other.mod\n")
    table = resolve.import_table(tree, origin)
    assert table["alias"] == resolve.ImportedName("alias", "pkg.mod", "fn")
    assert table["other"] == resolve.ImportedName("other", "other.mod", "")


def test_import_table_resolves_relative_imports(tmp_path):
    _write(tmp_path / "tests" / "__init__.py", "")
    _write(tmp_path / "tests" / "sub" / "__init__.py", "")
    origin = _write(tmp_path / "tests" / "sub" / "test_x.py", "")
    tree = ast.parse("from ..helpers import fn\nfrom . import local\n")
    table = resolve.import_table(tree, origin)
    assert table["fn"].module == "tests.helpers"
    assert table["local"].module == "tests.sub"


def test_relative_import_above_root_is_ignored(tmp_path):
    origin = _write(tmp_path / "test_x.py", "")
    tree = ast.parse("from ..helpers import fn\n")
    assert resolve.import_table(tree, origin) == {}


def test_find_module_prefers_origin_tree(tmp_path):
    module = _write(tmp_path / "pkg" / "mod.py", "def fn():\n    return 1\n")
    origin = _write(tmp_path / "tests" / "test_x.py", "")
    assert resolve.find_module("pkg.mod", origin) == module


def test_find_module_supports_packages(tmp_path):
    init = _write(tmp_path / "pkg" / "__init__.py", "def fn():\n    return 1\n")
    origin = _write(tmp_path / "tests" / "test_x.py", "")
    assert resolve.find_module("pkg", origin) == init


def test_find_module_missing(tmp_path):
    origin = _write(tmp_path / "tests" / "test_x.py", "")
    assert resolve.find_module("testme_no_such_module_xyz", origin) is None


def test_function_source_includes_closure_callees_first(tmp_path):
    module = _write(
        tmp_path / "mod.py",
        "def outer(x):\n    return helper(x)\n\n\ndef helper(x):\n    return x + 1\n\n\ndef unused():\n    return 0\n",
    )
    assert resolve.function_source(module, "outer") == (
        "def helper(x):\n    return x + 1",
        "def outer(x):\n    return helper(x)",
    )


def test_function_source_missing_name(tmp_path):
    module = _write(tmp_path / "mod.py", "def fn():\n    return 1\n")
    assert resolve.function_source(module, "nope") is None


def test_function_source_unparsable_module(tmp_path):
    module = _write(tmp_path / "mod.py", "def broken(:\n")
    assert resolve.function_source(module, "broken") is None


def test_translate_unsupported_operator_is_a_diagnostic():
    result = api.translate("def f(x):\n    return x @ 2\n")
    assert not result.ok
    assert any(diagnostic.code == "TM1004" for diagnostic in result.diagnostics)
    assert result.tir is None


def test_translate_unsupported_loop_target_is_a_diagnostic():
    result = api.translate("def f(xs):\n    for a, b in xs:\n        pass\n")
    assert not result.ok
    assert any(diagnostic.code == "TM1004" for diagnostic in result.diagnostics)
    assert result.tir is None


@needs_lean
def test_verify_resolves_an_imported_function(tmp_path):
    _write(tmp_path / "pkg" / "maths.py", "def double(x):\n    return x * 2\n")
    origin = _write(
        tmp_path / "tests" / "test_law.py",
        "from testme import law\n"
        "from pkg.maths import double\n\n\n"
        "@law(requires=\"True\", ensures=\"double(2) == 4\", proof=\"rfl\")\n"
        "def test_double():\n"
        "    assert double(2) == 4\n",
    )
    law = api.Law(name="test_double", requires="True", ensures="double(2) == 4", proof="rfl")
    result = api.verify(law, proof="rfl", source=origin)
    assert result.status == "verified", result.to_json()


@needs_lean
def test_verify_reports_an_unresolved_import(tmp_path):
    origin = _write(
        tmp_path / "tests" / "test_law.py",
        "from nowhere import absent\n\n\ndef test_absent():\n    assert absent(1) == 1\n",
    )
    law = api.Law(name="test_absent", requires="True", ensures="absent(1) == 1", proof="rfl")
    result = api.verify(law, proof="rfl", source=origin)
    assert result.status == "unsupported"
    assert any(diagnostic.code == "TM1005" for diagnostic in result.diagnostics)


def test_closure_skips_annotation_only_references(tmp_path):
    (tmp_path / "mod.py").write_text(
        "class Spec:\n"
        "    pass\n\n\n"
        "def build(items: list[Spec]) -> int:\n"
        "    return len(items)\n",
        encoding="utf-8",
    )
    source = resolve.function_source(tmp_path / "mod.py", "build")
    assert "class Spec" not in source


def test_closure_skips_isinstance_class_argument(tmp_path):
    (tmp_path / "mod2.py").write_text(
        "class Kind:\n"
        "    pass\n\n\n"
        "def check(value) -> bool:\n"
        "    return isinstance(value, Kind)\n",
        encoding="utf-8",
    )
    source = resolve.function_source(tmp_path / "mod2.py", "check")
    assert "class Kind" not in source
