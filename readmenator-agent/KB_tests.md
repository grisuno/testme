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
  - `test_verify_accepts_source_text` (function, line 58) `def test_verify_accepts_source_text()`
  - `test_verify_is_structured_and_deterministic` (function, line 65) `def test_verify_is_structured_and_deterministic()`
  - `test_receipt_shape_matches_schema_contract` (function, line 76) `def test_receipt_shape_matches_schema_contract()`
  - `test_verify_reports_missing_proof` (function, line 92) `def test_verify_reports_missing_proof()`
  - `test_check_axioms` (function, line 97) `def test_check_axioms()`
  - `test_cache_stats` (function, line 102) `def test_cache_stats(tmp_path, monkeypatch)`
  - `test_help_topics` (function, line 111) `def test_help_topics()`
  - `test_verify_rejects_vacuous_requires` (function, line 117) `def test_verify_rejects_vacuous_requires()`

## tests/test_audit.py
- Layer: testing
- Language: py
- Symbols:
  - `test_allowed_axioms` (function, line 4) `def test_allowed_axioms()`
  - `test_forbidden_axiom` (function, line 10) `def test_forbidden_axiom()`
  - `test_lean_source_patterns` (function, line 17) `def test_lean_source_patterns()`
  - `test_lean_source_clean` (function, line 25) `def test_lean_source_clean()`
  - `test_proof_may_only_contain_tactics` (function, line 29) `def test_proof_may_only_contain_tactics()`
  - `test_proof_cannot_redeclare_the_goal` (function, line 33) `def test_proof_cannot_redeclare_the_goal()`
  - `test_proof_cannot_smuggle_commands` (function, line 38) `def test_proof_cannot_smuggle_commands()`

## tests/test_badge.py
- Layer: testing
- Language: py
- Symbols:
  - `test_footer_line_is_english_without_emoji` (function, line 11) `def test_footer_line_is_english_without_emoji()`
  - `test_footer_block_is_anchored` (function, line 18) `def test_footer_block_is_anchored()`
  - `test_ensure_footer_appends_when_missing` (function, line 25) `def test_ensure_footer_appends_when_missing(tmp_path)`
  - `test_ensure_footer_is_idempotent` (function, line 34) `def test_ensure_footer_is_idempotent(tmp_path)`
  - `test_ensure_footer_wraps_plain_line` (function, line 41) `def test_ensure_footer_wraps_plain_line(tmp_path)`
  - `test_ensure_footer_missing_readme` (function, line 53) `def test_ensure_footer_missing_readme(tmp_path)`
- Depends on: `src/testme/badge.py`

## tests/test_cfront.py
- Doc: Tests for the C front end and the Lean emitter.
- Layer: testing
- Language: py
- Symbols:
  - `test_c_translation_accepts_the_subset` (function, line 37) `def test_c_translation_accepts_the_subset()`
  - `test_c_translation_rejects_pointers_arithmetic` (function, line 44) `def test_c_translation_rejects_pointers_arithmetic()`
  - `test_c_translation_rejects_structs` (function, line 51) `def test_c_translation_rejects_structs()`
  - `test_c_divisions_are_truncating` (function, line 56) `def test_c_divisions_are_truncating()`
  - `test_python_division_is_floor` (function, line 63) `def test_python_division_is_floor()`
  - `test_clamp_lowers_identically` (function, line 70) `def test_clamp_lowers_identically()`
  - `test_has_at_lowers_identically` (function, line 77) `def test_has_at_lowers_identically()`
  - `test_wide_unsigned_is_typed_and_wrapped` (function, line 84) `def test_wide_unsigned_is_typed_and_wrapped()`
  - `test_emit_rejects_floats` (function, line 92) `def test_emit_rejects_floats()`
  - `test_emit_rejects_loops_for_now` (function, line 100) `def test_emit_rejects_loops_for_now()`
  - `test_prefix_separates_the_two_sides` (function, line 108) `def test_prefix_separates_the_two_sides()`
- Depends on: `src/testme/api.py`

