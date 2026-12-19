# Subsystem: tests

## tests/test_api.py
- Layer: testing
- Language: py
- Symbols:
  - `test_translate_pure_function` (function, line 5) `def test_translate_pure_function()`
  - `test_translate_from_path` (function, line 14) `def test_translate_from_path(tmp_path)`
  - `test_reject_impure_builtin` (function, line 22) `def test_reject_impure_builtin()`
  - `test_reject_foreign_import` (function, line 29) `def test_reject_foreign_import()`
  - `test_reject_nested_item_mutation` (function, line 35) `def test_reject_nested_item_mutation()`
  - `test_class_with_only_pass_translates` (function, line 41) `def test_class_with_only_pass_translates()`
  - `test_class_level_names_translate` (function, line 47) `def test_class_level_names_translate()`
  - `test_reject_syntax_error` (function, line 55) `def test_reject_syntax_error()`
  - `test_reject_unknown_callable` (function, line 61) `def test_reject_unknown_callable()`
  - `test_verify_accepts_source_text` (function, line 67) `def test_verify_accepts_source_text()`
  - `test_verify_is_structured_and_deterministic` (function, line 74) `def test_verify_is_structured_and_deterministic()`
  - `test_receipt_shape_matches_schema_contract` (function, line 85) `def test_receipt_shape_matches_schema_contract()`
  - `test_verify_reports_missing_proof` (function, line 101) `def test_verify_reports_missing_proof()`
  - `test_check_axioms` (function, line 106) `def test_check_axioms()`
  - `test_cache_stats` (function, line 111) `def test_cache_stats(tmp_path, monkeypatch)`
  - `test_help_topics` (function, line 120) `def test_help_topics()`
  - `test_verify_rejects_vacuous_requires` (function, line 126) `def test_verify_rejects_vacuous_requires()`
  - `test_translate_list_comprehension_hoists_to_a_loop` (function, line 131) `def test_translate_list_comprehension_hoists_to_a_loop()`
  - `test_translate_list_comprehension_with_a_filter` (function, line 139) `def test_translate_list_comprehension_with_a_filter()`
  - `test_comprehension_target_does_not_leak` (function, line 144) `def test_comprehension_target_does_not_leak()`
  - `test_multi_generator_comprehension_translates` (function, line 151) `def test_multi_generator_comprehension_translates()`
  - `test_translate_fills_default_arguments` (function, line 159) `def test_translate_fills_default_arguments()`
  - `test_explicit_argument_wins_over_the_default` (function, line 169) `def test_explicit_argument_wins_over_the_default()`
  - `test_reject_non_literal_default` (function, line 175) `def test_reject_non_literal_default()`
  - `test_reject_keyword_only_default` (function, line 181) `def test_reject_keyword_only_default()`
  - `test_translate_fstring_concatenates_parts` (function, line 187) `def test_translate_fstring_concatenates_parts()`
  - `test_reject_fstring_format_spec` (function, line 201) `def test_reject_fstring_format_spec()`
  - `test_reject_fstring_conversion` (function, line 207) `def test_reject_fstring_conversion()`
  - `test_local_import_unused_is_dropped` (function, line 213) `def test_local_import_unused_is_dropped()`
  - `test_local_import_used_is_rejected` (function, line 218) `def test_local_import_used_is_rejected()`
  - `test_translate_generator_expression_materializes` (function, line 224) `def test_translate_generator_expression_materializes()`
  - `test_translate_item_assignment` (function, line 231) `def test_translate_item_assignment()`
  - `test_attribute_assignment_translates` (function, line 242) `def test_attribute_assignment_translates()`
  - `test_reject_item_mutation_of_an_aliased_container` (function, line 253) `def test_reject_item_mutation_of_an_aliased_container()`
  - `test_hoist_nested_function` (function, line 259) `def test_hoist_nested_function()`
  - `test_nested_function_capture_is_lifted` (function, line 273) `def test_nested_function_capture_is_lifted()`
  - `test_nested_function_capture_of_reassigned_local_translates` (function, line 282) `def test_nested_function_capture_of_reassigned_local_translates()`
  - `test_reject_conditional_nested_function` (function, line 289) `def test_reject_conditional_nested_function()`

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
  - `test_emit_floats` (function, line 92) `def test_emit_floats()`
  - `test_emit_accepts_loops_with_returns` (function, line 99) `def test_emit_accepts_loops_with_returns()`
  - `test_prefix_separates_the_two_sides` (function, line 106) `def test_prefix_separates_the_two_sides()`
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

