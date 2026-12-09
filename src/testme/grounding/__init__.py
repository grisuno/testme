from __future__ import annotations

import builtins
import random
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Sequence

from testme.api import Diagnostic

LEAN_EVALUATORS: dict[str, Callable[[Any], Any]] = {}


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


def capture(fn: Callable[[Any], Any], value: Any) -> dict[str, Any]:
    try:
        return {"ok": True, "value": repr(fn(value))}
    except Exception as exc:
        return {"ok": False, "error": type(exc).__name__, "message": str(exc)}


def differential(
    left: Callable[[Any], Any],
    right: Callable[[Any], Any],
    inputs: Iterable[Any],
) -> tuple[dict[str, Any], ...]:
    divergences: list[dict[str, Any]] = []
    for index, value in enumerate(inputs):
        left_result = capture(left, value)
        right_result = capture(right, value)
        if left_result != right_result:
            divergences.append(
                {"index": index, "input": repr(value), "left": left_result, "right": right_result}
            )
    return tuple(divergences)


def _int_lists(rng: random.Random, n: int) -> list[list[int]]:
    cases: list[list[int]] = [[], [0], [-1], [1, 2, 3], list(range(50))]
    while len(cases) < n:
        size = rng.choice([0, 1, 2, 3, 5, 10, 25])
        cases.append([rng.randint(-(10**6), 10**6) for _ in range(size)])
    return cases[:n]


GENERATORS: dict[str, Callable[[random.Random, int], list[Any]]] = {
    "len": _int_lists,
    "sum": _int_lists,
    "min": _int_lists,
    "max": _int_lists,
    "sorted": _int_lists,
    "reversed": _int_lists,
    "any": _int_lists,
    "all": _int_lists,
}


def ground_builtin(
    builtin: str,
    *,
    n: int = 1000,
    seed: int = 0,
    lean_evaluator: Callable[[Any], Any] | None = None,
) -> GroundingReport:
    generator = GENERATORS.get(builtin)
    if generator is None:
        return GroundingReport(
            ok=False,
            builtin=builtin,
            status="unsupported",
            checked=0,
            seed=seed,
            divergences=(),
            diagnostics=(Diagnostic("TM6001", f"no grounding generator for {builtin!r}"),),
        )
    if lean_evaluator is None:
        return GroundingReport(
            ok=False,
            builtin=builtin,
            status="toolchain_missing",
            checked=0,
            seed=seed,
            divergences=(),
            diagnostics=(
                Diagnostic(
                    "TM3001",
                    "no Lean evaluator registered for differential grounding",
                    hint="build the Lean runtime and register it in testme.grounding.LEAN_EVALUATORS",
                ),
            ),
        )
    rng = random.Random(seed)
    inputs = generator(rng, n)
    divergences = differential(getattr(builtins, builtin), lean_evaluator, inputs)
    return GroundingReport(
        ok=not divergences,
        builtin=builtin,
        status="ok" if not divergences else "diverged",
        checked=len(inputs),
        seed=seed,
        divergences=divergences,
        diagnostics=(),
    )
