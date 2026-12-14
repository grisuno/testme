from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable

from testme.api import Diagnostic, Location

ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})

PROOF_EXEC = re.compile(r"\b(?:run_tac|run_cmd|run_term_elab|elab)\b")

PROOF_ESCAPE = re.compile(
    r"^\s*(?:#|(?:import|namespace|section|end|theorem|lemma|axiom|def|instance|"
    r"macro|syntax|elab|notation|attribute|open|set_option|mutual)\b)",
    re.MULTILINE,
)


def audit_proof(proof: str, filename: str = "<proof>") -> tuple[Diagnostic, ...]:
    """Reject command-level escapes in a proof: it may only contain tactics."""
    findings: list[Diagnostic] = []
    matches = list(PROOF_ESCAPE.finditer(proof)) + list(PROOF_EXEC.finditer(proof))
    for match in sorted(matches, key=lambda item: item.start()):
        line = proof.count("\n", 0, match.start()) + 1
        column = match.start() - proof.rfind("\n", 0, match.start())
        findings.append(
            Diagnostic(
                "TM5010",
                "a proof may only contain tactics, not commands",
                Location(filename, line, column),
                hint="move declarations to the translator; the proof file cannot redeclare the goal",
            )
        )
    return tuple(findings)

FORBIDDEN_PATTERNS: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (re.compile(r"\bsorry\b"), "TM5001", "`sorry` is forbidden"),
    (re.compile(r"\bnative_decide\b"), "TM5002", "`native_decide` is forbidden"),
    (re.compile(r"(?:^|;)\s*(?:axiom|constant)\b", re.MULTILINE), "TM5003",
     "new axioms are forbidden"),
    (re.compile(r"@\[implemented_by\]"), "TM5004", "`implemented_by` is forbidden"),
    (re.compile(r"@\[extern"), "TM5005", "`extern` is forbidden"),
    (re.compile(r"#eval\b"), "TM5006", "`#eval` is forbidden"),
    (re.compile(r"\brun_cmd\b"), "TM5007", "`run_cmd` is forbidden"),
    (re.compile(r"^\s*initialize\b", re.MULTILINE), "TM5008", "`initialize` is forbidden"),
    (re.compile(r"^\s*import\s+all\b", re.MULTILINE), "TM5009", "`import all` is forbidden"),
)


@dataclass(frozen=True)
class AxiomReport:
    ok: bool
    axioms: tuple[str, ...]
    forbidden: tuple[str, ...]
    findings: tuple[Diagnostic, ...]

    def to_json(self) -> dict:
        return {
            "ok": self.ok,
            "axioms": list(self.axioms),
            "forbidden": list(self.forbidden),
            "findings": [finding.to_json() for finding in self.findings],
        }


def audit_axioms(axioms: Iterable[str]) -> AxiomReport:
    declared = tuple(sorted(set(axioms)))
    forbidden = tuple(name for name in declared if name not in ALLOWED_AXIOMS)
    findings = tuple(
        Diagnostic(
            "TM5100",
            f"axiom {name!r} is not in the allowlist",
            hint=f"allowed: {sorted(ALLOWED_AXIOMS)}",
        )
        for name in forbidden
    )
    return AxiomReport(ok=not forbidden, axioms=declared, forbidden=forbidden, findings=findings)


def audit_lean_source(source: str, filename: str = "<lean>") -> AxiomReport:
    findings: list[Diagnostic] = []
    for pattern, code, message in FORBIDDEN_PATTERNS:
        for match in pattern.finditer(source):
            line = source.count("\n", 0, match.start()) + 1
            column = match.start() - source.rfind("\n", 0, match.start())
            findings.append(Diagnostic(code, message, Location(filename, line, column)))
    findings.sort(key=lambda finding: (finding.location.line, finding.location.column, finding.code))
    return AxiomReport(
        ok=not findings,
        axioms=(),
        forbidden=(),
        findings=tuple(findings),
    )
