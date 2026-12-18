"""Resolve imported names in a law's closure to their module source.

A law lives in a test file but names the function under test through an
import. The translator rejects every module-level import except testme, so
the closure must carry the imported function's source instead of the import
statement. Resolution is a pure path search (the module is never imported),
which keeps it deterministic and free of side effects.
"""

from __future__ import annotations

import ast
import sys
from dataclasses import dataclass
from pathlib import Path

MODULE_SUFFIX = ".py"
PACKAGE_INIT = "__init__.py"


@dataclass(frozen=True)
class ImportedName:
    """One name bound by a module-level import.

    Attributes:
        local: Name bound in the importing module.
        module: Absolute dotted module the name comes from.
        attribute: Original name inside that module (empty for module imports).
    """

    local: str
    module: str
    attribute: str


def _package_parts(origin: Path) -> list[str]:
    """Return the dotted package parts of `origin`'s directory, outermost first."""
    parts: list[str] = []
    current = origin.parent
    while (current / PACKAGE_INIT).is_file() and current.name:
        parts.insert(0, current.name)
        current = current.parent
    return parts


def absolute_module(module: str | None, level: int, origin: Path) -> str | None:
    """Resolve a possibly relative import to an absolute dotted module.

    Args:
        module: The `module` part of the import statement, if any.
        level: Relative level (0 for absolute imports).
        origin: File containing the import.

    Returns:
        The absolute dotted module, or None when a relative import climbs
        above the package root.
    """
    if level == 0:
        return module
    parts = _package_parts(origin)
    if level - 1 > len(parts):
        return None
    kept = parts[: len(parts) - (level - 1)]
    if module:
        kept = kept + module.split(".")
    return ".".join(kept) if kept else None


def import_table(tree: ast.Module, origin: Path) -> dict[str, ImportedName]:
    """Map every module-level import binding to where it comes from.

    Args:
        tree: Parsed importing module.
        origin: File the tree was parsed from.

    Returns:
        Binding name to :class:`ImportedName`; star imports are ignored.
    """
    table: dict[str, ImportedName] = {}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            module = absolute_module(node.module, node.level, origin)
            if module is None:
                continue
            for alias in node.names:
                if alias.name == "*":
                    continue
                local = alias.asname or alias.name
                table[local] = ImportedName(local, module, alias.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                local = alias.asname or alias.name.split(".")[0]
                table[local] = ImportedName(local, alias.name, "")
    return table


def search_roots(origin: Path) -> tuple[Path, ...]:
    """Return the directories searched for modules, in deterministic order.

    Args:
        origin: File containing the import.

    Returns:
        The file's directory, its ancestors, then `sys.path` entries.
    """
    roots: list[Path] = [origin.parent, *origin.parent.parents]
    roots.extend(Path(entry) for entry in sys.path if entry)
    unique: list[Path] = []
    seen: set[str] = set()
    for root in roots:
        key = str(root)
        if key not in seen:
            seen.add(key)
            unique.append(root)
    return tuple(unique)


def find_module(dotted: str, origin: Path) -> Path | None:
    """Locate the file of a dotted module without importing it.

    Args:
        dotted: Absolute dotted module name.
        origin: File containing the import.

    Returns:
        The module file, or None when no search root holds it.
    """
    relative = Path(*dotted.split("."))
    for root in search_roots(origin):
        candidate = root / relative.with_suffix(MODULE_SUFFIX)
        if candidate.is_file():
            return candidate
        package = root / relative / PACKAGE_INIT
        if package.is_file():
            return package
    return None


def _definitions(tree: ast.Module) -> dict[str, ast.FunctionDef]:
    return {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}


def _closure_order(name: str, table: dict[str, ast.FunctionDef]) -> list[str]:
    """Return `name` and its same-module callees, callees before callers."""
    order: list[str] = []
    seen: set[str] = set()

    def visit(current: str) -> None:
        if current in seen:
            return
        seen.add(current)
        for node in ast.walk(table[current]):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in table:
                    visit(node.func.id)
        order.append(current)

    visit(name)
    return order


def function_source(path: Path, name: str) -> tuple[str, ...] | None:
    """Return the verbatim source of `name` and its same-module closure.

    Args:
        path: Module file to read.
        name: Top-level function to extract.

    Returns:
        Source chunks in callee-first order, or None when the module does
        not define the function.
    """
    try:
        text = path.read_text(encoding="utf-8")
        tree = ast.parse(text)
    except (OSError, SyntaxError, UnicodeDecodeError):
        return None
    table = _definitions(tree)
    if name not in table:
        return None
    lines = text.splitlines(keepends=True)
    return tuple(
        "".join(lines[table[item].lineno - 1:table[item].end_lineno]).rstrip("\n")
        for item in _closure_order(name, table)
    )
