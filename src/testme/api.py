from __future__ import annotations

import ast
import functools
import os as _os
import platform as _platform
import shutil as _shutil
import subprocess as _subprocess
from dataclasses import dataclass
from pathlib import Path as _Path
from typing import Any, Callable, Iterable

from testme import determinism as det

__all__ = [
    "AxiomReport",
    "Diagnostic",
    "GroundingReport",
    "Law",
    "Location",
    "TestmeError",
    "TranslationResult",
    "VerifyResult",
    "cache",
    "check_axioms",
    "emit",
    "export",
    "ground",
    "help",
    "kernel_axioms",
    "mark_tested",
    "mine",
    "propose",
    "report",
    "translate",
    "translate_c",
    "verify",
]


class TestmeError(Exception):
    def __init__(self, code: str, message: str, hint: str | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.hint = hint

    def to_json(self) -> dict[str, Any]:
        data: dict[str, Any] = {"code": self.code, "message": self.message}
        if self.hint is not None:
            data["hint"] = self.hint
        return data


@dataclass(frozen=True)
class Location:
    file: str
    line: int
    column: int

    def to_json(self) -> dict[str, Any]:
        return {"file": self.file, "line": self.line, "column": self.column}


@dataclass(frozen=True)
class Diagnostic:
    code: str
    message: str
    location: Location | None = None
    hint: str | None = None

    def to_json(self) -> dict[str, Any]:
        data: dict[str, Any] = {"code": self.code, "message": self.message}
        if self.location is not None:
            data["location"] = self.location.to_json()
        if self.hint is not None:
            data["hint"] = self.hint
        return data


@dataclass(frozen=True)
class Law:
    name: str
    requires: str
    ensures: str
    proof: str | None = None
    params: tuple[str, ...] = ()
    max_heartbeats: int | None = None

    def to_json(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "requires": self.requires,
            "ensures": self.ensures,
            "params": list(self.params),
            "proof_sha256": det.sha256_text(self.proof) if self.proof is not None else None,
        }


@dataclass(frozen=True)
class AxiomReport:
    ok: bool
    axioms: tuple[str, ...]
    forbidden: tuple[str, ...]
    findings: tuple[Diagnostic, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "axioms": list(self.axioms),
            "forbidden": list(self.forbidden),
            "findings": [finding.to_json() for finding in self.findings],
        }


@dataclass(frozen=True)
class GroundingReport:
    ok: bool
    builtin: str
    status: str
    checked: int
    seed: int
    divergences: tuple[dict[str, Any], ...]
    diagnostics: tuple[Diagnostic, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "builtin": self.builtin,
            "status": self.status,
            "checked": self.checked,
            "seed": self.seed,
            "divergences": list(self.divergences),
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
        }


@dataclass(frozen=True)
class TranslationResult:
    ok: bool
    module: str
    functions: tuple[str, ...]
    tir: dict[str, Any] | None
    diagnostics: tuple[Diagnostic, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "module": self.module,
            "functions": list(self.functions),
            "tir": self.tir,
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
        }


@dataclass(frozen=True)
class VerifyResult:
    ok: bool
    status: str
    law: Law
    diagnostics: tuple[Diagnostic, ...]
    receipt: dict[str, Any]

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "status": self.status,
            "law": self.law.to_json(),
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
            "receipt": self.receipt,
        }

    def format(self) -> str:
        lines = [f"law: {self.law.name}", f"status: {self.status}", f"ok: {str(self.ok).lower()}"]
        lines.extend(f"- {d.code}: {d.message}" for d in self.diagnostics)
        return "\n".join(lines)


