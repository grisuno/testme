# Subsystem: testme

## src/testme/__init__.py
- Layer: testing
- Language: py
- Depends on: `src/testme/law.py`

## src/testme/__main__.py
- Layer: testing
- Language: py
- Depends on: `src/testme/cli.py`

## src/testme/api.py
- Layer: presentation
- Language: py
- Symbols:
  - `TestmeError` (class, line 35) `class TestmeError(Exception)`
  - `Location` (class, line 50) `class Location`
  - `Diagnostic` (class, line 60) `class Diagnostic`
  - `Law` (class, line 76) `class Law`
  - `AxiomReport` (class, line 92) `class AxiomReport`
  - `GroundingReport` (class, line 108) `class GroundingReport`
  - `TranslationResult` (class, line 130) `class TranslationResult`
  - `VerifyResult` (class, line 148) `class VerifyResult`
  - `lean_toolchain` (function, line 171) `def lean_toolchain()`
  - `translate` (function, line 206) `def translate(source, module)`
  - `verify` (function, line 223) `def verify(law)`
  - `check_axioms` (function, line 307) `def check_axioms(lean_src, filename)`
  - `ground` (function, line 313) `def ground(builtin, n, seed)`
  - `_Cache` (class, line 319) `class _Cache`
  - `_set_emitter` (function, line 362) `def _set_emitter(emitter)`
  - `emit` (function, line 367) `def emit(value)`
  - `export` (function, line 374) `def export(name)`
  - `report` (function, line 382) `def report(receipt)`
  - `help` (function, line 434) `def help(topic)`
  - `__init__` (method, line 36) `def __init__(self, code, message, hint)`
  - `to_json` (method, line 42) `def to_json(self)`
  - `to_json` (method, line 55) `def to_json(self)`
  - `to_json` (method, line 66) `def to_json(self)`
  - `to_json` (method, line 82) `def to_json(self)`
  - `to_json` (method, line 98) `def to_json(self)`
  - `to_json` (method, line 117) `def to_json(self)`
  - `to_json` (method, line 137) `def to_json(self)`
  - `to_json` (method, line 155) `def to_json(self)`
  - `format` (method, line 164) `def format(self)`
  - `find` (function, line 172) `def find(name)`
  - `project_dir` (function, line 179) `def project_dir()`
  - `root` (method, line 320) `def root(self)`
  - `stats` (method, line 323) `def stats(self)`
  - `invalidate` (method, line 330) `def invalidate(self)`
  - `key` (method, line 339) `def key(self)`
- Imported by: `examples/code_mode.py`, `src/testme/audit/__init__.py`, `src/testme/emit/__init__.py`, `src/testme/grounding/__init__.py`, `src/testme/sandbox.py`, `src/testme/tir/__init__.py`

## src/testme/cli.py
- Layer: testing
- Language: py
- Symbols:
  - `_cmd_version` (function, line 26) `def _cmd_version(args)`
  - `_cmd_help` (function, line 31) `def _cmd_help(args)`
  - `_cmd_translate` (function, line 36) `def _cmd_translate(args)`
  - `_cmd_verify` (function, line 53) `def _cmd_verify(args)`
  - `_cmd_run` (function, line 63) `def _cmd_run(args)`
  - `_cmd_audit` (function, line 76) `def _cmd_audit(args)`
  - `_cmd_ground` (function, line 89) `def _cmd_ground(args)`
  - `_cmd_cache` (function, line 97) `def _cmd_cache(args)`
  - `_cmd_mcp` (function, line 105) `def _cmd_mcp(args)`
  - `build_parser` (function, line 114) `def build_parser()`
  - `main` (function, line 173) `def main(argv)`
- Depends on: `src/testme/mcp/server.py`, `src/testme/sandbox.py`
- Imported by: `src/testme/__main__.py`, `tests/test_cli.py`

## src/testme/determinism.py
- Layer: testing
- Language: py
- Symbols:
  - `nfc` (function, line 13) `def nfc(text)`
  - `_normalize` (function, line 17) `def _normalize(value)`
  - `canonical_json` (function, line 27) `def canonical_json(value)`
  - `canonical_bytes` (function, line 37) `def canonical_bytes(value)`
  - `sha256_text` (function, line 41) `def sha256_text(text)`
  - `sha256_file` (function, line 45) `def sha256_file(path)`
  - `hash_map` (function, line 53) `def hash_map(items)`
  - `cache_key` (function, line 57) `def cache_key()`
  - `relative_path` (function, line 79) `def relative_path(path, root)`
  - `platform_fingerprint` (function, line 88) `def platform_fingerprint()`
- Imported by: `src/testme/mcp/server.py`

## src/testme/law.py
- Layer: testing
- Language: py
- Symbols:
  - `Law` (class, line 17) `class Law`
  - `law` (function, line 33) `def law()`
  - `to_api` (method, line 24) `def to_api(self)`
  - `decorate` (function, line 34) `def decorate(fn)`
  - `wrapper` (function, line 44) `def wrapper()`
- Imported by: `src/testme/__init__.py`, `tests/test_plugin.py`

## src/testme/plugin.py
- Layer: testing
- Language: py
- Symbols:
  - `pytest_addoption` (function, line 10) `def pytest_addoption(parser)`
  - `pytest_configure` (function, line 26) `def pytest_configure(config)`
  - `pytest_unconfigure` (function, line 32) `def pytest_unconfigure(config)`
  - `pytest_collection_modifyitems` (function, line 37) `def pytest_collection_modifyitems(config, items)`

## src/testme/sandbox.py
- Layer: testing
- Language: py
- Symbols:
  - `RunResult` (class, line 80) `class RunResult`
  - `preflight` (function, line 101) `def preflight(code)`
  - `_environment` (function, line 147) `def _environment(home)`
  - `_limits` (function, line 162) `def _limits(memory_mb, cpu_s)`
  - `_decode` (function, line 175) `def _decode(data)`
  - `run_code` (function, line 183) `def run_code(code)`
  - `to_json` (method, line 89) `def to_json(self)`
  - `add` (function, line 115) `def add(node, code_name, message)`
  - `apply` (function, line 163) `def apply()`
- Depends on: `src/testme/api.py`
- Imported by: `src/testme/cli.py`, `src/testme/mcp/server.py`, `tests/test_sandbox.py`