## tests/test_comprehensions.py
- Doc: Comprehension expressions over the modeled values, checked by the kernel.
- Layer: testing
- Language: py
- Symbols:
  - `test_multi_generator_list_comp_verifies` (function, line 20) `def test_multi_generator_list_comp_verifies()`
  - `test_dict_comp_verifies` (function, line 28) `def test_dict_comp_verifies()`
  - `test_set_comp_verifies` (function, line 36) `def test_set_comp_verifies()`
- Depends on: `src/testme/kernel.py`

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
  - `test_suma_append_verifies` (function, line 37) `def test_suma_append_verifies()`
  - `test_sum_empty_verifies` (function, line 44) `def test_sum_empty_verifies()`
  - `test_buggy_suma_fails_the_law_without_weakening_it` (function, line 51) `def test_buggy_suma_fails_the_law_without_weakening_it(tmp_path)`
  - `test_total_loop_verifies` (function, line 59) `def test_total_loop_verifies()`
  - `test_sum_all_dynamic_loop_verifies` (function, line 70) `def test_sum_all_dynamic_loop_verifies()`
  - `test_countdown_while_loop_verifies` (function, line 81) `def test_countdown_while_loop_verifies()`
- Depends on: `src/testme/kernel.py`

## tests/test_exceptions.py
- Doc: try/except/raise lowering and its kernel semantics.
- Layer: testing
- Language: py
- Symbols:
  - `test_translate_try_except_records_handlers` (function, line 31) `def test_translate_try_except_records_handlers()`
  - `test_translate_bare_except_is_a_catch_all` (function, line 41) `def test_translate_bare_except_is_a_catch_all()`
  - `test_translate_except_tuple_and_binding` (function, line 49) `def test_translate_except_tuple_and_binding()`
  - `test_reject_try_finally` (function, line 59) `def test_reject_try_finally()`
  - `test_reject_unmodeled_exception_type` (function, line 65) `def test_reject_unmodeled_exception_type()`
  - `test_raised_exception_is_caught_with_state` (function, line 73) `def test_raised_exception_is_caught_with_state()`
  - `test_normal_path_keeps_body_rebindings` (function, line 85) `def test_normal_path_keeps_body_rebindings()`
- Depends on: `src/testme/kernel.py`

## tests/test_floats.py
- Doc: binary64 floats as canonical dyadics with explicit rounding, kernel checked.
- Layer: testing
- Language: py
- Symbols:
  - `_verify` (function, line 19) `def _verify(name, ensures, proof)`
  - `test_translate_float_constant` (function, line 25) `def test_translate_float_constant()`
  - `test_exact_sum` (function, line 36) `def test_exact_sum()`
  - `test_classic_rounding` (function, line 41) `def test_classic_rounding()`
  - `test_addition_is_not_associative_left` (function, line 47) `def test_addition_is_not_associative_left()`
  - `test_addition_is_not_associative_right` (function, line 53) `def test_addition_is_not_associative_right()`
  - `test_ties_to_even` (function, line 59) `def test_ties_to_even()`
  - `test_mixed_int_float` (function, line 65) `def test_mixed_int_float()`
  - `test_overflow_saturates_to_infinity` (function, line 70) `def test_overflow_saturates_to_infinity()`
  - `test_subnormal_product_is_exact` (function, line 75) `def test_subnormal_product_is_exact()`
- Depends on: `src/testme/kernel.py`

