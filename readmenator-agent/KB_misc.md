# Subsystem: misc

## conftest.py
- Layer: testing
- Language: py

## src/testme/audit/__init__.py
- Layer: testing
- Language: py
- Symbols:
  - `AxiomReport` (class, line 25) `class AxiomReport`
  - `audit_axioms` (function, line 40) `def audit_axioms(axioms)`
  - `audit_lean_source` (function, line 54) `def audit_lean_source(source, filename)`
  - `to_json` (method, line 31) `def to_json(self)`
- Depends on: `src/testme/api.py`

## src/testme/emit/__init__.py
- Layer: testing
- Language: py
- Symbols:
  - `EmitResult` (class, line 10) `class EmitResult`
  - `emit_module` (function, line 23) `def emit_module(tir)`
  - `to_json` (method, line 15) `def to_json(self)`
- Depends on: `src/testme/api.py`

## src/testme/grounding/__init__.py
- Layer: testing
- Language: py
- Symbols:
  - `GroundingReport` (class, line 14) `class GroundingReport`
  - `capture` (function, line 35) `def capture(fn, value)`
  - `differential` (function, line 42) `def differential(left, right, inputs)`
  - `_int_lists` (function, line 58) `def _int_lists(rng, n)`
  - `ground_builtin` (function, line 78) `def ground_builtin(builtin)`
  - `to_json` (method, line 23) `def to_json(self)`
- Depends on: `src/testme/api.py`

## src/testme/tir/__init__.py
- Layer: testing
- Language: py
- Symbols:
  - `_location` (function, line 148) `def _location(filename, node)`
  - `_diagnostic` (function, line 156) `def _diagnostic(filename, node, code, message, hint)`
  - `_dedupe` (function, line 160) `def _dedupe(diagnostics)`
  - `_is_law_decorator` (function, line 171) `def _is_law_decorator(node)`
  - `_check_function` (function, line 179) `def _check_function(node, defined, filename)`
  - `_check_call` (function, line 236) `def _check_call(node, defined, local_names, filename)`
  - `_expr` (function, line 277) `def _expr(node)`
  - `_statement` (function, line 355) `def _statement(node)`
  - `_function` (function, line 401) `def _function(node)`
  - `translate_source` (function, line 415) `def translate_source(source, module, filename)`
- Depends on: `src/testme/api.py`
