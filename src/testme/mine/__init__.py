"""Mine ReadMenator's graph into canonical law candidates.

ReadMenator (https://github.com/grisuno/ReadMenator) emits `graph.json`: one
node per module with its symbols, and `imports`/`calls` edges. This module
consumes that graph -- it does not invent a second IR -- and answers, per
function: which tests exercise it, which functions it closes over
(topologically), and whether every call it can reach is pure.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from testme.api import Diagnostic
from testme.tir import PURE_BUILTINS, PURE_METHODS

MINING_SCHEMA = "testme.candidates/v1"
READMENATOR_TIMEOUT_S = 120

C_PURE_BUILTINS = frozenset({"strchr", "strcmp", "strlen"})
DECORATORS = frozenset({"law"})
PURE_CALLS = PURE_BUILTINS | PURE_METHODS | C_PURE_BUILTINS


@dataclass(frozen=True)
class Candidate:
    module: str
    name: str
    tests: tuple[str, ...]
    closure: tuple[str, ...]
    pure: bool

    def to_json(self) -> dict[str, Any]:
        return {
            "module": self.module,
            "name": self.name,
            "tests": list(self.tests),
            "closure": list(self.closure),
            "pure": self.pure,
        }


@dataclass(frozen=True)
class MiningReport:
    ok: bool
    candidates: tuple[Candidate, ...]
    diagnostics: tuple[Diagnostic, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "schema": MINING_SCHEMA,
            "ok": self.ok,
            "candidates": [candidate.to_json() for candidate in self.candidates],
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
        }


def _functions(graph: dict[str, Any]) -> dict[str, tuple[str, str]]:
    table: dict[str, tuple[str, str]] = {}
    for node in graph.get("nodes", ()):
        module = node.get("id")
        if not isinstance(module, str):
            continue
        for symbol in node.get("symbols", ()):
            if symbol.get("kind") == "function":
                table[f"{module}::{symbol['name']}"] = (module, symbol["name"])
    return table


def _calls(graph: dict[str, Any]) -> dict[str, set[str]]:
    edges: dict[str, set[str]] = {}
    for edge in graph.get("edges", ()):
        if edge.get("relation") != "calls":
            continue
        source, target = edge.get("source"), edge.get("target")
        if isinstance(source, str) and isinstance(target, str):
            edges.setdefault(source, set()).add(target)
    return edges


def _is_test(name: str) -> bool:
    return name == "test" or name.startswith("test_")


def _pure_functions(table: dict[str, tuple[str, str]], calls: dict[str, set[str]]) -> set[str]:
    pure = set(table)
    changed = True
    while changed:
        changed = False
        for key in tuple(pure):
            for target in calls.get(key, ()):
                if target in table:
                    ok = target in pure
                else:
                    name = target.rsplit("::", 1)[-1]
                    ok = name in DECORATORS or name in PURE_CALLS
                if not ok:
                    pure.discard(key)
                    changed = True
                    break
    return pure


def _closure(key: str, table: dict[str, tuple[str, str]], calls: dict[str, set[str]]) -> tuple[str, ...]:
    order: list[str] = []
    seen: set[str] = set()
    home = table[key][0]

    def display(node: str) -> str:
        module, name = table[node]
        return name if module == home else f"{module}::{name}"

    def visit(node: str) -> None:
        if node in seen:
            return
        seen.add(node)
        for target in sorted(calls.get(node, ())):
            if target in table:
                visit(target)
        order.append(display(node))

    visit(key)
    return tuple(order)


def mine_graph(graph: dict[str, Any]) -> MiningReport:
    if not isinstance(graph, dict) or "nodes" not in graph:
        return MiningReport(
            False,
            (),
            (Diagnostic("TM7002", "not a ReadMenator graph: missing 'nodes'"),),
        )
    table = _functions(graph)
    calls = _calls(graph)
    pure = _pure_functions(table, calls)
    tests: dict[str, set[str]] = {}
    for key in table:
        module, name = table[key]
        if not _is_test(name):
            continue
        for target in calls.get(key, ()):
            if target in table and not _is_test(table[target][1]):
                tests.setdefault(target, set()).add(name)
    candidates = tuple(
        Candidate(
            module=table[key][0],
            name=table[key][1],
            tests=tuple(sorted(tests.get(key, ()))),
            closure=_closure(key, table, calls),
            pure=True,
        )
        for key in sorted(pure)
        if not _is_test(table[key][1])
    )
    return MiningReport(True, candidates, ())


def mine(target: str | Path, *, timeout_s: int = READMENATOR_TIMEOUT_S) -> MiningReport:
    path = Path(target)
    if path.is_file():
        if path.suffix != ".json":
            return MiningReport(
                False, (), (Diagnostic("TM7002", f"not a ReadMenator graph: {path}"),)
            )
        try:
            graph = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return MiningReport(False, (), (Diagnostic("TM7002", f"cannot read graph: {exc}"),))
        return mine_graph(graph)
    if not path.is_dir():
        return MiningReport(False, (), (Diagnostic("TM7002", f"no such target: {path}"),))
    executable = shutil.which("readmenator")
    if executable is None:
        return MiningReport(
            False,
            (),
            (
                Diagnostic(
                    "TM7001",
                    "ReadMenator is not installed",
                    hint="pip install readmenator, or pass an existing graph.json",
                ),
            ),
        )
    graph_path = path / "graph.json"
    existed = graph_path.exists()
    try:
        completed = subprocess.run(
            [
                executable,
                str(path),
                "--json",
                "--no-analysis",
                "--no-video",
                "--no-agent-output",
                "--no-agent-injection",
            ],
            capture_output=True,
            text=True,
            timeout=timeout_s,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return MiningReport(
            False,
            (),
            (Diagnostic("TM7003", f"ReadMenator exceeded {timeout_s}s"),),
        )
    if completed.returncode != 0 or not graph_path.is_file():
        message = (completed.stderr or completed.stdout or "").strip().splitlines()
        detail = message[-1] if message else f"exit {completed.returncode}"
        return MiningReport(
            False, (), (Diagnostic("TM7002", f"ReadMenator failed: {detail}"),)
        )
    try:
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
    finally:
        if not existed:
            graph_path.unlink(missing_ok=True)
    return mine_graph(graph)