@functools.lru_cache(maxsize=1)
def lean_toolchain() -> dict[str, str | None]:
    def find(name: str) -> str | None:
        found = _shutil.which(name)
        if found is not None:
            return found
        candidate = _Path.home() / ".elan" / "bin" / name
        return str(candidate) if candidate.is_file() else None

    def project_dir() -> _Path | None:
        configured = _os.environ.get("TESTME_LEAN_DIR")
        if configured and (_Path(configured) / "lean-toolchain").is_file():
            return _Path(configured)
        for candidate in (_Path.cwd(), _Path.cwd() / "Lean"):
            if (candidate / "lean-toolchain").is_file():
                return candidate
        return None

    lean = find("lean")
    lake = find("lake")
    version: str | None = None
    if lean is not None:
        directory = project_dir()
        try:
            completed = _subprocess.run(
                [lean, "--version"],
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
                cwd=str(directory) if directory is not None else None,
            )
            output = (completed.stdout or completed.stderr).strip()
            version = output if completed.returncode == 0 else None
        except (OSError, _subprocess.SubprocessError):
            version = None
    return {"lean": lean, "lake": lake, "version": version}


def translate(source: str | _Path, module: str | None = None) -> TranslationResult:
    from testme.tir import translate_source

    if isinstance(source, _Path):
        path = source
        text = path.read_text(encoding="utf-8")
        name = module or path.stem
    elif "\n" not in source and source.endswith(".py") and _Path(source).is_file():
        path = _Path(source)
        text = path.read_text(encoding="utf-8")
        name = module or path.stem
    else:
        text = source
        name = module or "<string>"
    return translate_source(text, module=name)


def translate_c(source: str | _Path, module: str | None = None) -> TranslationResult:
    """Parse pure C source into the same TIR as Python, or reject it."""
    from testme.cfront import translate_source as translate_c_source

    if isinstance(source, _Path):
        text = source.read_text(encoding="utf-8")
        name = module or source.stem
    elif "\n" not in source and source.endswith((".c", ".h")) and _Path(source).is_file():
        path = _Path(source)
        text = path.read_text(encoding="utf-8")
        name = module or path.stem
    else:
        text = source
        name = module or "<string>"
    return translate_c_source(text, module=name)


def _law_roots(law: Law) -> set[str]:
    roots: set[str] = set()
    for expression in (law.requires, law.ensures):
        try:
            tree = ast.parse(expression, mode="eval")
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                roots.add(node.func.id)
    return roots


def _law_closure(text: str, law: Law, origin: _Path | None = None) -> str | None:
    """Keep only the functions the law reaches; None when it needs none.

    This is the PLAN's dependency cutoff: unrelated imports and test helpers
    never enter the translation, so a law verifies the code it names. A name
    the law calls but the file imports is resolved to the imported module's
    source (see :mod:`testme.resolve`), so a law can pin a function that
    lives outside the test file without duplicating it.
    """
    roots = _law_roots(law)
    if not roots:
        return text
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return text
    definitions = {
        node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)
    }
    chunks: list[str] = []
    from testme.emit import LAW_PREDICATES

    remote = sorted(roots - set(definitions) - LAW_PREDICATES)
    if remote:
        if origin is None:
            return None
        from testme import resolve

        imports = resolve.import_table(tree, origin)
        resolved: set[tuple[str, str]] = set()
        for name in remote:
            imported = imports.get(name)
            if imported is None:
                return None
            path = resolve.find_module(imported.module, origin)
            if path is None:
                return None
            key = (str(path), imported.attribute or imported.local)
            if key in resolved:
                continue
            resolved.add(key)
            source = resolve.function_source(path, imported.attribute or imported.local)
            if source is None:
                return None
            chunks.extend(source)
    selected: set[str] = set()
    stack = [name for name in roots if name in definitions]
    while stack:
        name = stack.pop()
        if name in selected:
            continue
        selected.add(name)
        for node in ast.walk(definitions[name]):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id in definitions
            ):
                stack.append(node.func.id)
    constants = {
        (node.targets[0].id if isinstance(node, ast.Assign) else node.target.id): node
        for node in tree.body
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        ) or (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.value is not None
        )
    }
    used: set[str] = set()
    for name in selected:
        for node in ast.walk(definitions[name]):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                used.add(node.id)
    stack = sorted(used & set(constants))
    while stack:
        name = stack.pop()
        if name in selected:
            continue
        selected.add(name)
        for node in ast.walk(constants[name]):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load) and node.id in constants:
                stack.append(node.id)
    lines = text.splitlines(keepends=True)
    chunks.extend(
        "".join(lines[node.lineno - 1:node.end_lineno]).rstrip("\n")
        for node in tree.body
        if (isinstance(node, ast.FunctionDef) and node.name in selected)
        or (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id in selected
        )
        or (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id in selected
        )
    )
    if not chunks:
        return None
    return "\n\n".join(chunks) + "\n"


