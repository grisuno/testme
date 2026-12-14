from __future__ import annotations

import ast
import json
import os
import resource
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from testme import determinism as det
from testme.api import Diagnostic, Location

ALLOWED_MODULES = frozenset({"testme.api"})
ALLOWED_STDLIB = frozenset(
    {
        "collections",
        "dataclasses",
        "functools",
        "itertools",
        "json",
        "math",
        "operator",
        "re",
        "statistics",
        "string",
    }
)
FORBIDDEN_CALLS = frozenset(
    {
        "__import__", "breakpoint", "compile", "delattr", "eval", "exec", "exit",
        "getattr", "globals", "input", "locals", "open", "quit", "setattr", "vars",
    }
)
FORBIDDEN_ATTRS = frozenset(
    {
        "builtins",
        "chdir",
        "chmod",
        "chown",
        "chroot",
        "execl",
        "execle",
        "execlp",
        "execv",
        "execve",
        "execvp",
        "ctypes",
        "fork",
        "format",
        "format_map",
        "importlib",
        "inspect",
        "kill",
        "killpg",
        "link",
        "makedirs",
        "os",
        "mkdir",
        "pathlib",
        "popen",
        "posix_spawn",
        "posix_spawnp",
        "remove",
        "rename",
        "replace",
        "rmdir",
        "setgid",
        "setpgid",
        "setrlimit",
        "setsid",
        "shutil",
        "setuid",
        "socket",
        "spawn",
        "spawnl",
        "spawnle",
        "spawnv",
        "spawnve",
        "spawnvp",
        "symlink",
        "sys",
        "system",
        "subprocess",
        "unlink",
        "waitpid",
        "write_bytes",
        "write_text",
    }
)

RESULT_MARKER = "__TESTME_RESULT__"

RUNNER = r'''
import json
import sys

import testme.api as tm

payload = json.loads(sys.stdin.read())
emitted = []
tm._set_emitter(emitted.append)
envelope = {"ok": True, "emitted": emitted, "error": None}
namespace = {"__name__": "__testme__", "__builtins__": __builtins__}
try:
    exec(compile(payload["code"], "<code>", "exec"), namespace)
except BaseException as exc:
    envelope["ok"] = False
    envelope["error"] = {"type": type(exc).__name__, "message": str(exc)}
sys.stdout.flush()
sys.stdout.write("\n" + "__TESTME_RESULT__" + json.dumps(envelope, sort_keys=True))
'''


@dataclass(frozen=True)
class RunResult:
    ok: bool
    status: str
    emitted: tuple[Any, ...]
    stdout: str
    stderr: str
    error: dict[str, Any] | None
    exit_code: int

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "status": self.status,
            "emitted": list(self.emitted),
            "stdout": self.stdout,
            "stderr": self.stderr,
            "error": self.error,
            "exit_code": self.exit_code,
        }


def preflight(code: str) -> list[Diagnostic]:
    try:
        tree = ast.parse(code, filename="<code>")
    except SyntaxError as exc:
        return [
            Diagnostic(
                "TM4002",
                f"syntax error: {exc.msg}",
                Location("<code>", exc.lineno or 1, exc.offset or 0),
            )
        ]

    diagnostics: list[Diagnostic] = []

    def add(node: ast.AST, code_name: str, message: str) -> None:
        diagnostics.append(
            Diagnostic(
                code_name,
                message,
                Location("<code>", getattr(node, "lineno", 1), getattr(node, "col_offset", 0)),
            )
        )

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_MODULES and alias.name.split(".")[0] not in ALLOWED_STDLIB:
                    add(node, "TM4001", f"import of {alias.name!r} is not allowed in code mode")
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module not in ALLOWED_MODULES and module.split(".")[0] not in ALLOWED_STDLIB:
                add(node, "TM4001", f"import from {module!r} is not allowed in code mode")
            if module in ALLOWED_MODULES:
                for alias in node.names:
                    if alias.name.startswith("_"):
                        add(node, "TM4001",
                            f"private name {alias.name!r} is not allowed in code mode")
        elif isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in FORBIDDEN_CALLS:
                add(node, "TM4001", f"call to {func.id!r} is not allowed in code mode")
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS or node.attr.startswith("_"):
                add(node, "TM4001",
                    f"attribute {node.attr!r} is not allowed in code mode")
        elif isinstance(node, ast.Name) and node.id.startswith("__") and node.id.endswith("__"):
            add(node, "TM4001", f"dunder name {node.id!r} is not allowed in code mode")
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            add(node, "TM4001", "global/nonlocal statements are not allowed in code mode")

    return diagnostics


