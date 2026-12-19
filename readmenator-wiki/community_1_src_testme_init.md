# src/testme: __init__

*Community 1 | 14 files | cohesion 0.76*

## Definition

This community groups 14 file(s) rooted at `tests` with dominant language py (cohesion 0.76). Central symbols: `AxiomReport`, `Candidate`, `Diagnostic`, `EmitResult`, `GroundingReport`, `Law`, `LeanEvaluator`, `Location`. Core file: `src/testme/cfront/__init__.py` (46 symbols). Documented purpose: The C front end: a pure subset of C into the same TIR as Python.  The subset is closed and explicit. It takes scalar parameters (`int`, `long long`, `double` as.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `examples/code_mode.py` | py | utility | 0 | no |
| `src/testme/api.py` | py | presentation | 42 | no |
| `src/testme/audit/__init__.py` | py | testing | 5 | no |
| `src/testme/badge.py` | py | testing | 4 | no |
| `src/testme/cfront/__init__.py` | py | testing | 46 | yes |
| `src/testme/emit/__init__.py` | py | testing | 43 | yes |
| `src/testme/grounding/__init__.py` | py | testing | 14 | no |
| `src/testme/mine/__init__.py` | py | testing | 13 | yes |
| `src/testme/propose/__init__.py` | py | testing | 13 | yes |
| `src/testme/tir/__init__.py` | py | testing | 36 | no |
| `tests/test_badge.py` | py | testing | 6 | no |
| `tests/test_cfront.py` | py | testing | 11 | yes |
| `tests/test_cfront_oracle.py` | py | testing | 14 | yes |
| `tests/test_emit.py` | py | testing | 7 | yes |

## Key Symbols

- `TestmeError` (class, `src/testme/api.py:41`) `class TestmeError(Exception)`
- `__init__` (method, `src/testme/api.py:42`) `def __init__(self, code, message, hint)`
- `to_json` (method, `src/testme/api.py:48`) `def to_json(self)`
- `Location` (class, `src/testme/api.py:56`) `class Location`
- `to_json` (method, `src/testme/api.py:61`) `def to_json(self)`
- `Diagnostic` (class, `src/testme/api.py:66`) `class Diagnostic`
- `to_json` (method, `src/testme/api.py:72`) `def to_json(self)`
- `Law` (class, `src/testme/api.py:82`) `class Law`
- `to_json` (method, `src/testme/api.py:90`) `def to_json(self)`
- `AxiomReport` (class, `src/testme/api.py:101`) `class AxiomReport`
- `to_json` (method, `src/testme/api.py:107`) `def to_json(self)`
- `GroundingReport` (class, `src/testme/api.py:117`) `class GroundingReport`
- `to_json` (method, `src/testme/api.py:126`) `def to_json(self)`
- `TranslationResult` (class, `src/testme/api.py:139`) `class TranslationResult`
- `to_json` (method, `src/testme/api.py:146`) `def to_json(self)`
- `VerifyResult` (class, `src/testme/api.py:157`) `class VerifyResult`
- `to_json` (method, `src/testme/api.py:164`) `def to_json(self)`
- `format` (method, `src/testme/api.py:173`) `def format(self)`
- `lean_toolchain` (function, `src/testme/api.py:180`) `def lean_toolchain()`
- `find` (function, `src/testme/api.py:181`) `def find(name)`
- `project_dir` (function, `src/testme/api.py:188`) `def project_dir()`
- `translate` (function, `src/testme/api.py:218`) `def translate(source, module)`
- `translate_c` (function, `src/testme/api.py:235`) `def translate_c(source, module)` - Parse pure C source into the same TIR as Python, or reject it.
- `_law_roots` (function, `src/testme/api.py:252`) `def _law_roots(law)`
- `_law_closure` (function, `src/testme/api.py:265`) `def _law_closure(text, law, origin)` - Keep only the functions the law reaches; None when it needs none.
- `verify` (function, `src/testme/api.py:360`) `def verify(law)`
- `check_axioms` (function, `src/testme/api.py:488`) `def check_axioms(lean_src, filename)`
- `propose` (function, `src/testme/api.py:494`) `def propose(path)` - Propose `@law` decorators as a diff; never silently rewrites a test body.
- `mine` (function, `src/testme/api.py:501`) `def mine(target)` - Mine a ReadMenator graph (or a directory through the CLI) into law candidates.
- `kernel_axioms` (function, `src/testme/api.py:508`) `def kernel_axioms(lean_src)` - Audit the axioms of every theorem with the kernel, per declaration.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 13
- Cross-boundary resolved imports (EXTRACTED): 7

## Connections

- [EXTRACTED] depends_on community 1 <-> 0 (strength 0.9): Extracted import edge crosses communities: src/testme/api.py imports src/testme/kernel.py.
- [EXTRACTED] depends_on community 2 <-> 1 (strength 0.9): Extracted import edge crosses communities: src/testme/sandbox.py imports src/testme/api.py.
- [INFERRED] bridges community 2 <-> 1 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_badge.py in 5 hops.
- [INFERRED] shares_context community 1 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: __init__) and community 3 (src/testme: law).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: __init__) and community 4 (orphans).