## tests/test_grounding.py
- Layer: testing
- Language: py
- Symbols:
  - `test_differential_detects_divergence` (function, line 14) `def test_differential_detects_divergence()`
  - `test_ground_without_lean_is_explicit` (function, line 21) `def test_ground_without_lean_is_explicit()`
  - `test_ground_with_reference_model` (function, line 27) `def test_ground_with_reference_model()`
  - `test_ground_unknown_builtin` (function, line 33) `def test_ground_unknown_builtin()`
  - `test_at_least_ten_lean_evaluators_are_registered` (function, line 38) `def test_at_least_ten_lean_evaluators_are_registered()`
  - `test_ground_len_against_the_lean_model` (function, line 43) `def test_ground_len_against_the_lean_model()`
  - `test_ground_sum_against_the_lean_model` (function, line 50) `def test_ground_sum_against_the_lean_model()`
  - `test_ground_reversed_against_the_lean_model` (function, line 56) `def test_ground_reversed_against_the_lean_model()`
  - `test_a_wrong_model_diverges` (function, line 62) `def test_a_wrong_model_diverges()`
  - `test_grounding_scale_acceptance` (function, line 69) `def test_grounding_scale_acceptance()`
- Depends on: `src/testme/kernel.py`

## tests/test_items.py
- Doc: Item read/assignment over the modeled values, checked by the kernel.
- Layer: testing
- Language: py
- Symbols:
  - `test_list_item_update_verifies` (function, line 20) `def test_list_item_update_verifies()`
  - `test_dict_item_update_verifies` (function, line 28) `def test_dict_item_update_verifies()`
  - `test_tuple_membership_verifies` (function, line 37) `def test_tuple_membership_verifies()`
  - `test_dict_membership_verifies` (function, line 46) `def test_dict_membership_verifies()`
  - `test_module_constant_verifies` (function, line 55) `def test_module_constant_verifies()`
  - `test_dict_get_with_default_verifies` (function, line 63) `def test_dict_get_with_default_verifies()`
  - `test_dict_get_without_default_verifies` (function, line 72) `def test_dict_get_without_default_verifies()`
  - `test_tuple_unpacking_from_call_verifies` (function, line 80) `def test_tuple_unpacking_from_call_verifies()`
  - `test_tuple_unpacking_from_list_verifies` (function, line 88) `def test_tuple_unpacking_from_list_verifies()`
  - `test_tuple_swap_verifies` (function, line 96) `def test_tuple_swap_verifies()`
- Depends on: `src/testme/kernel.py`

## tests/test_json.py
- Doc: json.dumps over modeled values and print discarding, kernel checked.
- Layer: testing
- Language: py
- Symbols:
  - `test_print_is_discarded` (function, line 36) `def test_print_is_discarded()`
  - `test_reject_print_keywords` (function, line 48) `def test_reject_print_keywords()`
  - `test_json_list_verifies` (function, line 55) `def test_json_list_verifies()`
  - `test_json_dict_verifies` (function, line 64) `def test_json_dict_verifies()`
  - `test_print_verifies` (function, line 78) `def test_print_verifies()`
  - `test_json_loads_translates` (function, line 86) `def test_json_loads_translates()`
  - `test_json_loads_emits` (function, line 93) `def test_json_loads_emits()`
  - `test_reject_loads_kwargs` (function, line 101) `def test_reject_loads_kwargs()`
  - `test_json_loads_list_verifies` (function, line 109) `def test_json_loads_list_verifies()`
  - `test_json_loads_dict_duplicate_keys_verifies` (function, line 118) `def test_json_loads_dict_duplicate_keys_verifies()`
  - `test_json_dumps_float_verifies` (function, line 132) `def test_json_dumps_float_verifies()`
  - `test_json_loads_float_roundtrip_verifies` (function, line 141) `def test_json_loads_float_roundtrip_verifies()`
  - `test_json_roundtrip_list_verifies` (function, line 155) `def test_json_roundtrip_list_verifies()`
  - `test_json_roundtrip_str_verifies` (function, line 169) `def test_json_roundtrip_str_verifies()`
