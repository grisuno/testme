# Subsystem: misc

## conftest.py
- Layer: testing
- Language: py

## scripts/release_gate.py
- Doc: Release gate: every front must pass before deploynator releases testme.
- Layer: utility
- Language: py
- Symbols:
  - `lean_build` (function, line 14) `def lean_build()`
  - `main` (function, line 30) `def main()`
- Depends on: `src/testme/cli.py`, `src/testme/mcp/server.py`

## src/testme/audit/__init__.py
- Doc: audit_proof: Reject command-level escapes in a proof: it may only contain tactics.
- Layer: testing
- Language: py
- Symbols:
  - `audit_proof` (function, line 20) `def audit_proof(proof, filename)`
  - `AxiomReport` (class, line 52) `class AxiomReport`
  - `audit_axioms` (function, line 67) `def audit_axioms(axioms)`
  - `audit_lean_source` (function, line 81) `def audit_lean_source(source, filename)`
  - `to_json` (method, line 58) `def to_json(self)`
- Depends on: `src/testme/api.py`

## src/testme/cfront/__init__.py
- Doc: The C front end: a pure subset of C into the same TIR as Python.
- Layer: testing
- Language: py
- Symbols:
  - `Token` (class, line 51) `class Token`
  - `_Reject` (class, line 58) `class _Reject(Exception)`
  - `_tokenize` (function, line 65) `def _tokenize(source, filename)`
  - `_unescape` (function, line 153) `def _unescape(text)`
  - `_Parser` (class, line 183) `class _Parser`
  - `_canonical_words` (function, line 528) `def _canonical_words(text)`
  - `_call` (function, line 545) `def _call(callee, args)`
  - `_strcmp_idiom` (function, line 552) `def _strcmp_idiom(op, left, right)`
  - `_promote` (function, line 615) `def _promote(spec)`
  - `_common` (function, line 620) `def _common(a, b)`
  - `_literal_type` (function, line 630) `def _literal_type(node)`
  - `_cast` (function, line 661) `def _cast(bits, signed, value)`
  - `_convert` (function, line 665) `def _convert(value, frm, to)`
  - `_type_expr` (function, line 681) `def _type_expr(expr, env, sigs)`
  - `_convert_body` (function, line 756) `def _convert_body(body, env, ret_type, sigs)`
  - `_def` (function, line 805) `def _def(name, ret, params, body, sigs)`
  - `_clean` (function, line 831) `def _clean(body)`
  - `translate_source` (function, line 841) `def translate_source(source, module, filename)`
  - `__init__` (method, line 59) `def __init__(self, message, hint)`
  - `advance` (function, line 72) `def advance(text)`
  - `__init__` (method, line 184) `def __init__(self, tokens, filename)`
  - `peek` (method, line 189) `def peek(self, offset)`
  - `next` (method, line 192) `def next(self)`
  - `at` (method, line 197) `def at(self, text)`
  - `accept` (method, line 201) `def accept(self, text)`
  - `expect` (method, line 207) `def expect(self, text)`
  - `location` (method, line 213) `def location(self, token)`
  - `type_spec` (method, line 218) `def type_spec(self)`
  - `program` (method, line 237) `def program(self)`
  - `declaration` (method, line 243) `def declaration(self)`
  - `expect_name` (method, line 256) `def expect_name(self)`
  - `function` (method, line 263) `def function(self, ret, name, token)`
  - `block_statements` (method, line 293) `def block_statements(self)`
  - `statement` (method, line 303) `def statement(self)`
  - `branch` (method, line 359) `def branch(self)`
  - `simple_statement` (method, line 367) `def simple_statement(self)`
  - `expr` (method, line 404) `def expr(self)`
  - `logical_or` (method, line 407) `def logical_or(self)`
  - `logical_and` (method, line 416) `def logical_and(self)`
  - `equality` (method, line 424) `def equality(self)`
  - `relational` (method, line 432) `def relational(self)`
  - `additive` (method, line 441) `def additive(self)`
  - `multiplicative` (method, line 449) `def multiplicative(self)`
  - `unary` (method, line 457) `def unary(self)`
  - `postfix` (method, line 468) `def postfix(self)`
  - `primary` (method, line 491) `def primary(self)`
- Depends on: `src/testme/api.py`

## src/testme/emit/__init__.py
- Doc: Emitting Lean from TIR.
- Layer: testing
- Language: py
- Symbols:
  - `_Unsupported` (class, line 43) `class _Unsupported(Exception)`
  - `EmitResult` (class, line 51) `class EmitResult`
  - `_char` (function, line 64) `def _char(c)`
  - `_chars` (function, line 82) `def _chars(text)`
  - `_int` (function, line 88) `def _int(text)`
  - `_name` (function, line 92) `def _name(name)`
  - `_prefix_name` (function, line 96) `def _prefix_name(tir, name)`
  - `_is_call` (function, line 100) `def _is_call(node)`
  - `_expr` (function, line 104) `def _expr(node, tir)`
  - `_builtin` (function, line 229) `def _builtin(node, tir)`
  - `_call` (function, line 240) `def _call(node, tir)`
  - `_rewrite_calls` (function, line 251) `def _rewrite_calls(node, counter, bindings, strict)`
  - `_outcome_expr` (function, line 283) `def _outcome_expr(node, tir)`
  - `_references` (function, line 293) `def _references(body)`
  - `_stmts` (function, line 310) `def _stmts(body, tir, cont, owner, loops, bound)`
  - `_loop_writes` (function, line 437) `def _loop_writes(body, writes)`
  - `_unroll` (function, line 460) `def _unroll(node)`
  - `_function` (function, line 478) `def _function(fn, tir)`
  - `law_ident` (function, line 486) `def law_ident(name)`
  - `_law_def` (function, line 490) `def _law_def(ident, kind, arity, expr, params, context)`
  - `_proof_block` (function, line 499) `def _proof_block(proof)`
  - `emit_law` (function, line 504) `def emit_law(law)`
  - `emit_module` (function, line 584) `def emit_module(tir)`
  - `__init__` (method, line 44) `def __init__(self, message, hint)`
  - `to_json` (method, line 56) `def to_json(self)`
  - `walk` (function, line 296) `def walk(node)`
