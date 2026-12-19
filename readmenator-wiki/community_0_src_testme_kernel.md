# src/testme: kernel

*Community 0 | 15 files | cohesion 0.82*

## Definition

This community groups 15 file(s) rooted at `tests` with dominant language py (cohesion 0.82). Central symbols: `DeclarationReport`, `KernelResult`, `_Run`, `_audit`, `_exhausted`, `_limits`, `_normalize_name`, `_parse_errors`. Core file: `src/testme/kernel.py` (22 symbols). Documented purpose: Run generated Lean through the kernel and audit the axioms it used.  The generated file is elaborated by the pinned Lean toolchain of the `Lean/` project (`lake.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/testme/kernel.py` | py | testing | 22 | yes |
| `tests/test_comprehensions.py` | py | testing | 3 | yes |
| `tests/test_examples.py` | py | testing | 6 | yes |
| `tests/test_exceptions.py` | py | testing | 7 | yes |
| `tests/test_floats.py` | py | testing | 10 | yes |
| `tests/test_grounding.py` | py | testing | 10 | no |
| `tests/test_items.py` | py | testing | 10 | yes |
| `tests/test_json.py` | py | testing | 14 | yes |
| `tests/test_kernel.py` | py | testing | 18 | yes |
| `tests/test_loops.py` | py | testing | 22 | yes |
| `tests/test_nested.py` | py | testing | 2 | yes |
| `tests/test_objects.py` | py | testing | 8 | yes |
| `tests/test_redteam.py` | py | testing | 15 | yes |
| `tests/test_resolve.py` | py | testing | 16 | yes |
| `tests/test_strings.py` | py | testing | 5 | yes |

## Key Symbols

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
- `parse_axiom_reports` (function, `src/testme/kernel.py:390`) `def parse_axiom_reports(output)`
- `declared_theorems` (function, `src/testme/kernel.py:403`) `def declared_theorems(source)` - Theorem and lemma names of a Lean source, qualified by their namespace.
- `DeclarationReport` (class, `src/testme/kernel.py:433`) `class DeclarationReport`
- `to_json` (method, `src/testme/kernel.py:441`) `def to_json(self)`
- `audit_declarations` (function, `src/testme/kernel.py:453`) `def audit_declarations(source)` - Audit the axioms of every theorem by asking the kernel, not a regex.
- `test_multi_generator_list_comp_verifies` (function, `tests/test_comprehensions.py:20`) `def test_multi_generator_list_comp_verifies()`
- `test_dict_comp_verifies` (function, `tests/test_comprehensions.py:28`) `def test_dict_comp_verifies()`
- `test_set_comp_verifies` (function, `tests/test_comprehensions.py:36`) `def test_set_comp_verifies()`
- `test_suma_append_verifies` (function, `tests/test_examples.py:37`) `def test_suma_append_verifies()`
- `test_sum_empty_verifies` (function, `tests/test_examples.py:44`) `def test_sum_empty_verifies()`
- `test_buggy_suma_fails_the_law_without_weakening_it` (function, `tests/test_examples.py:51`) `def test_buggy_suma_fails_the_law_without_weakening_it(tmp_path)`
- `test_total_loop_verifies` (function, `tests/test_examples.py:59`) `def test_total_loop_verifies()`
- `test_sum_all_dynamic_loop_verifies` (function, `tests/test_examples.py:70`) `def test_sum_all_dynamic_loop_verifies()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 18
- Cross-boundary resolved imports (EXTRACTED): 6

## Connections

- [EXTRACTED] depends_on community 1 <-> 0 (strength 0.9): Extracted import edge crosses communities: src/testme/api.py imports src/testme/kernel.py.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_comprehensions.py in 5 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_examples.py in 5 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_exceptions.py in 5 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_floats.py in 5 hops.
- [INFERRED] shares_context community 0 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme: kernel) and community 3 (src/testme: law).
- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme: kernel) and community 4 (orphans).

## Risks

- [taint high] `scripts/release_gate.py` -> `src/testme/kernel.py` via `subprocess` (4 hops)
- [taint high] `src/testme/api.py` -> `src/testme/kernel.py` via `subprocess` (1 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/kernel.py` via `subprocess` (0 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/api.py` via `subprocess` (1 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/badge.py` via `subprocess` (2 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/kernel.py` via `subprocess` (2 hops)
- [taint high] `src/testme/mine/__init__.py` -> `src/testme/kernel.py` via `subprocess` (2 hops)
- [cycle] `src/testme/api.py` -> `src/testme/kernel.py` -> `src/testme/api.py`
- [layer strict] `src/testme/kernel.py` (testing) -> `src/testme/api.py` (presentation)

## Open Questions

- Why do 1 file(s) lack file-level docs (e.g. `tests/test_grounding.py`)? What purpose do they serve?
- Can the cycle `src/testme/api.py` -> `src/testme/kernel.py` be broken with an interface?
- Is the dangerous import `subprocess` in `src/testme/kernel.py` still required, or can it be isolated?
- What would break if the most connected file in src/testme: kernel changed?
- Should src/testme: kernel be split, given cohesion 0.82?

## Sources

- `src/testme/kernel.py`
- `tests/test_comprehensions.py`
- `tests/test_examples.py`
- `tests/test_exceptions.py`
- `tests/test_floats.py`
- `tests/test_grounding.py`
- `tests/test_items.py`
- `tests/test_json.py`
- `tests/test_kernel.py`
- `tests/test_loops.py`
- `tests/test_nested.py`
- `tests/test_objects.py`
- `tests/test_redteam.py`
- `tests/test_resolve.py`
- `tests/test_strings.py`
