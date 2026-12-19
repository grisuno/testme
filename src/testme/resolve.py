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


def _external_roots() -> tuple[Path, ...]:
    """Directories holding the interpreter's own modules (stdlib, site)."""
    import sysconfig

    roots: list[Path] = []
    for key in ("stdlib", "platstdlib", "purelib", "platlib"):
        value = sysconfig.get_paths().get(key)
        if value:
            roots.append(Path(value).resolve())
    return tuple(roots)


def is_project_module(path: Path) -> bool:
    """Whether `path` belongs to the project instead of the interpreter.

    The closure only follows project modules: pulling stdlib internals
    (pathlib, dataclasses) would translate the whole standard library.

    Args:
        path: Candidate module file.

    Returns:
        True when the file is outside the interpreter's own directories.
    """
    resolved = path.resolve()
    return not any(
        resolved == root or root in resolved.parents for root in _external_roots()
    )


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


@dataclass
class _ModuleState:
    """Parsed view of one module used by the cross-module closure."""

    lines: list[str]
    functions: dict[str, ast.FunctionDef]
    constants: dict[str, ast.stmt]
    imports: dict[str, ImportedName]
    classes: dict[str, ast.ClassDef]


def _module_state(path: Path) -> _ModuleState | None:
    try:
        text = path.read_text(encoding="utf-8")
        tree = ast.parse(text)
    except (OSError, SyntaxError, UnicodeDecodeError):
        return None
    constants: dict[str, ast.stmt] = {}
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        ):
            constants[node.targets[0].id] = node
        elif (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.value is not None
        ):
            constants[node.target.id] = node
    return _ModuleState(
        lines=text.splitlines(keepends=True),
        functions=_definitions(tree),
        constants=constants,
        imports=import_table(tree, path),
        classes={node.name: node for node in tree.body if isinstance(node, ast.ClassDef)},
    )


def closure_sources(origin: Path, seeds: list[str]) -> tuple[str, ...] | None:
    """Resolve `seeds` (names bound in `origin`) across modules, verbatim.

    Follows the import graph: a name imported from another project module
    pulls in that module's function (with its own same-module callees,
    constants and imports, recursively), so a law can pin a function whose
    logic is spread over several files. Modules are parsed, never imported,
    so resolution stays deterministic and side-effect free.

    Args:
        origin: File that binds the seed names (usually a test file).
        seeds: Names to resolve, e.g. the functions a law calls.

    Returns:
        Source chunks in dependency order (definitions before uses), or
        None when a seed resolves to nothing.
    """
    states: dict[Path, _ModuleState | None] = {}
    chunks: list[str] = []
    seen: set[tuple[Path, str]] = set()

    def state(path: Path) -> _ModuleState | None:
        if path not in states:
            states[path] = _module_state(path)
        return states[path]

    def chunk(path: Path, node: ast.stmt, current: _ModuleState) -> str:
        return "".join(current.lines[node.lineno - 1:node.end_lineno]).rstrip("\n")

    def loaded(node: ast.AST) -> list[str]:
        """Loaded names with annotation subtrees skipped: a type annotation
        has no runtime effect, so it must not drag a class into the closure."""
        names: list[str] = []

        def walk(current: ast.AST | list) -> None:
            if isinstance(current, list):
                for item in current:
                    walk(item)
                return
            if isinstance(current, ast.AnnAssign):
                if current.value is not None:
                    walk(current.value)
                return
            if isinstance(current, ast.arg) or isinstance(current, ast.FunctionDef):
                if isinstance(current, ast.FunctionDef):
                    walk(current.body)
                return
            if (
                isinstance(current, ast.Call)
                and isinstance(current.func, ast.Name)
                and current.func.id in ("isinstance", "issubclass")
                and len(current.args) == 2
            ):
                walk(current.args[0])
                return
            if isinstance(current, ast.Name) and isinstance(current.ctx, ast.Load):
                names.append(current.id)
            for child in ast.iter_child_nodes(current):
                walk(child)

        walk(node)
        return names

    def visit_import(module_path: Path, local: str) -> bool:
        current = state(module_path)
        if current is None:
            return False
        imported = current.imports.get(local)
        if imported is None or not imported.attribute:
            return False
        target = find_module(imported.module, module_path)
        if target is None or not is_project_module(target):
            return False
        return visit(target, imported.attribute)

    def local_imports(node: ast.AST, module_path: Path) -> dict[str, ImportedName]:
        """Imports declared inside a function body, resolved absolute."""
        table: dict[str, ImportedName] = {}
        for child in ast.walk(node):
            if isinstance(child, ast.ImportFrom):
                module = absolute_module(child.module, child.level, module_path)
                if module is None:
                    continue
                for alias in child.names:
                    if alias.name == "*":
                        continue
                    table[alias.asname or alias.name] = ImportedName(
                        alias.asname or alias.name, module, alias.name
                    )
        return table

    def visit_dependency(module_path: Path, dependency: str, locals_table: dict[str, ImportedName]) -> None:
        current = state(module_path)
        if current is None:
            return
        if dependency in current.functions or dependency in current.constants or dependency in current.classes:
            visit(module_path, dependency)
        elif dependency in current.imports:
            visit_import(module_path, dependency)
        elif dependency in locals_table:
            imported = locals_table[dependency]
            target = find_module(imported.module, module_path)
            if target is not None and is_project_module(target):
                visit(target, imported.attribute)

    def visit(module_path: Path, name: str) -> bool:
        key = (module_path, name)
        if key in seen:
            return True
        seen.add(key)
        current = state(module_path)
        if current is None:
            return False
        if name in current.functions:
            node: ast.stmt = current.functions[name]
        elif name in current.constants:
            node = current.constants[name]
        elif name in current.classes:
            node = current.classes[name]
        else:
            return visit_import(module_path, name)
        locals_table = local_imports(node, module_path)
        for dependency in loaded(node):
            visit_dependency(module_path, dependency, locals_table)
        chunks.append(chunk(module_path, node, current))
        return True

    for seed in seeds:
        if not visit(origin, seed):
            return None
    return tuple(chunks)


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