def verify(law: Law, *, proof: str | None = None, source: str | _Path | None = None) -> VerifyResult:
    proof_text = proof if proof is not None else law.proof
    diagnostics: list[Diagnostic] = []
    if not law.requires.strip():
        diagnostics.append(Diagnostic("TM2001", "law requires a non-empty `requires` clause"))
    if not law.ensures.strip():
        diagnostics.append(Diagnostic("TM2002", "law requires a non-empty `ensures` clause"))

    sources: dict[str, str] = {}
    source_is_file = False
    if source is not None:
        path = _Path(source)
        try:
            source_is_file = path.is_file()
        except OSError:
            source_is_file = False
        if source_is_file:
            sources[det.relative_path(path)] = det.sha256_file(path)

    toolchain = lean_toolchain()
    if proof_text is None:
        diagnostics.append(
            Diagnostic("TM3002", "no proof supplied for law", hint="pass proof=... or set proof= in @law")
        )
    if toolchain["lean"] is None or toolchain["lake"] is None:
        diagnostics.append(
            Diagnostic(
                "TM3001",
                "Lean toolchain not found",
                hint="install elan/Lean 4 and pin it in Lean/lakefile.toml",
            )
        )

    axioms: tuple[str, ...] = ()
    if any(d.code == "TM3001" for d in diagnostics):
        status = "toolchain_missing"
    elif diagnostics:
        status = "invalid"
    else:
        from testme.emit import emit_law, emit_module, law_ident
        from testme.kernel import check_source

        tir: dict[str, Any] | None = None
        status = "unsupported"
        if source is not None:
            path = _Path(source)
            if source_is_file:
                filtered = _law_closure(path.read_text(encoding="utf-8"), law, origin=path)
                translated = (
                    translate(filtered, module=path.stem)
                    if filtered is not None
                    else None
                )
            else:
                translated = translate(source)
            if translated is None:
                pass
            elif not translated.ok:
                diagnostics.extend(translated.diagnostics)
            else:
                tir = translated.tir
        if not diagnostics:
            module_lean = ""
            if tir is not None:
                module = emit_module(tir)
                if not module.ok:
                    diagnostics.extend(module.diagnostics)
                else:
                    module_lean = module.lean or ""
            if not diagnostics:
                emitted = emit_law(
                    law,
                    params=law.params,
                    tir=tir,
                    proof=proof_text,
                    include_header=tir is None,
                )
                if not emitted.ok:
                    diagnostics.extend(emitted.diagnostics)
                else:
                    kernel = check_source(
                        module_lean + (emitted.lean or ""),
                        theorem=f"TestmeLaws.«{law_ident(law.name)}»",
                    )
                    status = kernel.status
                    axioms = kernel.axioms
                    diagnostics.extend(kernel.diagnostics)

    lean_version = toolchain["version"] or "unavailable"
    receipt: dict[str, Any] = {
        "schema": det.RECEIPT_SCHEMA,
        "status": status,
        "law": law.to_json(),
        "sources": sources,
        "cache_key": det.cache_key(
            sources=sources,
            law=law.to_json(),
            proof=proof_text,
            lean_version=lean_version,
            python_version=_platform.python_version(),
        ),
        "toolchain": {
            "lean": lean_version,
            "lake": toolchain["lake"] is not None,
            "python": _platform.python_version(),
        },
        "axioms": list(axioms),
        "diagnostics": [diagnostic.to_json() for diagnostic in diagnostics],
    }
    receipt["result_sha256"] = det.sha256_text(
        det.canonical_json(
            {
                "status": receipt["status"],
                "law": receipt["law"],
                "sources": receipt["sources"],
                "diagnostics": receipt["diagnostics"],
            }
        )
    )
    return VerifyResult(
        ok=status == "verified",
        status=status,
        law=law,
        diagnostics=tuple(diagnostics),
        receipt=receipt,
    )