## tests/test_cfront_oracle.py
- Doc: Differential oracle: the Lean model of C must agree with clang's output.  clang is only an...
- Layer: testing
- Language: py
- Symbols:
  - `clang_outputs` (function, line 47) `def clang_outputs(tmp_path, source, name, inputs, cast, fmt)`
  - `lean_outputs` (function, line 65) `def lean_outputs(source, name, inputs)`
  - `test_clamp_matches_clang` (function, line 86) `def test_clamp_matches_clang(tmp_path)`
  - `test_unsigned_char_wraps_like_clang` (function, line 109) `def test_unsigned_char_wraps_like_clang(tmp_path)`
  - `test_signed_char_wraps_like_clang` (function, line 116) `def test_signed_char_wraps_like_clang(tmp_path)`
  - `test_narrow_locals_wrap_like_clang` (function, line 134) `def test_narrow_locals_wrap_like_clang(tmp_path)`
  - `test_unsigned_int_wraps_like_clang` (function, line 150) `def test_unsigned_int_wraps_like_clang(tmp_path)`
  - `test_unsigned_int_locals_wrap_like_clang` (function, line 169) `def test_unsigned_int_locals_wrap_like_clang(tmp_path)`
  - `test_unsigned_long_wraps_like_clang` (function, line 186) `def test_unsigned_long_wraps_like_clang(tmp_path)`
  - `test_uint64_t_wraps_like_clang` (function, line 203) `def test_uint64_t_wraps_like_clang(tmp_path)`
  - `test_mixed_signed_unsigned_comparison_matches_clang` (function, line 221) `def test_mixed_signed_unsigned_comparison_matches_clang(tmp_path)`
  - `test_unsigned_to_signed_conversion_matches_clang` (function, line 238) `def test_unsigned_to_signed_conversion_matches_clang(tmp_path)`
  - `test_signed_to_unsigned_conversion_matches_clang` (function, line 255) `def test_signed_to_unsigned_conversion_matches_clang(tmp_path)`
  - `test_unsigned_division_matches_clang` (function, line 272) `def test_unsigned_division_matches_clang(tmp_path)`
- Depends on: `src/testme/api.py`, `src/testme/kernel.py`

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
  - `test_receipt_is_identical_across_cli_and_api` (function, line 60) `def test_receipt_is_identical_across_cli_and_api(capsys)`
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

## tests/test_emit.py
- Doc: The Lean emitter routes modeled builtins through the `Value` runtime.
- Layer: testing
- Language: py
- Symbols:
  - `_lean` (function, line 7) `def _lean(source)`
  - `test_builtin_in_return_position` (function, line 14) `def test_builtin_in_return_position()`
  - `test_builtin_in_expression_position` (function, line 21) `def test_builtin_in_expression_position()`
  - `test_builtin_in_let_position` (function, line 28) `def test_builtin_in_let_position()`
  - `test_unmodeled_builtin_is_rejected_not_emitted` (function, line 35) `def test_unmodeled_builtin_is_rejected_not_emitted()`
  - `test_builtin_keyword_arguments_are_rejected` (function, line 42) `def test_builtin_keyword_arguments_are_rejected()`
  - `test_identity_comparison_is_rejected` (function, line 48) `def test_identity_comparison_is_rejected()`
- Depends on: `src/testme/api.py`

## tests/test_examples.py
- Doc: The MVP of PLAN.md M3: the example laws really verify.
- Layer: testing
- Language: py
- Symbols:
  - `test_suma_append_verifies` (function, line 35) `def test_suma_append_verifies()`
  - `test_sum_empty_verifies` (function, line 42) `def test_sum_empty_verifies()`
  - `test_buggy_suma_fails_the_law_without_weakening_it` (function, line 49) `def test_buggy_suma_fails_the_law_without_weakening_it(tmp_path)`
  - `test_total_loop_verifies` (function, line 57) `def test_total_loop_verifies()`
  - `test_sum_all_dynamic_loop_verifies` (function, line 68) `def test_sum_all_dynamic_loop_verifies()`
  - `test_countdown_while_loop_verifies` (function, line 79) `def test_countdown_while_loop_verifies()`
- Depends on: `src/testme/kernel.py`