## Risks

- [taint high] `scripts/release_gate.py` -> `src/testme/api.py` via `subprocess` (3 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/badge.py` via `subprocess` (4 hops)
- [taint high] `src/testme/api.py` -> `src/testme/api.py` via `subprocess` (0 hops)
- [taint high] `src/testme/api.py` -> `src/testme/badge.py` via `subprocess` (1 hops)
- [taint high] `src/testme/api.py` -> `src/testme/kernel.py` via `subprocess` (1 hops)
- [taint high] `src/testme/api.py` -> `src/testme/api.py` via `subprocess` (2 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/api.py` via `subprocess` (1 hops)
- [taint high] `src/testme/kernel.py` -> `src/testme/badge.py` via `subprocess` (2 hops)
- [taint high] `src/testme/mine/__init__.py` -> `src/testme/mine/__init__.py` via `subprocess` (0 hops)
- [taint high] `src/testme/mine/__init__.py` -> `src/testme/api.py` via `subprocess` (1 hops)
- [taint high] `src/testme/mine/__init__.py` -> `src/testme/badge.py` via `subprocess` (2 hops)
- [taint high] `src/testme/mine/__init__.py` -> `src/testme/kernel.py` via `subprocess` (2 hops)
- [cycle] `src/testme/api.py` -> `src/testme/kernel.py` -> `src/testme/api.py`
- [layer strict] `src/testme/audit/__init__.py` (testing) -> `src/testme/api.py` (presentation)
- [layer strict] `src/testme/cfront/__init__.py` (testing) -> `src/testme/api.py` (presentation)

## Open Questions

- Why do 7 file(s) lack file-level docs (e.g. `examples/code_mode.py`)? What purpose do they serve?
- Can the cycle `src/testme/api.py` -> `src/testme/kernel.py` be broken with an interface?
- Is the dangerous import `subprocess` in `src/testme/api.py` still required, or can it be isolated?
- What would break if the most connected file in src/testme: __init__ changed?
- Should src/testme: __init__ be split, given cohesion 0.76?

## Sources

- `examples/code_mode.py`
- `src/testme/api.py`
- `src/testme/audit/__init__.py`
- `src/testme/badge.py`
- `src/testme/cfront/__init__.py`
- `src/testme/emit/__init__.py`
- `src/testme/grounding/__init__.py`
- `src/testme/mine/__init__.py`
- `src/testme/propose/__init__.py`
- `src/testme/tir/__init__.py`
- `tests/test_badge.py`
- `tests/test_cfront.py`
- `tests/test_cfront_oracle.py`
- `tests/test_emit.py`
