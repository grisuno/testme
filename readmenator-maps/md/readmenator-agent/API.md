# API

## examples/suma.py
- `suma` (function) `examples/suma.py:4` `def suma(xs)`
- `test_suma_append` (function) `examples/suma.py:12` `def test_suma_append(l, r)`

## src/testme/api.py
Imported by: `examples/code_mode.py`, `src/testme/audit/__init__.py`, `src/testme/emit/__init__.py`, `src/testme/grounding/__init__.py`, `src/testme/sandbox.py`, `src/testme/tir/__init__.py`
- `TestmeError.__init__` (method) `src/testme/api.py:36` `def __init__(self, code, message, hint)`
- `TestmeError.to_json` (method) `src/testme/api.py:42` `def to_json(self)`
- `Location.to_json` (method) `src/testme/api.py:55` `def to_json(self)`
- `Diagnostic.to_json` (method) `src/testme/api.py:66` `def to_json(self)`
- `Law.to_json` (method) `src/testme/api.py:82` `def to_json(self)`
- `AxiomReport.to_json` (method) `src/testme/api.py:98` `def to_json(self)`
- `GroundingReport.to_json` (method) `src/testme/api.py:117` `def to_json(self)`
- `TranslationResult.to_json` (method) `src/testme/api.py:137` `def to_json(self)`
- `VerifyResult.to_json` (method) `src/testme/api.py:155` `def to_json(self)`
- `VerifyResult.format` (method) `src/testme/api.py:164` `def format(self)`
- `lean_toolchain` (function) `src/testme/api.py:171` `def lean_toolchain()`
- `find` (function) `src/testme/api.py:172` `def find(name)`
- `project_dir` (function) `src/testme/api.py:179` `def project_dir()`
- `translate` (function) `src/testme/api.py:206` `def translate(source, module)`
- `verify` (function) `src/testme/api.py:223` `def verify(law)`
- `check_axioms` (function) `src/testme/api.py:307` `def check_axioms(lean_src, filename)`
- `ground` (function) `src/testme/api.py:313` `def ground(builtin, n, seed)`
- `_Cache.root` (method) `src/testme/api.py:320` `def root(self)`
- `_Cache.stats` (method) `src/testme/api.py:323` `def stats(self)`
- `_Cache.invalidate` (method) `src/testme/api.py:330` `def invalidate(self)`
- `_Cache.key` (method) `src/testme/api.py:339` `def key(self)`
- `emit` (function) `src/testme/api.py:367` `def emit(value)`
- `export` (function) `src/testme/api.py:374` `def export(name)`
- `report` (function) `src/testme/api.py:382` `def report(receipt)`
- `help` (function) `src/testme/api.py:434` `def help(topic)`