- Depends on: `src/testme/kernel.py`

## tests/test_kernel.py
- Doc: Kernel orchestration: elaboration, axiom audit, statuses and exit codes.
- Layer: testing
- Language: py
- Symbols:
  - `test_parse_axioms_from_depends_on` (function, line 23) `def test_parse_axioms_from_depends_on()`
  - `test_parse_axioms_from_no_axioms` (function, line 28) `def test_parse_axioms_from_no_axioms()`
  - `test_parse_axioms_absent` (function, line 32) `def test_parse_axioms_absent()`
  - `test_exit_codes_are_stable` (function, line 36) `def test_exit_codes_are_stable()`
  - `test_preflight_rejects_sorry_before_the_kernel` (function, line 44) `def test_preflight_rejects_sorry_before_the_kernel()`
  - `test_kernel_verifies_a_trivial_theorem` (function, line 51) `def test_kernel_verifies_a_trivial_theorem()`
  - `test_verify_end_to_end` (function, line 58) `def test_verify_end_to_end()`
  - `test_verify_reports_a_failed_law` (function, line 65) `def test_verify_reports_a_failed_law()`
  - `test_generated_module_elaborates` (function, line 72) `def test_generated_module_elaborates(tmp_path)`
  - `test_verify_rejects_unknown_predicate_without_guessing` (function, line 83) `def test_verify_rejects_unknown_predicate_without_guessing()`
  - `test_parse_axiom_reports_per_declaration` (function, line 94) `def test_parse_axiom_reports_per_declaration()`
  - `test_declared_theorems_tracks_namespaces_and_scopes` (function, line 104) `def test_declared_theorems_tracks_namespaces_and_scopes()`
  - `test_audit_declarations_preflight_rejects_sorry` (function, line 123) `def test_audit_declarations_preflight_rejects_sorry()`
  - `test_audit_declarations_allows_permitted_axioms` (function, line 130) `def test_audit_declarations_allows_permitted_axioms()`
  - `test_kernel_audit_rejects_admit_that_evades_the_regex` (function, line 137) `def test_kernel_audit_rejects_admit_that_evades_the_regex()`
  - `test_concrete_equality_closes_by_rfl` (function, line 146) `def test_concrete_equality_closes_by_rfl()`
  - `test_concrete_string_equality_closes_by_rfl` (function, line 152) `def test_concrete_string_equality_closes_by_rfl()`
  - `test_strict_recheck_rejects_implicit_binders` (function, line 161) `def test_strict_recheck_rejects_implicit_binders()`
- Depends on: `src/testme/kernel.py`

## tests/test_lean_build.py
- Layer: testing
- Language: py
- Symbols:
  - `_lake` (function, line 12) `def _lake()`
  - `test_lean_library_builds` (function, line 21) `def test_lean_library_builds()`