- Depends on: `src/testme/api.py`

## src/testme/grounding/__init__.py
- Layer: testing
- Language: py
- Symbols:
  - `GroundingReport` (class, line 18) `class GroundingReport`
  - `capture` (function, line 39) `def capture(fn, value)`
  - `differential` (function, line 46) `def differential(left, right, inputs)`
  - `_int_lists` (function, line 62) `def _int_lists(rng, n)`
  - `_len_values` (function, line 70) `def _len_values(rng, n)`
  - `_ints` (function, line 82) `def _ints(rng, n)`
  - `_char` (function, line 111) `def _char(c)`
  - `_encode` (function, line 121) `def _encode(value)`
  - `_eval_source` (function, line 142) `def _eval_source(lean, inputs)`
  - `LeanEvaluator` (class, line 153) `class LeanEvaluator`
  - `ground_builtin` (function, line 196) `def ground_builtin(builtin)`
  - `to_json` (method, line 27) `def to_json(self)`
  - `__call__` (method, line 157) `def __call__(self, inputs)`
- Depends on: `src/testme/api.py`, `src/testme/kernel.py`

## src/testme/mine/__init__.py
- Doc: Mine ReadMenator's graph into canonical law candidates.
- Layer: testing
- Language: py
- Symbols:
  - `Candidate` (class, line 31) `class Candidate`
  - `MiningReport` (class, line 49) `class MiningReport`
  - `_functions` (function, line 63) `def _functions(graph)`
  - `_calls` (function, line 75) `def _calls(graph)`
  - `_is_test` (function, line 86) `def _is_test(name)`
  - `_pure_functions` (function, line 90) `def _pure_functions(table, calls)`
  - `_closure` (function, line 109) `def _closure(key, table, calls)`
  - `mine_graph` (function, line 131) `def mine_graph(graph)`
  - `mine` (function, line 163) `def mine(target)`
  - `to_json` (method, line 38) `def to_json(self)`
  - `to_json` (method, line 54) `def to_json(self)`
  - `display` (function, line 114) `def display(node)`
  - `visit` (function, line 118) `def visit(node)`
- Depends on: `src/testme/api.py`

## src/testme/propose/__init__.py
- Doc: Propose `@law` decorators for existing pytest tests without rewriting them.
- Layer: testing
- Language: py
- Symbols:
  - `ProposedLaw` (class, line 26) `class ProposedLaw`
  - `ProposalReport` (class, line 44) `class ProposalReport`
  - `_is_law_decorator` (function, line 63) `def _is_law_decorator(node)`
  - `_has_law_import` (function, line 73) `def _has_law_import(tree)`
  - `_test_functions` (function, line 84) `def _test_functions(tree)`
  - `_called_functions` (function, line 92) `def _called_functions(asserts, defined)`
  - `_has_literal` (function, line 102) `def _has_literal(asserts)`
  - `_ensures` (function, line 110) `def _ensures(asserts)`
  - `_decorator_lines` (function, line 119) `def _decorator_lines(ensures)`
  - `propose` (function, line 128) `def propose(source)`
  - `propose_file` (function, line 208) `def propose_file(path)`
  - `to_json` (method, line 33) `def to_json(self)`
  - `to_json` (method, line 52) `def to_json(self)`
- Depends on: `src/testme/api.py`

## src/testme/tir/__init__.py
- Doc: translate_expression: Parse one Python expression into TIR, or reject it with diagnostics.
- Layer: testing
- Language: py
- Symbols:
  - `_location` (function, line 147) `def _location(filename, node)`
  - `_diagnostic` (function, line 155) `def _diagnostic(filename, node, code, message, hint)`
  - `_dedupe` (function, line 159) `def _dedupe(diagnostics)`
  - `_is_law_decorator` (function, line 170) `def _is_law_decorator(node)`
  - `_check_function` (function, line 178) `def _check_function(node, defined, filename)`
  - `_check_call` (function, line 240) `def _check_call(node, defined, local_names, filename)`
  - `_expr` (function, line 281) `def _expr(node)`
  - `_statement` (function, line 363) `def _statement(node)`
  - `_function` (function, line 415) `def _function(node)`
  - `_rewrite_builtins` (function, line 429) `def _rewrite_builtins(node, names)`
  - `translate_expression` (function, line 451) `def translate_expression(source)`
  - `translate_source` (function, line 491) `def translate_source(source, module, filename)`
- Depends on: `src/testme/api.py`
