# Subsystem: tests

## tests/test_api.py
- Layer: testing
- Language: py
- Symbols:
  - `test_translate_pure_function` (function, line 5) `def test_translate_pure_function()`
  - `test_translate_from_path` (function, line 14) `def test_translate_from_path(tmp_path)`
  - `test_reject_impure_builtin` (function, line 22) `def test_reject_impure_builtin()`
  - `test_reject_foreign_import` (function, line 29) `def test_reject_foreign_import()`
  - `test_reject_mutation` (function, line 35) `def test_reject_mutation()`
  - `test_reject_class` (function, line 41) `def test_reject_class()`
  - `test_reject_syntax_error` (function, line 46) `def test_reject_syntax_error()`
  - `test_reject_unknown_callable` (function, line 52) `def test_reject_unknown_callable()`
  - `test_verify_is_structured_and_deterministic` (function, line 58) `def test_verify_is_structured_and_deterministic()`
  - `test_receipt_shape_matches_schema_contract` (function, line 69) `def test_receipt_shape_matches_schema_contract()`
  - `test_verify_reports_missing_proof` (function, line 85) `def test_verify_reports_missing_proof()`
  - `test_check_axioms` (function, line 90) `def test_check_axioms()`
  - `test_cache_stats` (function, line 95) `def test_cache_stats(tmp_path, monkeypatch)`
  - `test_help_topics` (function, line 104) `def test_help_topics()`

## tests/test_audit.py
- Layer: testing
- Language: py
- Symbols:
  - `test_allowed_axioms` (function, line 4) `def test_allowed_axioms()`
  - `test_forbidden_axiom` (function, line 10) `def test_forbidden_axiom()`
  - `test_lean_source_patterns` (function, line 17) `def test_lean_source_patterns()`
  - `test_lean_source_clean` (function, line 25) `def test_lean_source_clean()`

## tests/test_cli.py
- Layer: testing
- Language: py
- Symbols:
  - `test_version` (function, line 6) `def test_version(capsys)`
  - `test_help_topic` (function, line 11) `def test_help_topic(capsys)`
  - `test_translate_ok` (function, line 17) `def test_translate_ok(tmp_path, capsys)`
  - `test_translate_rejected` (function, line 26) `def test_translate_rejected(tmp_path, capsys)`
  - `test_verify_prints_receipt` (function, line 33) `def test_verify_prints_receipt(capsys)`
  - `test_audit_lean` (function, line 40) `def test_audit_lean(tmp_path, capsys)`
  - `test_ground_unknown` (function, line 48) `def test_ground_unknown(capsys)`
  - `test_cache_stats` (function, line 54) `def test_cache_stats(tmp_path, monkeypatch, capsys)`
- Depends on: `src/testme/cli.py`

## tests/test_determinism.py
- Layer: testing
- Language: py
- Symbols:
  - `test_canonical_json_sorts_keys_and_normalizes_unicode` (function, line 4) `def test_canonical_json_sorts_keys_and_normalizes_unicode()`
  - `test_canonical_json_rejects_nan` (function, line 8) `def test_canonical_json_rejects_nan()`
  - `test_cache_key_is_stable` (function, line 15) `def test_cache_key_is_stable()`
  - `test_cache_key_changes_with_proof` (function, line 26) `def test_cache_key_changes_with_proof()`
  - `test_sha256_file` (function, line 36) `def test_sha256_file(tmp_path)`

## tests/test_grounding.py
- Layer: testing
- Language: py
- Symbols:
  - `test_differential_detects_divergence` (function, line 4) `def test_differential_detects_divergence()`
  - `test_ground_without_lean_is_explicit` (function, line 11) `def test_ground_without_lean_is_explicit()`
  - `test_ground_with_reference_model` (function, line 17) `def test_ground_with_reference_model()`
  - `test_ground_unknown_builtin` (function, line 23) `def test_ground_unknown_builtin()`

## tests/test_lean_build.py
- Layer: testing
- Language: py
- Symbols:
  - `_lake` (function, line 10) `def _lake()`
  - `test_lean_library_builds` (function, line 19) `def test_lean_library_builds()`

## tests/test_mcp.py
- Layer: testing
- Language: py
- Symbols:
  - `test_single_run_tool` (function, line 7) `def test_single_run_tool()`
  - `test_run_tool_executes_code_mode` (function, line 13) `def test_run_tool_executes_code_mode()`
  - `test_run_tool_reports_sandbox_violation` (function, line 26) `def test_run_tool_reports_sandbox_violation()`
- Depends on: `src/testme/mcp/server.py`

## tests/test_plugin.py
- Layer: testing
- Language: py
- Symbols:
  - `sample_law` (function, line 7) `def sample_law(x)`
  - `test_metadata` (function, line 11) `def test_metadata()`
  - `test_skips_without_verify` (function, line 19) `def test_skips_without_verify(monkeypatch)`
  - `test_verify_mode_without_toolchain_skips` (function, line 25) `def test_verify_mode_without_toolchain_skips(monkeypatch)`
- Depends on: `src/testme/law.py`

## tests/test_sandbox.py
- Layer: testing
- Language: py
- Symbols:
  - `test_run_emits_canonical_value` (function, line 4) `def test_run_emits_canonical_value()`
  - `test_blocks_open` (function, line 10) `def test_blocks_open()`
  - `test_blocks_foreign_import` (function, line 17) `def test_blocks_foreign_import()`
  - `test_blocks_dunder_access` (function, line 22) `def test_blocks_dunder_access()`
  - `test_user_exception_is_reported` (function, line 27) `def test_user_exception_is_reported()`
  - `test_syntax_error_is_structured` (function, line 34) `def test_syntax_error_is_structured()`
  - `test_timeout_is_bounded` (function, line 40) `def test_timeout_is_bounded()`
- Depends on: `src/testme/sandbox.py`