## tests/test_grounding.py
- Layer: testing
- Language: py
- Symbols:
  - `test_differential_detects_divergence` (function, line 12) `def test_differential_detects_divergence()`
  - `test_ground_without_lean_is_explicit` (function, line 19) `def test_ground_without_lean_is_explicit()`
  - `test_ground_with_reference_model` (function, line 25) `def test_ground_with_reference_model()`
  - `test_ground_unknown_builtin` (function, line 31) `def test_ground_unknown_builtin()`
  - `test_at_least_ten_lean_evaluators_are_registered` (function, line 36) `def test_at_least_ten_lean_evaluators_are_registered()`
  - `test_ground_len_against_the_lean_model` (function, line 41) `def test_ground_len_against_the_lean_model()`
  - `test_ground_sum_against_the_lean_model` (function, line 48) `def test_ground_sum_against_the_lean_model()`
  - `test_ground_reversed_against_the_lean_model` (function, line 54) `def test_ground_reversed_against_the_lean_model()`
  - `test_a_wrong_model_diverges` (function, line 60) `def test_a_wrong_model_diverges()`
  - `test_grounding_scale_acceptance` (function, line 67) `def test_grounding_scale_acceptance()`
- Depends on: `src/testme/kernel.py`

## tests/test_kernel.py
- Doc: Kernel orchestration: elaboration, axiom audit, statuses and exit codes.
- Layer: testing
- Language: py
- Symbols:
  - `test_parse_axioms_from_depends_on` (function, line 21) `def test_parse_axioms_from_depends_on()`
  - `test_parse_axioms_from_no_axioms` (function, line 26) `def test_parse_axioms_from_no_axioms()`
  - `test_parse_axioms_absent` (function, line 30) `def test_parse_axioms_absent()`
  - `test_exit_codes_are_stable` (function, line 34) `def test_exit_codes_are_stable()`
  - `test_preflight_rejects_sorry_before_the_kernel` (function, line 42) `def test_preflight_rejects_sorry_before_the_kernel()`
  - `test_kernel_verifies_a_trivial_theorem` (function, line 49) `def test_kernel_verifies_a_trivial_theorem()`
  - `test_verify_end_to_end` (function, line 56) `def test_verify_end_to_end()`
  - `test_verify_reports_a_failed_law` (function, line 63) `def test_verify_reports_a_failed_law()`
  - `test_generated_module_elaborates` (function, line 70) `def test_generated_module_elaborates(tmp_path)`
  - `test_verify_rejects_unknown_predicate_without_guessing` (function, line 81) `def test_verify_rejects_unknown_predicate_without_guessing()`
  - `test_parse_axiom_reports_per_declaration` (function, line 92) `def test_parse_axiom_reports_per_declaration()`
  - `test_declared_theorems_tracks_namespaces_and_scopes` (function, line 102) `def test_declared_theorems_tracks_namespaces_and_scopes()`
  - `test_audit_declarations_preflight_rejects_sorry` (function, line 121) `def test_audit_declarations_preflight_rejects_sorry()`
  - `test_audit_declarations_allows_permitted_axioms` (function, line 128) `def test_audit_declarations_allows_permitted_axioms()`
  - `test_kernel_audit_rejects_admit_that_evades_the_regex` (function, line 135) `def test_kernel_audit_rejects_admit_that_evades_the_regex()`
  - `test_concrete_equality_closes_by_rfl` (function, line 144) `def test_concrete_equality_closes_by_rfl()`
  - `test_concrete_string_equality_closes_by_rfl` (function, line 150) `def test_concrete_string_equality_closes_by_rfl()`
  - `test_strict_recheck_rejects_implicit_binders` (function, line 159) `def test_strict_recheck_rejects_implicit_binders()`
- Depends on: `src/testme/kernel.py`

## tests/test_lean_build.py
- Layer: testing
- Language: py
- Symbols:
  - `_lake` (function, line 10) `def _lake()`
  - `test_lean_library_builds` (function, line 19) `def test_lean_library_builds()`

