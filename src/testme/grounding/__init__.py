from __future__ import annotations

import builtins
import operator
import random
import re
from dataclasses import dataclass
from typing import Any, Callable, ClassVar, Iterable

from testme.api import Diagnostic

GROUNDING_TIMEOUT_S = 120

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


def _len_values(rng: random.Random, n: int) -> list[Any]:
    cases: list[Any] = [[], [0], [1, 2, 3], {}, {"a": 1}, {0: 0, 1: 1, 2: 2},
                        {"x": [1], "y": {"z": 0}}]
    while len(cases) < n:
        if rng.random() < 0.5:
            cases.append([rng.randint(-(10**6), 10**6) for _ in range(rng.choice([0, 1, 3, 5]))])
        else:
            cases.append({i: rng.randint(-(10**6), 10**6)
                          for i in range(rng.choice([0, 1, 2, 5]))})
    return cases[:n]


def _ints(rng: random.Random, n: int) -> list[int]:
    cases = [0, 1, -1, 2**70, -(2**70)]
    while len(cases) < n:
        cases.append(rng.randint(-(10**9), 10**9))
    return cases[:n]


def _scalars(rng: random.Random, n: int) -> list[Any]:
    cases: list[Any] = [0, 1, -1, True, False, None, "", "a", "abc", "-5", "True"]
    alphabet = "abcXYZ019 _-<>:{}[]'\"\\\n\t"
    while len(cases) < n:
        kind = rng.choice(["int", "str", "bool", "none"])
        if kind == "int":
            cases.append(rng.randint(-(10**6), 10**6))
        elif kind == "str":
            cases.append("".join(rng.choice(alphabet) for _ in range(rng.choice([0, 1, 2, 5, 8]))))
        elif kind == "bool":
            cases.append(rng.random() < 0.5)
        else:
            cases.append(None)
    return cases[:n]


GENERATORS: dict[str, Callable[[random.Random, int], list[Any]]] = {
    "abs": _ints,
    "all": _int_lists,
    "any": _int_lists,
    "bool": _int_lists,
    "len": _len_values,
    "list": _int_lists,
    "max": _int_lists,
    "min": _int_lists,
    "neg": _ints,
    "reversed": _int_lists,
    "sorted": _int_lists,
    "str": _scalars,
    "sum": _int_lists,
    "tuple": _int_lists,
}

PYTHON_MODELS: dict[str, Callable[[Any], Any]] = {
    "neg": operator.neg,
    "reversed": lambda xs: list(reversed(xs)),
}


def _char(c: str) -> str:
    if c == "'":
        return "'\\''"
    if c == "\\":
        return "'\\\\'"
    if c == "\n":
        return "'\\n'"
    return f"'{c}'"


def _encode(value: Any) -> str:
    if value is None:
        return "Value.none"
    if isinstance(value, bool):
        return f"Value.bool {'true' if value else 'false'}"
    if isinstance(value, int):
        return f"Value.int ({value})" if value < 0 else f"Value.int {value}"
    if isinstance(value, str):
        return f"Value.str [{', '.join(_char(c) for c in value)}]"
    if isinstance(value, list):
        return f"Value.list [{', '.join(_encode(item) for item in value)}]"
    if isinstance(value, tuple):
        return f"Value.tuple [{', '.join(_encode(item) for item in value)}]"
    if isinstance(value, dict):
        flat = []
        for key, item in value.items():
            flat.extend((_encode(key), _encode(item)))
        return f"Value.dict [{', '.join(flat)}]"
    raise TypeError(f"cannot encode {type(value).__name__}")


def _eval_source(lean: str, inputs: list[Any]) -> str:
    lines = ["import Testme", "", "open Testme", ""]
    for index, value in enumerate(inputs):
        lines.append(f'#eval IO.print ("{index}:" ++ Value.pyRepr ({lean} ({_encode(value)})))')
    return "\n".join(lines) + "\n"


_RESULT_LINE = re.compile(r"^(?P<index>\d+):(?P<value>.*)$")


@dataclass(frozen=True)
class LeanEvaluator:
    lean: str
    batch: ClassVar[bool] = True

    def __call__(self, inputs: list[Any]) -> tuple[dict[str, Any], ...]:
        from testme.kernel import _run_lean

        values = list(inputs)
        run = _run_lean(_eval_source(self.lean, values), GROUNDING_TIMEOUT_S)
        if run.status != "ran" or run.returncode != 0:
            message = (run.output.strip() or run.status)[:500]
            return tuple(
                {"ok": False, "error": "LeanError", "message": message} for _ in values
            )
        rendered: dict[int, str] = {}
        for line in run.output.splitlines():
            match = _RESULT_LINE.match(line.strip())
            if match is not None:
                rendered[int(match.group("index"))] = match.group("value")
        return tuple(
            {"ok": True, "value": rendered[index]}
            if index in rendered
            else {"ok": False, "error": "MissingResult", "message": "no #eval output"}
            for index in range(len(values))
        )


LEAN_EVALUATORS.update(
    {
        "abs": LeanEvaluator("Value.abs"),
        "all": LeanEvaluator("Value.all"),
        "any": LeanEvaluator("Value.any"),
        "bool": LeanEvaluator("Value.toBool"),
        "len": LeanEvaluator("Value.len"),
        "list": LeanEvaluator("Value.toList"),
        "neg": LeanEvaluator("Value.neg"),
        "reversed": LeanEvaluator("Value.reversed"),
        "str": LeanEvaluator("Value.strOf"),
        "sum": LeanEvaluator("Value.sum"),
        "tuple": LeanEvaluator("Value.toTuple"),
    }
)


def ground_builtin(
    builtin: str,
    *,
    n: int = 1000,
    seed: int = 0,
    lean_evaluator: Callable[[Any], Any] | None = None,
) -> GroundingReport:
    generator = GENERATORS.get(builtin)
    python_model = PYTHON_MODELS.get(builtin) or getattr(builtins, builtin, None)
    if generator is None or python_model is None:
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
    if getattr(lean_evaluator, "batch", False):
        right = tuple(lean_evaluator(inputs))
    else:
        right = tuple(capture(lean_evaluator, value) for value in inputs)
    left = tuple(capture(python_model, value) for value in inputs)
    divergences = tuple(
        {"index": index, "input": repr(value), "left": l, "right": r}
        for index, (value, l, r) in enumerate(zip(inputs, left, right, strict=True))
        if l != r
    )
    return GroundingReport(
        ok=not divergences,
        builtin=builtin,
        status="ok" if not divergences else "diverged",
        checked=len(inputs),
        seed=seed,
        divergences=divergences,
        diagnostics=(),
    )
