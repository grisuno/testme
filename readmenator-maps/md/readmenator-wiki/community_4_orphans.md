# orphans

*Community 4 | 9 files | cohesion 0.00*

## Definition

This community groups 9 file(s) rooted at `tests` with dominant language py (cohesion 0.00). Central symbols: `_lake`, `pytest_addoption`, `pytest_collection_modifyitems`, `pytest_configure`, `pytest_unconfigure`, `suma`, `test_allowed_axioms`, `test_cache_key_changes_with_proof`. Core file: `tests/test_api.py` (14 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `conftest.py` | py | testing | 0 | no |
| `examples/suma.py` | py | utility | 2 | no |
| `src/testme/mcp/__init__.py` | py | testing | 0 | no |
| `src/testme/plugin.py` | py | testing | 4 | no |
| `tests/test_api.py` | py | testing | 14 | no |
| `tests/test_audit.py` | py | testing | 4 | no |
| `tests/test_determinism.py` | py | testing | 5 | no |
| `tests/test_grounding.py` | py | testing | 4 | no |
| `tests/test_lean_build.py` | py | testing | 2 | no |

## Key Symbols

- `suma` (function, `examples/suma.py:4`) `def suma(xs)`
- `test_suma_append` (function, `examples/suma.py:12`) `def test_suma_append(l, r)`
- `pytest_addoption` (function, `src/testme/plugin.py:10`) `def pytest_addoption(parser)`
- `pytest_configure` (function, `src/testme/plugin.py:26`) `def pytest_configure(config)`
- `pytest_unconfigure` (function, `src/testme/plugin.py:32`) `def pytest_unconfigure(config)`
- `pytest_collection_modifyitems` (function, `src/testme/plugin.py:37`) `def pytest_collection_modifyitems(config, items)`
- `test_translate_pure_function` (function, `tests/test_api.py:5`) `def test_translate_pure_function()`
- `test_translate_from_path` (function, `tests/test_api.py:14`) `def test_translate_from_path(tmp_path)`
- `test_reject_impure_builtin` (function, `tests/test_api.py:22`) `def test_reject_impure_builtin()`
- `test_reject_foreign_import` (function, `tests/test_api.py:29`) `def test_reject_foreign_import()`
- `test_reject_mutation` (function, `tests/test_api.py:35`) `def test_reject_mutation()`
- `test_reject_class` (function, `tests/test_api.py:41`) `def test_reject_class()`
- `test_reject_syntax_error` (function, `tests/test_api.py:46`) `def test_reject_syntax_error()`
- `test_reject_unknown_callable` (function, `tests/test_api.py:52`) `def test_reject_unknown_callable()`
- `test_verify_is_structured_and_deterministic` (function, `tests/test_api.py:58`) `def test_verify_is_structured_and_deterministic()`
- `test_receipt_shape_matches_schema_contract` (function, `tests/test_api.py:69`) `def test_receipt_shape_matches_schema_contract()`
- `test_verify_reports_missing_proof` (function, `tests/test_api.py:85`) `def test_verify_reports_missing_proof()`
- `test_check_axioms` (function, `tests/test_api.py:90`) `def test_check_axioms()`
- `test_cache_stats` (function, `tests/test_api.py:95`) `def test_cache_stats(tmp_path, monkeypatch)`
- `test_help_topics` (function, `tests/test_api.py:104`) `def test_help_topics()`
- `test_allowed_axioms` (function, `tests/test_audit.py:4`) `def test_allowed_axioms()`
- `test_forbidden_axiom` (function, `tests/test_audit.py:10`) `def test_forbidden_axiom()`
- `test_lean_source_patterns` (function, `tests/test_audit.py:17`) `def test_lean_source_patterns()`
- `test_lean_source_clean` (function, `tests/test_audit.py:25`) `def test_lean_source_clean()`
- `test_canonical_json_sorts_keys_and_normalizes_unicode` (function, `tests/test_determinism.py:4`) `def test_canonical_json_sorts_keys_and_normalizes_unicode()`
- `test_canonical_json_rejects_nan` (function, `tests/test_determinism.py:8`) `def test_canonical_json_rejects_nan()`
- `test_cache_key_is_stable` (function, `tests/test_determinism.py:15`) `def test_cache_key_is_stable()`
- `test_cache_key_changes_with_proof` (function, `tests/test_determinism.py:26`) `def test_cache_key_changes_with_proof()`
- `test_sha256_file` (function, `tests/test_determinism.py:36`) `def test_sha256_file(tmp_path)`
- `test_differential_detects_divergence` (function, `tests/test_grounding.py:4`) `def test_differential_detects_divergence()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 0
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme/grounding) and community 4 (orphans).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: cli) and community 4 (orphans).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/mcp) and community 4 (orphans).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 3 (src/testme: law) and community 4 (orphans).

## Risks

- [taint high] `tests/test_lean_build.py` -> `tests/test_lean_build.py` via `subprocess` (0 hops)

## Open Questions

- Why do 9 file(s) lack file-level docs (e.g. `conftest.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `tests/test_lean_build.py` still required, or can it be isolated?
- What would break if the most connected file in orphans changed?
- Should orphans be split, given cohesion 0.00?

## Sources

- `conftest.py`
- `examples/suma.py`
- `src/testme/mcp/__init__.py`
- `src/testme/plugin.py`
- `tests/test_api.py`
- `tests/test_audit.py`
- `tests/test_determinism.py`
- `tests/test_grounding.py`
- `tests/test_lean_build.py`