## tests/test_loops.py
- Doc: A2.4 first slice: loops with a literal bound unroll; the rest is rejected.
- Layer: testing
- Language: py
- Symbols:
  - `emit` (function, line 7) `def emit(source)`
  - `test_for_over_a_list_literal_unrolls` (function, line 13) `def test_for_over_a_list_literal_unrolls()`
  - `test_for_over_a_tuple_literal_unrolls` (function, line 19) `def test_for_over_a_tuple_literal_unrolls()`
  - `test_for_over_range_unrolls` (function, line 25) `def test_for_over_range_unrolls()`
  - `test_for_over_a_dynamic_iterable_recurses_structurally` (function, line 31) `def test_for_over_a_dynamic_iterable_recurses_structurally()`
  - `test_return_inside_a_loop_body_is_rejected` (function, line 38) `def test_return_inside_a_loop_body_is_rejected()`
  - `test_nested_loops_are_rejected` (function, line 44) `def test_nested_loops_are_rejected()`
  - `test_range_over_the_unroll_cap_is_rejected` (function, line 50) `def test_range_over_the_unroll_cap_is_rejected()`
  - `test_for_else_is_rejected` (function, line 56) `def test_for_else_is_rejected()`
  - `test_while_emits_a_fuel_recursor` (function, line 64) `def test_while_emits_a_fuel_recursor()`
  - `test_while_state_must_be_bound_before_the_loop` (function, line 72) `def test_while_state_must_be_bound_before_the_loop()`
  - `test_while_else_is_rejected` (function, line 78) `def test_while_else_is_rejected()`
  - `test_break_is_rejected` (function, line 85) `def test_break_is_rejected()`

## tests/test_mcp.py
- Layer: testing
- Language: py
- Symbols:
  - `test_single_run_tool` (function, line 7) `def test_single_run_tool()`
  - `test_run_tool_executes_code_mode` (function, line 13) `def test_run_tool_executes_code_mode()`
  - `test_run_tool_reports_sandbox_violation` (function, line 26) `def test_run_tool_reports_sandbox_violation()`
- Depends on: `src/testme/mcp/server.py`

## tests/test_mine.py
- Doc: Mining ReadMenator's graph into canonical law candidates.
- Layer: testing
- Language: py
- Symbols:
  - `_graph` (function, line 15) `def _graph()`
  - `_by_name` (function, line 19) `def _by_name(report)`
  - `test_suma_is_pure_and_exercised_by_its_test` (function, line 23) `def test_suma_is_pure_and_exercised_by_its_test()`
  - `test_tests_are_not_candidates` (function, line 32) `def test_tests_are_not_candidates()`
  - `test_impure_calls_are_not_candidates` (function, line 37) `def test_impure_calls_are_not_candidates()`
  - `test_closure_is_topological_and_includes_the_function` (function, line 57) `def test_closure_is_topological_and_includes_the_function()`
  - `test_c_front_builtins_are_pure` (function, line 78) `def test_c_front_builtins_are_pure()`
  - `test_report_is_canonical_json_stable` (function, line 91) `def test_report_is_canonical_json_stable()`
  - `test_non_graph_json_is_rejected` (function, line 98) `def test_non_graph_json_is_rejected()`
  - `test_mine_runs_readmenator_on_a_directory` (function, line 105) `def test_mine_runs_readmenator_on_a_directory(tmp_path)`

## tests/test_plugin.py
- Layer: testing
- Language: py
- Symbols:
  - `sample_law` (function, line 7) `def sample_law(x)`
  - `test_metadata` (function, line 11) `def test_metadata()`
  - `test_skips_without_verify` (function, line 19) `def test_skips_without_verify(monkeypatch)`
  - `test_verify_mode_without_toolchain_skips` (function, line 25) `def test_verify_mode_without_toolchain_skips(monkeypatch)`
  - `_FakeConfig` (class, line 31) `class _FakeConfig`
  - `_FakeReport` (class, line 41) `class _FakeReport`
  - `_FakeItem` (class, line 46) `class _FakeItem`
  - `_FakeSession` (class, line 55) `class _FakeSession`
  - `test_sessionfinish_marks_tested` (function, line 61) `def test_sessionfinish_marks_tested(tmp_path)`
  - `test_sessionfinish_skips_without_flag` (function, line 71) `def test_sessionfinish_skips_without_flag(tmp_path)`
  - `test_sessionfinish_skips_on_failure` (function, line 81) `def test_sessionfinish_skips_on_failure(tmp_path)`
  - `test_sessionfinish_skips_when_every_law_was_skipped` (function, line 91) `def test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)`
  - `test_sessionfinish_skips_when_no_law_ran` (function, line 101) `def test_sessionfinish_skips_when_no_law_ran(tmp_path)`
  - `__init__` (method, line 32) `def __init__(self, rootpath, testme)`
  - `getoption` (method, line 36) `def getoption(self, name)`
  - `__init__` (method, line 42) `def __init__(self, passed)`
  - `__init__` (method, line 47) `def __init__(self, law, passed)`
  - `get_closest_marker` (method, line 51) `def get_closest_marker(self, name)`
  - `__init__` (method, line 56) `def __init__(self, config, items)`
