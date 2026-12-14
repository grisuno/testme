"""Run generated Lean through the kernel and audit the axioms it used.

The generated file is elaborated by the pinned Lean toolchain of the `Lean/`
project (`lake env lean`) in a subprocess with a timeout and a process group
that is killed on expiry. A theorem is only `verified` when elaboration
succeeds *and* `#print axioms` names no axiom outside the allowlist.
"""

from __future__ import annotations

import os
import re
import resource
import shutil
import signal
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from testme.api import Diagnostic, Location
from testme.audit import audit_axioms, audit_lean_source

DEFAULT_TIMEOUT_S = 120
OUTPUT_LIMIT = 65536

EXIT_VERIFIED = 0
EXIT_FAILED = 1
EXIT_UNSUPPORTED = 2
EXIT_TOOLCHAIN = 3
EXIT_SANDBOX = 4

_STATUS_EXIT = {
    "verified": EXIT_VERIFIED,
    "failed": EXIT_FAILED,
    "unsupported": EXIT_UNSUPPORTED,
    "toolchain_missing": EXIT_TOOLCHAIN,
    "exhausted": EXIT_SANDBOX,
}

_ERROR_LINE = re.compile(r"^(?P<file>[^:\n]+):(?P<line>\d+):(?P<col>\d+): error(?:\([^)]*\))?:\s*(?P<message>.*)$")
_DEPENDS_ON = re.compile(r"depends on axioms:\s*\[([^\]]*)\]")
_NO_AXIOMS = re.compile(r"does not depend on any axioms")


@dataclass(frozen=True)
class KernelResult:
    status: str
    ok: bool
    axioms: tuple[str, ...]
    diagnostics: tuple[Diagnostic, ...]
    output: str
    exit_code: int

    def to_json(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "ok": self.ok,
            "axioms": list(self.axioms),
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
            "exit_code": self.exit_code,
        }


def exit_code(status: str) -> int:
    return _STATUS_EXIT.get(status, EXIT_FAILED)


def find_lake() -> str | None:
    found = shutil.which("lake")
    if found is not None:
        return found
    candidate = Path.home() / ".elan" / "bin" / "lake"
    return str(candidate) if candidate.is_file() else None


def lean_project_dir(start: str | Path | None = None) -> Path | None:
    configured = os.environ.get("TESTME_LEAN_DIR")
    if configured:
        path = Path(configured)
        return path if (path / "lean-toolchain").is_file() else None
    current = Path(start or Path.cwd()).resolve()
    for candidate in (current, *current.parents):
        if (candidate / "lean-toolchain").is_file():
            return candidate
        if (candidate / "Lean" / "lean-toolchain").is_file():
            return candidate / "Lean"
    return None


def parse_axioms(output: str) -> tuple[str, ...] | None:
    match = _DEPENDS_ON.search(output)
    if match is not None:
        return tuple(sorted({name.strip() for name in match.group(1).split(",") if name.strip()}))
    if _NO_AXIOMS.search(output):
        return ()
    return None


STRICT_OPTIONS = ("set_option autoImplicit false", "set_option relaxedAutoImplicit false")


def _with_strict_options(source: str) -> str:
    lines = source.splitlines()
    index = 0
    for position, line in enumerate(lines):
        if line.startswith("import "):
            index = position + 1
    return "\n".join(lines[:index] + list(STRICT_OPTIONS) + lines[index:]) + "\n"


def _parse_errors(output: str, filename: str) -> tuple[Diagnostic, ...]:
    diagnostics: list[Diagnostic] = []
    for line in output.splitlines():
        match = _ERROR_LINE.match(line.strip())
        if match is None:
            continue
        diagnostics.append(
            Diagnostic(
                "TM3100",
                match.group("message").strip() or "Lean rejected the generated source",
                Location(filename, int(match.group("line")), int(match.group("col"))),
            )
        )
    if not diagnostics:
        diagnostics.append(Diagnostic("TM3100", "Lean rejected the generated source"))
    return tuple(diagnostics)


