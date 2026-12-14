"""Propose `@law` decorators for existing pytest tests without rewriting them.

The source is only ever *inserted into*: an import line and the decorator
above the test. The test body, its comments and its formatting stay byte for
byte. The caller gets a unified diff (and the modified text) instead of a
silent overwrite, and `requires` is never invented: it starts as `True` with a
`TODO(human-review)` marker next to every proposed clause.
"""

from __future__ import annotations

import ast
import difflib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from testme.api import Diagnostic

PROPOSAL_SCHEMA = "testme.proposal/v1"
LAW_IMPORT = "from testme import law"
REVIEW = "# TODO(human-review)"


@dataclass(frozen=True)
class ProposedLaw:
    test: str
    functions: tuple[str, ...]
    requires: str
    ensures: str
    decorator: tuple[str, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "test": self.test,
            "functions": list(self.functions),
            "requires": self.requires,
            "ensures": self.ensures,
            "decorator": list(self.decorator),
        }


@dataclass(frozen=True)
class ProposalReport:
    ok: bool
    path: str
    laws: tuple[ProposedLaw, ...]
    diff: str
    modified: str
    diagnostics: tuple[Diagnostic, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "schema": PROPOSAL_SCHEMA,
            "ok": self.ok,
            "path": self.path,
            "laws": [law.to_json() for law in self.laws],
            "diff": self.diff,
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
        }


def _is_law_decorator(node: ast.expr) -> bool:
    if isinstance(node, ast.Name):
        return node.id == "law"
    if isinstance(node, ast.Call):
        return _is_law_decorator(node.func)
    if isinstance(node, ast.Attribute):
        return node.attr == "law"
    return False


def _has_law_import(tree: ast.Module) -> bool:
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "testme":
            if any(alias.name == "law" for alias in node.names):
                return True
        if isinstance(node, ast.Import):
            if any(alias.name == "testme" for alias in node.names):
                return True
    return False


def _test_functions(tree: ast.Module) -> list[ast.FunctionDef]:
    return [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and (node.name == "test" or node.name.startswith("test_"))
    ]


def _called_functions(asserts: list[ast.Assert], defined: frozenset[str]) -> tuple[str, ...]:
    called: set[str] = set()
    for statement in asserts:
        for node in ast.walk(statement.test):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in defined:
                    called.add(node.func.id)
    return tuple(sorted(called))


def _has_literal(asserts: list[ast.Assert]) -> bool:
    for statement in asserts:
        for node in ast.walk(statement.test):
            if isinstance(node, ast.Constant) and not isinstance(node.value, bool):
                return True
    return False


def _ensures(asserts: list[ast.Assert]) -> str:
    clauses: list[str] = []
    for statement in asserts:
        text = ast.unparse(statement.test)
        if text not in clauses:
            clauses.append(text)
    return " and ".join(f"({clause})" if len(clauses) > 1 else clause for clause in clauses)


def _decorator_lines(ensures: str) -> tuple[str, ...]:
    return (
        "@law(",
        f'    requires="True",  {REVIEW}: tighten the domain',
        f'    ensures="{ensures}",  {REVIEW}',
        ")",
    )


def propose(source: str, *, path: str = "<source>") -> ProposalReport:
    try:
        tree = ast.parse(source, filename=path)
    except SyntaxError as exc:
        return ProposalReport(
            False,
            path,
            (),
            "",
            source,
            (Diagnostic("TM1000", f"syntax error: {exc.msg}"),),
        )
    defined = frozenset(
        node.name for node in tree.body if isinstance(node, ast.FunctionDef)
    )
    needs_import = not _has_law_import(tree)
    lines = source.splitlines(keepends=True)
    insertions: dict[int, list[str]] = {}
    laws: list[ProposedLaw] = []
    diagnostics: list[Diagnostic] = []
    for function in _test_functions(tree):
        if any(_is_law_decorator(decorator) for decorator in function.decorator_list):
            continue
        asserts = [node for node in ast.walk(function) if isinstance(node, ast.Assert)]
        if not asserts:
            continue
        functions = _called_functions(asserts, defined)
        if not functions:
            continue
        if _has_literal(asserts):
            diagnostics.append(
                Diagnostic(
                    "TM7003",
                    f"{function.name} asserts a concrete literal; refusing to propose an overfit law",
                    hint="parameterize the assertion or write @law by hand",
                )
            )
            continue
        ensures = _ensures(asserts)
        decorator = _decorator_lines(ensures)
        anchor = (
            function.decorator_list[0].lineno - 1
            if function.decorator_list
            else function.lineno - 1
        )
        block: list[str] = []
        if needs_import:
            block.extend([LAW_IMPORT + "\n", "\n"])
            needs_import = False
        block.extend(line + "\n" for line in decorator)
        insertions.setdefault(anchor, []).extend(block)
        laws.append(
            ProposedLaw(
                test=function.name,
                functions=functions,
                requires="True",
                ensures=ensures,
                decorator=decorator,
            )
        )
    if not laws:
        return ProposalReport(True, path, (), "", source, tuple(diagnostics))
    modified_lines: list[str] = []
    for index, line in enumerate(lines):
        modified_lines.extend(insertions.get(index, ()))
        modified_lines.append(line)
    modified_lines.extend(insertions.get(len(lines), ()))
    modified = "".join(modified_lines)
    diff = "".join(
        difflib.unified_diff(
            lines,
            modified_lines,
            fromfile=path,
            tofile=path,
            lineterm="\n",
        )
    )
    return ProposalReport(True, path, tuple(laws), diff, modified, tuple(diagnostics))


def propose_file(path: str | Path, *, write: bool = False) -> ProposalReport:
    target = Path(path)
    try:
        source = target.read_text(encoding="utf-8")
    except OSError as exc:
        return ProposalReport(
            False, str(target), (), "", "",
            (Diagnostic("TM7004", f"cannot read {target}: {exc}"),),
        )
    from testme import determinism as det

    report = propose(source, path=det.relative_path(target))
    if write and report.laws:
        target.write_text(report.modified, encoding="utf-8")
    return report
