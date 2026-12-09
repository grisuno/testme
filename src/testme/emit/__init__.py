from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from testme.api import Diagnostic


@dataclass(frozen=True)
class EmitResult:
    ok: bool
    lean: str | None
    diagnostics: tuple[Diagnostic, ...]

    def to_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "lean": self.lean,
            "diagnostics": [diagnostic.to_json() for diagnostic in self.diagnostics],
        }


def emit_module(tir: dict[str, Any]) -> EmitResult:
    return EmitResult(
        ok=False,
        lean=None,
        diagnostics=(
            Diagnostic(
                "TM1003",
                "Lean emission is not available in this build",
                hint="lands in M2 of PLAN.md once the Lean runtime is pinned",
            ),
        ),
    )