## tests/test_loops.py
- Doc: A2.4 first slice: loops with a literal bound unroll; the rest is rejected.
- Layer: testing
- Language: py
- Symbols:
  - `emit` (function, line 19) `def emit(source)`
  - `test_for_over_a_list_literal_unrolls` (function, line 25) `def test_for_over_a_list_literal_unrolls()`
  - `test_for_over_a_tuple_literal_unrolls` (function, line 31) `def test_for_over_a_tuple_literal_unrolls()`
  - `test_for_over_range_unrolls` (function, line 37) `def test_for_over_range_unrolls()`
  - `test_for_over_a_dynamic_iterable_recurses_structurally` (function, line 43) `def test_for_over_a_dynamic_iterable_recurses_structurally()`
  - `test_return_inside_a_loop_body_emits` (function, line 50) `def test_return_inside_a_loop_body_emits()`
  - `test_nested_loops_are_rejected` (function, line 55) `def test_nested_loops_are_rejected()`
  - `test_range_over_the_unroll_cap_is_rejected` (function, line 61) `def test_range_over_the_unroll_cap_is_rejected()`
  - `test_for_else_is_rejected` (function, line 67) `def test_for_else_is_rejected()`
  - `test_while_emits_a_fuel_recursor` (function, line 75) `def test_while_emits_a_fuel_recursor()`
  - `test_while_state_must_be_bound_before_the_loop` (function, line 83) `def test_while_state_must_be_bound_before_the_loop()`
  - `test_while_else_is_rejected` (function, line 89) `def test_while_else_is_rejected()`
  - `test_break_exits_the_while_with_its_state` (function, line 96) `def test_break_exits_the_while_with_its_state()`
  - `test_continue_reenters_the_while_test` (function, line 102) `def test_continue_reenters_the_while_test()`
  - `test_break_exits_the_for_with_its_state` (function, line 108) `def test_break_exits_the_for_with_its_state()`
  - `test_break_in_an_unrolled_loop_skips_later_iterations` (function, line 114) `def test_break_in_an_unrolled_loop_skips_later_iterations()`
  - `test_append_is_a_local_rebinding` (function, line 119) `def test_append_is_a_local_rebinding()`
  - `test_append_on_an_aliased_list_is_rejected` (function, line 131) `def test_append_on_an_aliased_list_is_rejected()`
  - `test_append_while_iterating_the_same_list_is_rejected` (function, line 137) `def test_append_while_iterating_the_same_list_is_rejected()`
  - `test_append_in_an_expression_is_rejected` (function, line 143) `def test_append_in_an_expression_is_rejected()`
  - `test_append_break_and_continue_verify_with_the_kernel` (function, line 150) `def test_append_break_and_continue_verify_with_the_kernel()`
  - `test_list_comprehension_verifies_with_the_kernel` (function, line 172) `def test_list_comprehension_verifies_with_the_kernel()`
- Depends on: `src/testme/kernel.py`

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

## tests/test_nested.py
- Doc: Nested functions (hoisted, no capture), checked by the kernel.
- Layer: testing
- Language: py
- Symbols:
  - `test_nested_function_verifies` (function, line 31) `def test_nested_function_verifies()`
  - `test_forward_call_orders_definitions` (function, line 38) `def test_forward_call_orders_definitions()`
- Depends on: `src/testme/kernel.py`

## tests/test_objects.py
- Doc: Classes, attributes, Path and with over the modeled values, kernel checked.
- Layer: testing
- Language: py
- Symbols:
  - `test_class_translates_to_method_functions` (function, line 98) `def test_class_translates_to_method_functions()`
  - `test_constructor_and_method_dispatch_emit` (function, line 123) `def test_constructor_and_method_dispatch_emit()`
  - `test_attribute_mutation_in_method_rebinds_locally` (function, line 146) `def test_attribute_mutation_in_method_rebinds_locally()`
  - `test_attribute_read_translates` (function, line 162) `def test_attribute_read_translates()`
  - `test_path_call_and_division_translate` (function, line 170) `def test_path_call_and_division_translate()`
  - `test_with_translates` (function, line 177) `def test_with_translates()`
  - `test_object_laws_verify` (function, line 199) `def test_object_laws_verify()`
  - `test_property_static_and_class_methods_verify` (function, line 218) `def test_property_static_and_class_methods_verify()`