def check_axioms(lean_src: str, filename: str = "<lean>") -> AxiomReport:
    from testme.audit import audit_lean_source

    return audit_lean_source(lean_src, filename=filename)


def propose(path: str | _Path, *, write: bool = False):
    """Propose `@law` decorators as a diff; never silently rewrites a test body."""
    from testme.propose import propose_file

    return propose_file(path, write=write)


def mine(target: str | _Path, *, timeout_s: int = 120):
    """Mine a ReadMenator graph (or a directory through the CLI) into law candidates."""
    from testme.mine import mine as mine_target

    return mine_target(target, timeout_s=timeout_s)


def kernel_axioms(lean_src: str, *, names: tuple[str, ...] | None = None):
    """Audit the axioms of every theorem with the kernel, per declaration."""
    from testme.kernel import audit_declarations

    return audit_declarations(lean_src, names=names)


def ground(builtin: str, n: int = 1000, seed: int = 0) -> GroundingReport:
    from testme.grounding import LEAN_EVALUATORS, ground_builtin
    from testme.kernel import find_lake, lean_project_dir

    evaluator = LEAN_EVALUATORS.get(builtin)
    if evaluator is not None and (find_lake() is None or lean_project_dir() is None):
        evaluator = None
    return ground_builtin(builtin, n=n, seed=seed, lean_evaluator=evaluator)


class _Cache:
    def root(self) -> _Path:
        return _Path(_os.environ.get("TESTME_CACHE_DIR", _Path.home() / ".cache" / "testme"))

    def stats(self) -> dict[str, Any]:
        root = self.root()
        if not root.exists():
            return {"entries": 0, "bytes": 0}
        files = [path for path in root.rglob("*") if path.is_file()]
        return {"entries": len(files), "bytes": sum(path.stat().st_size for path in files)}

    def invalidate(self) -> dict[str, Any]:
        import shutil as _shutil

        before = self.stats()
        root = self.root()
        if root.exists():
            _shutil.rmtree(root)
        return {"removed": before}

    def key(
        self,
        *,
        sources: dict[str, str],
        law: dict[str, Any],
        proof: str | None,
        lean_version: str,
        python_version: str,
    ) -> str:
        return det.cache_key(
            sources=sources,
            law=law,
            proof=proof,
            lean_version=lean_version,
            python_version=python_version,
        )


cache = _Cache()

_EMITTER: Callable[[Any], None] | None = None


def _set_emitter(emitter: Callable[[Any], None] | None) -> None:
    global _EMITTER
    _EMITTER = emitter


def emit(value: Any) -> None:
    if _EMITTER is not None:
        _EMITTER(value)
    else:
        print(det.canonical_json(value))


def export(name: str) -> str:
    raise TestmeError(
        "TM3004",
        f"no exported artifact named {name!r}",
        hint="run a verification with TESTME_EXPORT set first",
    )


def mark_tested(project_path: str | _Path) -> bool:
    """Leave the anchored TestMe footer in the project README."""
    from testme.badge import ensure_tested_footer

    return ensure_tested_footer(project_path)


