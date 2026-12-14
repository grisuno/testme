# API

## examples/suma.py
- `suma` (function) `examples/suma.py:4` `def suma(xs)`
- `test_suma_append` (function) `examples/suma.py:19` `def test_suma_append(l, r)`
- `test_sum_empty` (function) `examples/suma.py:24` `def test_sum_empty()`

## examples/total.py
- `total` (function) `examples/total.py:4` `def total()`
- `test_total` (function) `examples/total.py:12` `def test_total()`
- `sum_all` (function) `examples/total.py:16` `def sum_all(xs)`
- `test_sum_all` (function) `examples/total.py:28` `def test_sum_all()`
- `countdown` (function) `examples/total.py:32` `def countdown(n)`
- `test_countdown` (function) `examples/total.py:43` `def test_countdown()`

## scripts/release_gate.py
Depends on: `src/testme/cli.py`, `src/testme/mcp/server.py`
- `main` (function) `scripts/release_gate.py:12` `def main()`

## src/testme/api.py
Depends on: `src/testme/badge.py`, `src/testme/kernel.py`
Imported by: `examples/code_mode.py`, `src/testme/audit/__init__.py`, `src/testme/cfront/__init__.py`, `src/testme/emit/__init__.py`, `src/testme/grounding/__init__.py`, `src/testme/kernel.py`, `src/testme/mine/__init__.py`, `src/testme/propose/__init__.py`, `src/testme/sandbox.py`, `src/testme/tir/__init__.py`, `tests/test_cfront.py`, `tests/test_cfront_oracle.py`, `tests/test_emit.py`
- `TestmeError.__init__` (method) `src/testme/api.py:42` `def __init__(self, code, message, hint)`
- `TestmeError.to_json` (method) `src/testme/api.py:48` `def to_json(self)`
- `Location.to_json` (method) `src/testme/api.py:61` `def to_json(self)`
- `Diagnostic.to_json` (method) `src/testme/api.py:72` `def to_json(self)`
- `Law.to_json` (method) `src/testme/api.py:89` `def to_json(self)`
- `AxiomReport.to_json` (method) `src/testme/api.py:106` `def to_json(self)`
- `GroundingReport.to_json` (method) `src/testme/api.py:125` `def to_json(self)`
- `TranslationResult.to_json` (method) `src/testme/api.py:145` `def to_json(self)`
- `VerifyResult.to_json` (method) `src/testme/api.py:163` `def to_json(self)`
- `VerifyResult.format` (method) `src/testme/api.py:172` `def format(self)`
- `lean_toolchain` (function) `src/testme/api.py:179` `def lean_toolchain()`
- `find` (function) `src/testme/api.py:180` `def find(name)`
- `project_dir` (function) `src/testme/api.py:187` `def project_dir()`
- `translate` (function) `src/testme/api.py:217` `def translate(source, module)`
- `translate_c` (function) `src/testme/api.py:234` `def translate_c(source, module)` -- Parse pure C source into the same TIR as Python, or reject it.
- `verify` (function) `src/testme/api.py:305` `def verify(law)`
- `check_axioms` (function) `src/testme/api.py:434` `def check_axioms(lean_src, filename)`
- `propose` (function) `src/testme/api.py:440` `def propose(path)` -- Propose `@law` decorators as a diff; never silently rewrites a test body.
- `mine` (function) `src/testme/api.py:447` `def mine(target)` -- Mine a ReadMenator graph (or a directory through the CLI) into law candidates.
- `kernel_axioms` (function) `src/testme/api.py:454` `def kernel_axioms(lean_src)` -- Audit the axioms of every theorem with the kernel, per declaration.
- `ground` (function) `src/testme/api.py:461` `def ground(builtin, n, seed)`
- `_Cache.root` (method) `src/testme/api.py:472` `def root(self)`
- `_Cache.stats` (method) `src/testme/api.py:475` `def stats(self)`
- `_Cache.invalidate` (method) `src/testme/api.py:482` `def invalidate(self)`
- `_Cache.key` (method) `src/testme/api.py:491` `def key(self)`
- `emit` (function) `src/testme/api.py:519` `def emit(value)`
- `export` (function) `src/testme/api.py:526` `def export(name)`
- `mark_tested` (function) `src/testme/api.py:534` `def mark_tested(project_path)` -- Leave the anchored TestMe footer in the project README.
- `report` (function) `src/testme/api.py:541` `def report(receipt)`
- `help` (function) `src/testme/api.py:612` `def help(topic)`
