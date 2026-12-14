# orphans

*Community 4 | 12 files | cohesion 0.00*

## Definition

This community groups 12 file(s) rooted at `tests` with dominant language py (cohesion 0.00). Central symbols: `_by_name`, `_graph`, `_lake`, `_verified_law_this_session`, `countdown`, `emit`, `pytest_addoption`, `pytest_collection_modifyitems`. Core file: `tests/test_api.py` (16 symbols). Documented purpose: A2.4 first slice: loops with a literal bound unroll; the rest is rejected..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `conftest.py` | py | testing | 0 | no |
| `examples/suma.py` | py | utility | 3 | no |
| `examples/total.py` | py | utility | 6 | no |
| `src/testme/mcp/__init__.py` | py | testing | 0 | no |
| `src/testme/plugin.py` | py | testing | 7 | no |
| `tests/test_api.py` | py | testing | 16 | no |
| `tests/test_audit.py` | py | testing | 7 | no |
| `tests/test_determinism.py` | py | testing | 5 | no |
| `tests/test_lean_build.py` | py | testing | 2 | no |
| `tests/test_loops.py` | py | testing | 13 | yes |
| `tests/test_mine.py` | py | testing | 10 | yes |
| `tests/test_propose.py` | py | testing | 12 | yes |

## Key Symbols

- `suma` (function, `examples/suma.py:4`) `def suma(xs)`
- `test_suma_append` (function, `examples/suma.py:19`) `def test_suma_append(l, r)`
- `test_sum_empty` (function, `examples/suma.py:24`) `def test_sum_empty()`
- `total` (function, `examples/total.py:4`) `def total()`
- `test_total` (function, `examples/total.py:12`) `def test_total()`
- `sum_all` (function, `examples/total.py:16`) `def sum_all(xs)`
- `test_sum_all` (function, `examples/total.py:28`) `def test_sum_all()`
- `countdown` (function, `examples/total.py:32`) `def countdown(n)`
- `test_countdown` (function, `examples/total.py:43`) `def test_countdown()`
- `pytest_addoption` (function, `src/testme/plugin.py:10`) `def pytest_addoption(parser)`
- `pytest_configure` (function, `src/testme/plugin.py:26`) `def pytest_configure(config)`
- `pytest_unconfigure` (function, `src/testme/plugin.py:32`) `def pytest_unconfigure(config)`
- `pytest_runtest_makereport` (function, `src/testme/plugin.py:38`) `def pytest_runtest_makereport(item, call)`
- `_verified_law_this_session` (function, `src/testme/plugin.py:44`) `def _verified_law_this_session(session)`
- `pytest_sessionfinish` (function, `src/testme/plugin.py:54`) `def pytest_sessionfinish(session, exitstatus)`
- `pytest_collection_modifyitems` (function, `src/testme/plugin.py:66`) `def pytest_collection_modifyitems(config, items)`
- `test_translate_pure_function` (function, `tests/test_api.py:5`) `def test_translate_pure_function()`
- `test_translate_from_path` (function, `tests/test_api.py:14`) `def test_translate_from_path(tmp_path)`
- `test_reject_impure_builtin` (function, `tests/test_api.py:22`) `def test_reject_impure_builtin()`
- `test_reject_foreign_import` (function, `tests/test_api.py:29`) `def test_reject_foreign_import()`
- `test_reject_mutation` (function, `tests/test_api.py:35`) `def test_reject_mutation()`
- `test_reject_class` (function, `tests/test_api.py:41`) `def test_reject_class()`
- `test_reject_syntax_error` (function, `tests/test_api.py:46`) `def test_reject_syntax_error()`
- `test_reject_unknown_callable` (function, `tests/test_api.py:52`) `def test_reject_unknown_callable()`
- `test_verify_accepts_source_text` (function, `tests/test_api.py:58`) `def test_verify_accepts_source_text()`
- `test_verify_is_structured_and_deterministic` (function, `tests/test_api.py:65`) `def test_verify_is_structured_and_deterministic()`
- `test_receipt_shape_matches_schema_contract` (function, `tests/test_api.py:76`) `def test_receipt_shape_matches_schema_contract()`
- `test_verify_reports_missing_proof` (function, `tests/test_api.py:92`) `def test_verify_reports_missing_proof()`
- `test_check_axioms` (function, `tests/test_api.py:97`) `def test_check_axioms()`
- `test_cache_stats` (function, `tests/test_api.py:102`) `def test_cache_stats(tmp_path, monkeypatch)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 0
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme: __init__) and community 4 (orphans).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: cli) and community 4 (orphans).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/grounding) and community 4 (orphans).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 3 (src/testme: law) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 9 file(s) lack file-level docs (e.g. `conftest.py`)? What purpose do they serve?
- What would break if the most connected file in orphans changed?
- Should orphans be split, given cohesion 0.00?

## Sources

- `conftest.py`
- `examples/suma.py`
- `examples/total.py`
- `src/testme/mcp/__init__.py`
- `src/testme/plugin.py`
- `tests/test_api.py`
- `tests/test_audit.py`
- `tests/test_determinism.py`
- `tests/test_lean_build.py`
- `tests/test_loops.py`
- `tests/test_mine.py`
- `tests/test_propose.py`