- Depends on: `src/testme/law.py`

## tests/test_propose.py
- Doc: Proposing @law decorators without rewriting the test body.
- Layer: testing
- Language: py
- Symbols:
  - `test_proposes_the_real_law_decorator` (function, line 26) `def test_proposes_the_real_law_decorator()`
  - `test_requires_is_not_invented` (function, line 38) `def test_requires_is_not_invented()`
  - `test_body_is_byte_for_byte_preserved` (function, line 44) `def test_body_is_byte_for_byte_preserved()`
  - `test_diff_only_inserts_lines` (function, line 51) `def test_diff_only_inserts_lines()`
  - `test_literal_asserts_are_refused_not_overfit` (function, line 61) `def test_literal_asserts_are_refused_not_overfit()`
  - `test_import_is_added_once_for_many_tests` (function, line 67) `def test_import_is_added_once_for_many_tests()`
  - `test_existing_law_decorator_is_not_duplicated` (function, line 84) `def test_existing_law_decorator_is_not_duplicated()`
  - `test_tests_without_asserts_are_ignored` (function, line 100) `def test_tests_without_asserts_are_ignored()`
  - `test_asserts_without_module_functions_are_ignored` (function, line 105) `def test_asserts_without_module_functions_are_ignored()`
  - `test_proposal_is_idempotent` (function, line 110) `def test_proposal_is_idempotent()`
  - `test_propose_file_does_not_write_by_default` (function, line 117) `def test_propose_file_does_not_write_by_default(tmp_path)`
  - `test_propose_file_writes_only_when_asked` (function, line 125) `def test_propose_file_writes_only_when_asked(tmp_path)`

## tests/test_redteam.py
- Doc: Ten attacks a hostile or mistaken input may attempt; each must be rejected.
- Layer: testing
- Language: py
- Symbols:
  - `codes` (function, line 15) `def codes(result)`
  - `test_attack_01_command_smuggled_in_proof` (function, line 19) `def test_attack_01_command_smuggled_in_proof()`
  - `test_attack_02_proof_redeclares_the_goal` (function, line 23) `def test_attack_02_proof_redeclares_the_goal()`
  - `test_attack_03_identity_comparison` (function, line 27) `def test_attack_03_identity_comparison()`
  - `test_attack_04_unknown_callable` (function, line 34) `def test_attack_04_unknown_callable()`
  - `test_attack_05_global_mutation` (function, line 39) `def test_attack_05_global_mutation()`
  - `test_attack_06_vacuous_requires` (function, line 44) `def test_attack_06_vacuous_requires()`
  - `test_attack_07_missing_proof` (function, line 49) `def test_attack_07_missing_proof()`
  - `test_attack_08_sorry` (function, line 55) `def test_attack_08_sorry()`
  - `test_attack_09_new_axiom` (function, line 60) `def test_attack_09_new_axiom()`
  - `test_attack_10_native_decide` (function, line 65) `def test_attack_10_native_decide()`
  - `test_attack_11_sorry_at_kernel_level` (function, line 70) `def test_attack_11_sorry_at_kernel_level()`
  - `test_attack_12_admit_at_kernel_level` (function, line 78) `def test_attack_12_admit_at_kernel_level()`
  - `test_attack_13_native_decide_at_kernel_level` (function, line 86) `def test_attack_13_native_decide_at_kernel_level()`
  - `test_attack_14_new_axiom_at_kernel_level` (function, line 94) `def test_attack_14_new_axiom_at_kernel_level()`
- Depends on: `src/testme/kernel.py`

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
  - `test_blocks_module_escape_through_api` (function, line 46) `def test_blocks_module_escape_through_api()`
- Depends on: `src/testme/sandbox.py`