- Depends on: `src/testme/kernel.py`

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
  - `codes` (function, line 17) `def codes(result)`
  - `test_attack_01_command_smuggled_in_proof` (function, line 21) `def test_attack_01_command_smuggled_in_proof()`
  - `test_attack_02_proof_redeclares_the_goal` (function, line 25) `def test_attack_02_proof_redeclares_the_goal()`
  - `test_attack_03_identity_comparison` (function, line 29) `def test_attack_03_identity_comparison()`
  - `test_attack_04_unknown_callable` (function, line 36) `def test_attack_04_unknown_callable()`
  - `test_attack_05_global_mutation` (function, line 41) `def test_attack_05_global_mutation()`
  - `test_attack_06_vacuous_requires` (function, line 46) `def test_attack_06_vacuous_requires()`
  - `test_attack_07_missing_proof` (function, line 51) `def test_attack_07_missing_proof()`
  - `test_attack_08_sorry` (function, line 57) `def test_attack_08_sorry()`
  - `test_attack_09_new_axiom` (function, line 62) `def test_attack_09_new_axiom()`
  - `test_attack_10_native_decide` (function, line 67) `def test_attack_10_native_decide()`
  - `test_attack_11_sorry_at_kernel_level` (function, line 72) `def test_attack_11_sorry_at_kernel_level()`
  - `test_attack_12_admit_at_kernel_level` (function, line 80) `def test_attack_12_admit_at_kernel_level()`
  - `test_attack_13_native_decide_at_kernel_level` (function, line 88) `def test_attack_13_native_decide_at_kernel_level()`
  - `test_attack_14_new_axiom_at_kernel_level` (function, line 96) `def test_attack_14_new_axiom_at_kernel_level()`
- Depends on: `src/testme/kernel.py`

## tests/test_resolve.py
- Doc: Import resolution and diagnostic robustness of the law closure.
- Layer: testing
- Language: py
- Symbols:
  - `_write` (function, line 20) `def _write(path, text)`
  - `test_import_table_maps_from_import` (function, line 26) `def test_import_table_maps_from_import(tmp_path)`
  - `test_import_table_resolves_relative_imports` (function, line 34) `def test_import_table_resolves_relative_imports(tmp_path)`
  - `test_relative_import_above_root_is_ignored` (function, line 44) `def test_relative_import_above_root_is_ignored(tmp_path)`
  - `test_find_module_prefers_origin_tree` (function, line 50) `def test_find_module_prefers_origin_tree(tmp_path)`
  - `test_find_module_supports_packages` (function, line 56) `def test_find_module_supports_packages(tmp_path)`
  - `test_find_module_missing` (function, line 62) `def test_find_module_missing(tmp_path)`
  - `test_function_source_includes_closure_callees_first` (function, line 67) `def test_function_source_includes_closure_callees_first(tmp_path)`
  - `test_function_source_missing_name` (function, line 78) `def test_function_source_missing_name(tmp_path)`
  - `test_function_source_unparsable_module` (function, line 83) `def test_function_source_unparsable_module(tmp_path)`
  - `test_translate_unsupported_operator_is_a_diagnostic` (function, line 88) `def test_translate_unsupported_operator_is_a_diagnostic()`
  - `test_translate_unsupported_loop_target_is_a_diagnostic` (function, line 95) `def test_translate_unsupported_loop_target_is_a_diagnostic()`
  - `test_verify_resolves_an_imported_function` (function, line 103) `def test_verify_resolves_an_imported_function(tmp_path)`
  - `test_verify_reports_an_unresolved_import` (function, line 119) `def test_verify_reports_an_unresolved_import(tmp_path)`
  - `test_closure_skips_annotation_only_references` (function, line 130) `def test_closure_skips_annotation_only_references(tmp_path)`
  - `test_closure_skips_isinstance_class_argument` (function, line 142) `def test_closure_skips_isinstance_class_argument(tmp_path)`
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

## tests/test_strings.py
- Doc: String builtins: `str()` grounding and f-string laws through the kernel.
- Layer: testing
- Language: py
- Symbols:
  - `test_fstring_law_verifies_for_an_int` (function, line 18) `def test_fstring_law_verifies_for_an_int()`
  - `test_fstring_law_verifies_for_a_string` (function, line 26) `def test_fstring_law_verifies_for_a_string()`
  - `test_str_strip_lower_chain_verifies` (function, line 34) `def test_str_strip_lower_chain_verifies()`
  - `test_str_startswith_verifies` (function, line 42) `def test_str_startswith_verifies()`
  - `test_str_upper_endswith_verifies` (function, line 51) `def test_str_upper_endswith_verifies()`
- Depends on: `src/testme/kernel.py`