def _limits(cpu_s: int):
    def apply() -> None:
        os.setsid()
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_s, cpu_s))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))

    return apply


@dataclass(frozen=True)
class _Run:
    status: str
    returncode: int
    output: str


def _run_lean(
    payload: str,
    timeout_s: int,
    *,
    filename: str = "Law.lean",
    extra_args: tuple[str, ...] = (),
    lean_path: str | None = None,
    directory: str | None = None,
) -> _Run:
    lake = find_lake()
    project = lean_project_dir()
    if lake is None or project is None:
        return _Run("toolchain_missing", 127, "")
    timeout_s = max(1, int(timeout_s))
    with tempfile.TemporaryDirectory(prefix="testme-kernel-") as tmp:
        root = directory or tmp
        path = Path(root) / filename
        path.write_text(payload, encoding="utf-8")
        env = dict(os.environ)
        if lean_path is not None:
            env["LEAN_PATH"] = lean_path
        process = subprocess.Popen(
            [lake, "env", "lean", *extra_args, str(path)],
            cwd=project,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env,
            preexec_fn=_limits(timeout_s + 5),
        )
        try:
            stdout, stderr = process.communicate(timeout=timeout_s)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            stdout, stderr = process.communicate()
            return _Run("exhausted", 124, ((stdout or "") + (stderr or ""))[:OUTPUT_LIMIT])
    return _Run("ran", process.returncode or 0, ((stdout or "") + (stderr or ""))[:OUTPUT_LIMIT])


def _toolchain_missing() -> KernelResult:
    return KernelResult(
        status="toolchain_missing",
        ok=False,
        axioms=(),
        diagnostics=(
            Diagnostic(
                "TM3001",
                "Lean toolchain not found",
                hint="install elan/Lean 4 and pin it in Lean/lakefile.toml",
            ),
        ),
        output="",
        exit_code=EXIT_TOOLCHAIN,
    )


def _exhausted(run: _Run, timeout_s: int) -> KernelResult:
    return KernelResult(
        status="exhausted",
        ok=False,
        axioms=(),
        diagnostics=(
            Diagnostic(
                "TM3101",
                f"kernel exceeded {timeout_s}s",
                hint="raise the timeout or reduce the closure; never weaken the law",
            ),
        ),
        output=run.output,
        exit_code=EXIT_SANDBOX,
    )


def _audit(theorem: str, output: str) -> KernelResult:
    parsed = parse_axioms(output)
    if parsed is None:
        return KernelResult(
            status="failed",
            ok=False,
            axioms=(),
            diagnostics=(
                Diagnostic(
                    "TM3102",
                    f"the kernel did not report axioms for {theorem!r}",
                    hint="the statement may not have elaborated as a theorem",
                ),
            ),
            output=output,
            exit_code=EXIT_FAILED,
        )
    report = audit_axioms(parsed)
    if not report.ok:
        return KernelResult(
            status="failed",
            ok=False,
            axioms=report.axioms,
            diagnostics=report.findings,
            output=output,
            exit_code=EXIT_FAILED,
        )
    return KernelResult(
        status="verified",
        ok=True,
        axioms=report.axioms,
        diagnostics=(),
        output=output,
        exit_code=EXIT_VERIFIED,
    )


