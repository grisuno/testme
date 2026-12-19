# Index

| File | Purpose | Subsystem | Symbols | Used by |
|------|---------|-----------|---------|---------|
| `conftest.py` | - | misc | 0 | 0 |
| `examples/code_mode.py` | - | examples | 0 | 0 |
| `examples/suma.py` | - | examples | 3 | 0 |
| `examples/total.py` | - | examples | 6 | 0 |
| `scripts/release_gate.py` | Release gate: every front must pass before deploynator releases testme. | misc | 2 | 0 |
| `src/testme/__init__.py` | - | testme | 0 | 0 |
| `src/testme/__main__.py` | - | testme | 0 | 0 |
| `src/testme/api.py` | translate_c: Parse pure C source into the same TIR as Python, or reject it. | testme | 42 | 13 |
| `src/testme/audit/__init__.py` | audit_proof: Reject command-level escapes in a proof: it may only contain tactics. | misc | 5 | 0 |
| `src/testme/badge.py` | ensure_tested_footer: Append or refresh the anchored TestMe footer in the project README. | testme | 4 | 2 |
| `src/testme/cfront/__init__.py` | The C front end: a pure subset of C into the same TIR as Python. | misc | 46 | 0 |
| `src/testme/cli.py` | - | testme | 13 | 3 |
| `src/testme/determinism.py` | - | testme | 10 | 1 |
| `src/testme/emit/__init__.py` | Emitting Lean from TIR. | misc | 43 | 0 |
| `src/testme/grounding/__init__.py` | - | misc | 14 | 0 |
| `src/testme/kernel.py` | Run generated Lean through the kernel and audit the axioms it used. | testme | 22 | 17 |
| `src/testme/law.py` | - | testme | 5 | 2 |
| `src/testme/mcp/__init__.py` | - | mcp | 0 | 0 |
| `src/testme/mcp/__main__.py` | - | mcp | 0 | 0 |
| `src/testme/mcp/server.py` | - | mcp | 3 | 4 |
| `src/testme/mine/__init__.py` | Mine ReadMenator's graph into canonical law candidates. | misc | 13 | 0 |
| `src/testme/plugin.py` | - | testme | 7 | 0 |
| `src/testme/propose/__init__.py` | Propose `@law` decorators for existing pytest tests without rewriting them. | misc | 13 | 0 |
| `src/testme/resolve.py` | Resolve imported names in a law's closure to their module source. | testme | 23 | 0 |
| `src/testme/sandbox.py` | - | testme | 9 | 3 |
| `src/testme/tir/__init__.py` | translate_expression: Parse one Python expression into TIR, or reject it with diagnostics. | misc | 36 | 0 |
| `tests/test_api.py` | - | tests | 38 | 0 |
| `tests/test_audit.py` | - | tests | 7 | 0 |
| `tests/test_badge.py` | - | tests | 6 | 0 |
| `tests/test_cfront.py` | Tests for the C front end and the Lean emitter. | tests | 11 | 0 |
| `tests/test_cfront_oracle.py` | Differential oracle: the Lean model of C must agree with clang's output.  clang is only an... | tests | 14 | 0 |
| `tests/test_cli.py` | - | tests | 9 | 0 |
| `tests/test_comprehensions.py` | Comprehension expressions over the modeled values, checked by the kernel. | tests | 3 | 0 |
| `tests/test_determinism.py` | - | tests | 5 | 0 |
| `tests/test_emit.py` | The Lean emitter routes modeled builtins through the `Value` runtime. | tests | 7 | 0 |
| `tests/test_examples.py` | The MVP of PLAN.md M3: the example laws really verify. | tests | 6 | 0 |
| `tests/test_exceptions.py` | try/except/raise lowering and its kernel semantics. | tests | 7 | 0 |
| `tests/test_floats.py` | binary64 floats as canonical dyadics with explicit rounding, kernel checked. | tests | 10 | 0 |
| `tests/test_grounding.py` | - | tests | 10 | 0 |
| `tests/test_items.py` | Item read/assignment over the modeled values, checked by the kernel. | tests | 10 | 0 |
| `tests/test_json.py` | json.dumps over modeled values and print discarding, kernel checked. | tests | 14 | 0 |
| `tests/test_kernel.py` | Kernel orchestration: elaboration, axiom audit, statuses and exit codes. | tests | 18 | 0 |
| `tests/test_lean_build.py` | - | tests | 2 | 0 |
| `tests/test_loops.py` | A2.4 first slice: loops with a literal bound unroll; the rest is rejected. | tests | 22 | 0 |
| `tests/test_mcp.py` | - | tests | 3 | 0 |
| `tests/test_mine.py` | Mining ReadMenator's graph into canonical law candidates. | tests | 10 | 0 |
| `tests/test_nested.py` | Nested functions (hoisted, no capture), checked by the kernel. | tests | 2 | 0 |
| `tests/test_objects.py` | Classes, attributes, Path and with over the modeled values, kernel checked. | tests | 8 | 0 |
| `tests/test_plugin.py` | - | tests | 19 | 0 |
| `tests/test_propose.py` | Proposing @law decorators without rewriting the test body. | tests | 12 | 0 |
| `tests/test_redteam.py` | Ten attacks a hostile or mistaken input may attempt; each must be rejected. | tests | 15 | 0 |
| `tests/test_resolve.py` | Import resolution and diagnostic robustness of the law closure. | tests | 16 | 0 |
| `tests/test_sandbox.py` | - | tests | 8 | 0 |
| `tests/test_strings.py` | String builtins: `str()` grounding and f-string laws through the kernel. | tests | 5 | 0 |
