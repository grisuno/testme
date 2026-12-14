# src/testme/grounding

*Community 2 | 7 files | cohesion 0.67*

## Definition

This community groups 7 file(s) rooted at `tests` with dominant language py (cohesion 0.67). Central symbols: `DeclarationReport`, `GroundingReport`, `KernelResult`, `LeanEvaluator`, `_Run`, `__call__`, `_audit`, `_char`. Core file: `src/testme/kernel.py` (22 symbols). Documented purpose: Run generated Lean through the kernel and audit the axioms it used.  The generated file is elaborated by the pinned Lean toolchain of the `Lean/` project (`lake.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/testme/grounding/__init__.py` | py | testing | 13 | no |
| `src/testme/kernel.py` | py | testing | 22 | yes |
| `tests/test_cfront_oracle.py` | py | testing | 14 | yes |
| `tests/test_examples.py` | py | testing | 6 | yes |
| `tests/test_grounding.py` | py | testing | 10 | no |
| `tests/test_kernel.py` | py | testing | 18 | yes |
| `tests/test_redteam.py` | py | testing | 15 | yes |

## Key Symbols

- `GroundingReport` (class, `src/testme/grounding/__init__.py:18`) `class GroundingReport`
- `to_json` (method, `src/testme/grounding/__init__.py:27`) `def to_json(self)`
- `capture` (function, `src/testme/grounding/__init__.py:39`) `def capture(fn, value)`
- `differential` (function, `src/testme/grounding/__init__.py:46`) `def differential(left, right, inputs)`
- `_int_lists` (function, `src/testme/grounding/__init__.py:62`) `def _int_lists(rng, n)`
- `_len_values` (function, `src/testme/grounding/__init__.py:70`) `def _len_values(rng, n)`
- `_ints` (function, `src/testme/grounding/__init__.py:82`) `def _ints(rng, n)`
- `_char` (function, `src/testme/grounding/__init__.py:111`) `def _char(c)`
- `_encode` (function, `src/testme/grounding/__init__.py:121`) `def _encode(value)`
- `_eval_source` (function, `src/testme/grounding/__init__.py:142`) `def _eval_source(lean, inputs)`
- `LeanEvaluator` (class, `src/testme/grounding/__init__.py:153`) `class LeanEvaluator`
- `__call__` (method, `src/testme/grounding/__init__.py:157`) `def __call__(self, inputs)`
- `ground_builtin` (function, `src/testme/grounding/__init__.py:196`) `def ground_builtin(builtin)`
- `KernelResult` (class, `src/testme/kernel.py:48`) `class KernelResult`
- `to_json` (method, `src/testme/kernel.py:56`) `def to_json(self)`
- `exit_code` (function, `src/testme/kernel.py:66`) `def exit_code(status)`
- `find_lake` (function, `src/testme/kernel.py:70`) `def find_lake()`
- `lean_project_dir` (function, `src/testme/kernel.py:78`) `def lean_project_dir(start)`
- `parse_axioms` (function, `src/testme/kernel.py:92`) `def parse_axioms(output)`
- `_with_strict_options` (function, `src/testme/kernel.py:104`) `def _with_strict_options(source)`
- `_parse_errors` (function, `src/testme/kernel.py:113`) `def _parse_errors(output, filename)`
- `_limits` (function, `src/testme/kernel.py:131`) `def _limits(cpu_s)`
- `apply` (function, `src/testme/kernel.py:132`) `def apply()`
- `_Run` (class, `src/testme/kernel.py:141`) `class _Run`
- `_run_lean` (function, `src/testme/kernel.py:147`) `def _run_lean(payload, timeout_s)`
- `_toolchain_missing` (function, `src/testme/kernel.py:186`) `def _toolchain_missing()`
- `_exhausted` (function, `src/testme/kernel.py:203`) `def _exhausted(run, timeout_s)`
- `_audit` (function, `src/testme/kernel.py:220`) `def _audit(theorem, output)`
- `check_source` (function, `src/testme/kernel.py:257`) `def check_source(source)` - Elaborate `source` and, when `theorem` is given, audit its axioms.
- `_normalize_name` (function, `src/testme/kernel.py:386`) `def _normalize_name(name)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 10
- Cross-boundary resolved imports (EXTRACTED): 6

## Connections

- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: src/testme/api.py imports src/testme/kernel.py.
- [INFERRED] bridges community 1 <-> 2 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_examples.py in 5 hops.
- [INFERRED] bridges community 1 <-> 2 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_grounding.py in 5 hops.
- [INFERRED] bridges community 1 <-> 2 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_kernel.py in 5 hops.
- [INFERRED] bridges community 1 <-> 2 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_redteam.py in 5 hops.
- [INFERRED] shares_context community 2 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/grounding) and community 3 (src/testme: law).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/grounding) and community 4 (orphans).

## Risks

- [taint high] `src/testme/api.py` -> `src/testme/kernel.py` via `subprocess` (1 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/kernel.py` via `subprocess` (0 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/api.py` via `subprocess` (1 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/kernel.py` via `subprocess` (2 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/badge.py` via `subprocess` (2 hops)
- [taint high] `src/testme/mine/__init__.py` -> `src/testme/kernel.py` via `subprocess` (2 hops)
- [taint high] `src/testme/sandbox.py` -> `src/testme/kernel.py` via `subprocess` (2 hops)
- [taint high] `tests/test_cfront_oracle.py` -> `tests/test_cfront_oracle.py` via `subprocess` (0 hops)
- [taint high] `tests/test_cfront_oracle.py` -> `src/testme/kernel.py` via `subprocess` (1 hops)
- [taint high] `tests/test_cfront_oracle.py` -> `src/testme/api.py` via `subprocess` (1 hops)
- [taint high] `tests/test_cfront_oracle.py` -> `src/testme/badge.py` via `subprocess` (2 hops)
- [cycle] `src/testme/api.py` -> `src/testme/kernel.py` -> `src/testme/api.py`
- [layer strict] `src/testme/grounding/__init__.py` (testing) -> `src/testme/api.py` (presentation)
- [layer strict] `src/testme/kernel.py` (testing) -> `src/testme/api.py` (presentation)
- [layer strict] `tests/test_cfront_oracle.py` (testing) -> `src/testme/api.py` (presentation)

## Open Questions

- Why do 2 file(s) lack file-level docs (e.g. `src/testme/grounding/__init__.py`)? What purpose do they serve?
- Can the cycle `src/testme/api.py` -> `src/testme/kernel.py` be broken with an interface?
- Is the dangerous import `subprocess` in `src/testme/kernel.py` still required, or can it be isolated?
- What would break if the most connected file in src/testme/grounding changed?
- Should src/testme/grounding be split, given cohesion 0.67?

## Sources

- `src/testme/grounding/__init__.py`
- `src/testme/kernel.py`
- `tests/test_cfront_oracle.py`
- `tests/test_examples.py`
- `tests/test_grounding.py`
- `tests/test_kernel.py`
- `tests/test_redteam.py`