def check_source(
    source: str,
    *,
    theorem: str | None = None,
    timeout_s: int = DEFAULT_TIMEOUT_S,
) -> KernelResult:
    """Elaborate `source` and, when `theorem` is given, audit its axioms.

    With a theorem, elaboration and kernel checking are split across two
    processes: the first one only produces an `.olean` (untrusted), and the
    second one imports it with `--trust=0`, so every imported declaration is
    re-type-checked by the kernel before the axioms are read.
    """
    preflight = audit_lean_source(source, filename="Law.lean")
    if not preflight.ok:
        return KernelResult(
            status="failed",
            ok=False,
            axioms=(),
            diagnostics=preflight.findings,
            output="",
            exit_code=EXIT_FAILED,
        )

    if theorem is None:
        run = _run_lean(source, timeout_s)
        if run.status == "toolchain_missing":
            return _toolchain_missing()
        if run.status == "exhausted":
            return _exhausted(run, timeout_s)
        if run.returncode != 0:
            return KernelResult(
                status="failed",
                ok=False,
                axioms=(),
                diagnostics=_parse_errors(run.output, "Law.lean"),
                output=run.output,
                exit_code=EXIT_FAILED,
            )
        strict = _run_lean(_with_strict_options(source), timeout_s)
        if strict.status == "ran" and strict.returncode != 0:
            return KernelResult(
                status="failed",
                ok=False,
                axioms=(),
                diagnostics=(
                    Diagnostic(
                        "TM3103",
                        "the artifact only elaborates with implicit binder inference",
                        hint="write every binder explicitly; the kernel recheck disables autoImplicit",
                    ),
                ),
                output=strict.output,
                exit_code=EXIT_FAILED,
            )
        return KernelResult(
            status="verified",
            ok=True,
            axioms=(),
            diagnostics=(),
            output=run.output,
            exit_code=EXIT_VERIFIED,
        )

    with tempfile.TemporaryDirectory(prefix="testme-elab-") as tmp:
        module = "Out"
        elaborated = _run_lean(
            _with_strict_options(source),
            timeout_s,
            filename=f"{module}.lean",
            extra_args=("-R", tmp, "-o", str(Path(tmp) / f"{module}.olean")),
            directory=tmp,
        )
        if elaborated.status == "toolchain_missing":
            return _toolchain_missing()
        if elaborated.status == "exhausted":
            return _exhausted(elaborated, timeout_s)
        if elaborated.returncode != 0:
            return KernelResult(
                status="failed",
                ok=False,
                axioms=(),
                diagnostics=_parse_errors(elaborated.output, "Law.lean"),
                output=elaborated.output,
                exit_code=EXIT_FAILED,
            )
        checker = _run_lean(
            f"import {module}\n\n#print axioms {theorem}\n",
            timeout_s,
            filename="Checker.lean",
            extra_args=("--trust=0", "-R", tmp),
            lean_path=tmp,
            directory=tmp,
        )
        if checker.status == "toolchain_missing":
            return _toolchain_missing()
        if checker.status == "exhausted":
            return _exhausted(checker, timeout_s)
        if checker.returncode != 0:
            return KernelResult(
                status="failed",
                ok=False,
                axioms=(),
                diagnostics=(
                    Diagnostic(
                        "TM3104",
                        "the kernel rejected the elaborated module",
                        hint="--trust=0 re-type-checks every imported declaration",
                    ),
                ) + _parse_errors(checker.output, "Checker.lean"),
                output=checker.output,
                exit_code=EXIT_FAILED,
            )
        return _audit(theorem, checker.output)


_AXIOM_LINE = re.compile(
    r"'(?P<name>[^']+)' (?P<rest>does not depend on any axioms|depends on axioms: \[(?P<axioms>[^\]]*)\])"
)
_NAMESPACE = re.compile(r"^\s*namespace\s+(\S+)\s*$")
_SECTION = re.compile(r"^\s*(?:noncomputable\s+)?section(?:\s+(\S+))?\s*$")
_MUTUAL = re.compile(r"^\s*mutual\s*$")
_END = re.compile(r"^\s*end(?:\s+(\S+))?\s*$")
_DECLARATION = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+|noncomputable\s+)*"
    r"(?:theorem|lemma)\s+(«[^»]+»|[^\s:]+)"
)


def _normalize_name(name: str) -> str:
    return name.replace("«", "").replace("»", "")