def _environment(home: str) -> dict[str, str]:
    package_root = Path(__file__).resolve().parents[1]
    return {
        "PATH": os.defpath,
        "HOME": home,
        "TMPDIR": home,
        "PYTHONPATH": str(package_root),
        "PYTHONHASHSEED": "0",
        "PYTHONIOENCODING": "utf-8",
        "TZ": "UTC",
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
    }


def _limits(memory_mb: int, cpu_s: int):
    def apply() -> None:
        os.setsid()
        limit = memory_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_s, cpu_s))
        resource.setrlimit(resource.RLIMIT_FSIZE, (1024 * 1024, 1024 * 1024))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_NOFILE, (64, 64))

    return apply


def _decode(data: bytes | str | None) -> str:
    if data is None:
        return ""
    if isinstance(data, bytes):
        return data.decode("utf-8", "replace")
    return data


def run_code(
    code: str,
    *,
    timeout_s: int = 10,
    memory_mb: int = 512,
    output_limit: int = 65536,
) -> RunResult:
    diagnostics = preflight(code)
    if diagnostics:
        return RunResult(
            ok=False,
            status="sandbox_violation",
            emitted=(),
            stdout="",
            stderr="",
            error={
                "type": "SandboxViolation",
                "message": diagnostics[0].message,
                "diagnostics": [diagnostic.to_json() for diagnostic in diagnostics],
            },
            exit_code=4,
        )

    timeout_s = max(1, min(int(timeout_s), 60))
    payload = det.canonical_bytes({"code": code})

    with tempfile.TemporaryDirectory(prefix="testme-run-") as tmp:
        env = _environment(tmp)
        try:
            proc = subprocess.run(
                [sys.executable, "-B", "-c", RUNNER],
                input=payload,
                capture_output=True,
                timeout=timeout_s,
                cwd=tmp,
                env=env,
                preexec_fn=_limits(memory_mb, timeout_s),
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            return RunResult(
                ok=False,
                status="timeout",
                emitted=(),
                stdout=_decode(exc.stdout)[:output_limit],
                stderr=_decode(exc.stderr)[:output_limit],
                error={"type": "Timeout", "message": f"code exceeded {timeout_s}s"},
                exit_code=4,
            )

    stdout = _decode(proc.stdout)[:output_limit]
    stderr = _decode(proc.stderr)[:output_limit]
    index = stdout.rfind(RESULT_MARKER)
    if index < 0:
        return RunResult(
            ok=False,
            status="error",
            emitted=(),
            stdout=stdout,
            stderr=stderr,
            error={
                "type": "RunnerError",
                "message": "sandbox runner produced no result",
                "exit_code": proc.returncode,
            },
            exit_code=proc.returncode if proc.returncode != 0 else 1,
        )

    envelope = json.loads(stdout[index + len(RESULT_MARKER) :])
    ok = bool(envelope.get("ok")) and proc.returncode == 0
    error = envelope.get("error")
    if not ok and error is None:
        error = {"type": "RunnerError", "message": f"runner exited with {proc.returncode}"}
    return RunResult(
        ok=ok,
        status="ok" if ok else "error",
        emitted=tuple(envelope.get("emitted") or ()),
        stdout=stdout[:index],
        stderr=stderr,
        error=error,
        exit_code=0 if ok else 1,
    )
