# src/testme: law

*Community 3 | 3 files | cohesion 1.00*

## Definition

This community groups 3 file(s) rooted at `src/testme` with dominant language py (cohesion 1.00). Central symbols: `Law`, `decorate`, `law`, `sample_law`, `test_metadata`, `test_skips_without_verify`, `test_verify_mode_without_toolchain_skips`, `to_api`. Core file: `src/testme/law.py` (5 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/testme/__init__.py` | py | testing | 0 | no |
| `src/testme/law.py` | py | testing | 5 | no |
| `tests/test_plugin.py` | py | testing | 4 | no |

## Key Symbols

- `Law` (class, `src/testme/law.py:17`) `class Law`
- `to_api` (method, `src/testme/law.py:24`) `def to_api(self)`
- `law` (function, `src/testme/law.py:33`) `def law()`
- `decorate` (function, `src/testme/law.py:34`) `def decorate(fn)`
- `wrapper` (function, `src/testme/law.py:44`) `def wrapper()`
- `sample_law` (function, `tests/test_plugin.py:7`) `def sample_law(x)`
- `test_metadata` (function, `tests/test_plugin.py:11`) `def test_metadata()`
- `test_skips_without_verify` (function, `tests/test_plugin.py:19`) `def test_skips_without_verify(monkeypatch)`
- `test_verify_mode_without_toolchain_skips` (function, `tests/test_plugin.py:25`) `def test_verify_mode_without_toolchain_skips(monkeypatch)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 2
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme/grounding) and community 3 (src/testme: law).
- [INFERRED] shares_context community 1 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: cli) and community 3 (src/testme: law).
- [INFERRED] shares_context community 2 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/mcp) and community 3 (src/testme: law).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 3 (src/testme: law) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `src/testme/__init__.py`)? What purpose do they serve?
- What would break if the most connected file in src/testme: law changed?
- Should src/testme: law be split, given cohesion 1.00?

## Sources

- `src/testme/__init__.py`
- `src/testme/law.py`
- `tests/test_plugin.py`