def parse_axiom_reports(output: str) -> dict[str, tuple[str, ...]]:
    reports: dict[str, tuple[str, ...]] = {}
    for match in _AXIOM_LINE.finditer(output):
        name = _normalize_name(match.group("name"))
        if match.group("axioms") is None:
            reports[name] = ()
        else:
            reports[name] = tuple(
                sorted({axiom.strip() for axiom in match.group("axioms").split(",") if axiom.strip()})
            )
    return reports


def declared_theorems(source: str) -> tuple[str, ...]:
    """Theorem and lemma names of a Lean source, qualified by their namespace."""
    stack: list[tuple[str, str]] = []
    names: list[str] = []
    for line in source.splitlines():
        if line.lstrip().startswith("--"):
            continue
        match = _NAMESPACE.match(line)
        if match is not None:
            stack.append(("namespace", match.group(1)))
            continue
        match = _SECTION.match(line)
        if match is not None:
            stack.append(("section", match.group(1) or ""))
            continue
        if _MUTUAL.match(line):
            stack.append(("mutual", ""))
            continue
        if _END.match(line):
            if stack:
                stack.pop()
            continue
        match = _DECLARATION.match(line)
        if match is not None:
            prefix = ".".join(name for kind, name in stack if kind == "namespace")
            names.append(f"{prefix}.{match.group(1)}" if prefix else match.group(1))
    return tuple(names)


@dataclass(frozen=True)
class DeclarationReport:
    ok: bool
    status: str
    declarations: tuple[tuple[str, tuple[str, ...]], ...]
    findings: tuple[Diagnostic, ...]
    output: str
    exit_code: int

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "status": self.status,
            "declarations": [
                {"name": name, "axioms": list(axioms)} for name, axioms in self.declarations
            ],
            "findings": [finding.to_json() for finding in self.findings],
            "exit_code": self.exit_code,
        }


def audit_declarations(
    source: str,
    *,
    names: tuple[str, ...] | None = None,
    timeout_s: int = DEFAULT_TIMEOUT_S,
) -> DeclarationReport:
    """Audit the axioms of every theorem by asking the kernel, not a regex."""
    preflight = audit_lean_source(source, filename="Audit.lean")
    if not preflight.ok:
        return DeclarationReport(False, "failed", (), preflight.findings, "", EXIT_FAILED)
    selected = names if names is not None else declared_theorems(source)
    if not selected:
        return DeclarationReport(True, "verified", (), (), "", EXIT_VERIFIED)
    payload = source + "\n" + "\n".join(f"#print axioms {name}" for name in selected) + "\n"
    run = _run_lean(payload, timeout_s)
    if run.status == "toolchain_missing":
        return DeclarationReport(
            False, "toolchain_missing", (),
            (Diagnostic("TM3001", "Lean toolchain not found",
                        hint="install elan/Lean 4 and pin it in Lean/lakefile.toml"),),
            "", EXIT_TOOLCHAIN,
        )
    if run.status == "exhausted":
        return DeclarationReport(
            False, "exhausted", (),
            (Diagnostic("TM3101", f"kernel exceeded {timeout_s}s"),),
            run.output, EXIT_SANDBOX,
        )
    if run.returncode != 0:
        return DeclarationReport(
            False, "failed", (), _parse_errors(run.output, "Audit.lean"),
            run.output, EXIT_FAILED,
        )
    reports = parse_axiom_reports(run.output)
    declarations: list[tuple[str, tuple[str, ...]]] = []
    findings: list[Diagnostic] = []
    for name in selected:
        axioms = reports.get(_normalize_name(name))
        if axioms is None:
            findings.append(
                Diagnostic("TM5102", f"the kernel reported no axioms for {name!r}")
            )
            continue
        declarations.append((name, axioms))
        findings.extend(audit_axioms(axioms).findings)
    return DeclarationReport(
        ok=not findings,
        status="failed" if findings else "verified",
        declarations=tuple(declarations),
        findings=tuple(findings),
        output=run.output,
        exit_code=EXIT_FAILED if findings else EXIT_VERIFIED,
    )