def report(receipt: dict[str, Any]) -> str:
    law = receipt.get("law") or {}
    lines = [
        f"law: {law.get('name', '?')}",
        f"status: {receipt.get('status', '?')}",
        f"schema: {receipt.get('schema', '?')}",
        f"cache_key: {receipt.get('cache_key', '?')}",
    ]
    for diagnostic in receipt.get("diagnostics") or []:
        lines.append(f"- {diagnostic.get('code', '?')}: {diagnostic.get('message', '')}")
    return "\n".join(lines)


_HELP: dict[str, dict[str, Any]] = {
    "translate": {
        "signature": "tm.translate(source | path, module=None) -> TranslationResult",
        "summary": "Parse pure Python source into canonical TIR or reject it with structured diagnostics.",
        "example": "tm.emit(tm.translate('def double(x):\\n    return x * 2\\n').to_json())",
    },
    "verify": {
        "signature": "tm.verify(law=tm.Law(...), proof=..., source=...) -> VerifyResult",
        "summary": "State and check a law. Emits a deterministic receipt for every attempt.",
        "example": "tm.emit(tm.verify(tm.Law('id', 'True', 'x == x'), proof='by rfl').to_json())",
    },
    "check_axioms": {
        "signature": "tm.check_axioms(lean_src) -> AxiomReport",
        "summary": "Audit Lean source for forbidden axioms and escape hatches.",
        "example": "tm.emit(tm.check_axioms('theorem t : True := by trivial').to_json())",
    },
    "kernel_axioms": {
        "signature": "tm.kernel_axioms(lean_src, names=None) -> DeclarationReport",
        "summary": "Ask the kernel for the axioms of each theorem; authoritative over the regex.",
        "example": "tm.emit(tm.kernel_axioms('theorem t : True := by trivial').to_json())",
    },
    "mine": {
        "signature": "tm.mine(target, timeout_s=120) -> MiningReport",
        "summary": "Mine a ReadMenator graph into pure law candidates with tests and closure.",
        "example": "tm.emit(tm.mine('graph.json').to_json())",
    },
    "propose": {
        "signature": "tm.propose(path, write=False) -> ProposalReport",
        "summary": "Propose @law decorators for existing tests as a diff; the body is never rewritten.",
        "example": "tm.emit(tm.propose('tests/test_suma.py').to_json())",
    },
    "ground": {
        "signature": "tm.ground(builtin, n=1000, seed=0) -> GroundingReport",
        "summary": "Differential check of a modeled builtin against CPython with deterministic inputs.",
    },
    "cache": {
        "signature": "tm.cache.stats() | tm.cache.invalidate() | tm.cache.key(...)",
        "summary": "Inspect or clear the content-addressed verification cache.",
    },
    "report": {
        "signature": "tm.report(receipt_json) -> str",
        "summary": "Render a receipt as a short deterministic summary.",
    },
    "mark_tested": {
        "signature": "tm.mark_tested(project_path) -> bool",
        "summary": "Leave the anchored `Tested with TestMe` footer in the project README.",
    },
    "export": {
        "signature": "tm.export(name) -> str",
        "summary": "Return an exported proof term for independent rechecking.",
    },
    "emit": {
        "signature": "tm.emit(value)",
        "summary": "Set the canonical JSON result of a code-mode script.",
    },
}


def help(topic: str | None = None) -> dict[str, Any]:
    if topic is None:
        return {
            "sdk": sorted(_HELP),
            "protocol": "Scripts run in code mode under an AST preflight and rlimits (not a security sandbox) with `import testme.api as tm`; call tm.emit(value) to return canonical JSON.",
            "entrypoint": "mcp tool `run` or `testme run -f script.py`",
        }
    if topic not in _HELP:
        return {
            "error": {
                "code": "TM0001",
                "message": f"unknown topic {topic!r}",
                "topics": sorted(_HELP),
            }
        }
    return _HELP[topic]
