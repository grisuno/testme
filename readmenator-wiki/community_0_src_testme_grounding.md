# src/testme/grounding

*Community 0 | 6 files | cohesion 0.83*

## Definition

This community groups 6 file(s) rooted at `src/testme/grounding` with dominant language py (cohesion 0.83). Central symbols: `AxiomReport`, `Diagnostic`, `EmitResult`, `GroundingReport`, `Law`, `Location`, `TestmeError`, `TranslationResult`. Core file: `src/testme/api.py` (35 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `examples/code_mode.py` | py | utility | 0 | no |
| `src/testme/api.py` | py | presentation | 35 | no |
| `src/testme/audit/__init__.py` | py | testing | 4 | no |
| `src/testme/emit/__init__.py` | py | testing | 3 | no |
| `src/testme/grounding/__init__.py` | py | testing | 6 | no |
| `src/testme/tir/__init__.py` | py | testing | 10 | no |

## Key Symbols

- `TestmeError` (class, `src/testme/api.py:35`) `class TestmeError(Exception)`
- `__init__` (method, `src/testme/api.py:36`) `def __init__(self, code, message, hint)`
- `to_json` (method, `src/testme/api.py:42`) `def to_json(self)`
- `Location` (class, `src/testme/api.py:50`) `class Location`
- `to_json` (method, `src/testme/api.py:55`) `def to_json(self)`
- `Diagnostic` (class, `src/testme/api.py:60`) `class Diagnostic`
- `to_json` (method, `src/testme/api.py:66`) `def to_json(self)`
- `Law` (class, `src/testme/api.py:76`) `class Law`
- `to_json` (method, `src/testme/api.py:82`) `def to_json(self)`
- `AxiomReport` (class, `src/testme/api.py:92`) `class AxiomReport`
- `to_json` (method, `src/testme/api.py:98`) `def to_json(self)`
- `GroundingReport` (class, `src/testme/api.py:108`) `class GroundingReport`
- `to_json` (method, `src/testme/api.py:117`) `def to_json(self)`
- `TranslationResult` (class, `src/testme/api.py:130`) `class TranslationResult`
- `to_json` (method, `src/testme/api.py:137`) `def to_json(self)`
- `VerifyResult` (class, `src/testme/api.py:148`) `class VerifyResult`
- `to_json` (method, `src/testme/api.py:155`) `def to_json(self)`
- `format` (method, `src/testme/api.py:164`) `def format(self)`
- `lean_toolchain` (function, `src/testme/api.py:171`) `def lean_toolchain()`
- `find` (function, `src/testme/api.py:172`) `def find(name)`
- `project_dir` (function, `src/testme/api.py:179`) `def project_dir()`
- `translate` (function, `src/testme/api.py:206`) `def translate(source, module)`
- `verify` (function, `src/testme/api.py:223`) `def verify(law)`
- `check_axioms` (function, `src/testme/api.py:307`) `def check_axioms(lean_src, filename)`
- `ground` (function, `src/testme/api.py:313`) `def ground(builtin, n, seed)`
- `_Cache` (class, `src/testme/api.py:319`) `class _Cache`
- `root` (method, `src/testme/api.py:320`) `def root(self)`
- `stats` (method, `src/testme/api.py:323`) `def stats(self)`
- `invalidate` (method, `src/testme/api.py:330`) `def invalidate(self)`
- `key` (method, `src/testme/api.py:339`) `def key(self)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 5
- Cross-boundary resolved imports (EXTRACTED): 1

## Connections

- [EXTRACTED] depends_on community 1 <-> 0 (strength 0.9): Extracted import edge crosses communities: src/testme/sandbox.py imports src/testme/api.py.
- [INFERRED] bridges community 0 <-> 1 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches src/testme/__main__.py in 4 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches src/testme/determinism.py in 4 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches src/testme/mcp/__main__.py in 4 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches tests/test_cli.py in 4 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches tests/test_mcp.py in 4 hops.
- [INFERRED] shares_context community 0 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme/grounding) and community 3 (src/testme: law).
- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme/grounding) and community 4 (orphans).

## Risks

- [taint high] `src/testme/api.py` -> `src/testme/api.py` via `subprocess` (0 hops)
- [taint high] `src/testme/sandbox.py` -> `src/testme/api.py` via `subprocess` (1 hops)
- [layer strict] `src/testme/audit/__init__.py` (testing) -> `src/testme/api.py` (presentation)
- [layer strict] `src/testme/emit/__init__.py` (testing) -> `src/testme/api.py` (presentation)
- [layer strict] `src/testme/grounding/__init__.py` (testing) -> `src/testme/api.py` (presentation)
- [layer strict] `src/testme/sandbox.py` (testing) -> `src/testme/api.py` (presentation)
- [layer strict] `src/testme/tir/__init__.py` (testing) -> `src/testme/api.py` (presentation)

## Open Questions

- Why do 6 file(s) lack file-level docs (e.g. `examples/code_mode.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `src/testme/api.py` still required, or can it be isolated?
- What would break if the most connected file in src/testme/grounding changed?
- Should src/testme/grounding be split, given cohesion 0.83?

## Sources

- `examples/code_mode.py`
- `src/testme/api.py`
- `src/testme/audit/__init__.py`
- `src/testme/emit/__init__.py`
- `src/testme/grounding/__init__.py`
- `src/testme/tir/__init__.py`
