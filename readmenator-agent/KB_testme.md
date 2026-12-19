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
- Doc: translate_c: Parse pure C source into the same TIR as Python, or reject it.
- Layer: presentation
- Language: py
- Symbols:
  - `TestmeError` (class, line 41) `class TestmeError(Exception)`
  - `Location` (class, line 56) `class Location`
  - `Diagnostic` (class, line 66) `class Diagnostic`
  - `Law` (class, line 82) `class Law`
  - `AxiomReport` (class, line 101) `class AxiomReport`
  - `GroundingReport` (class, line 117) `class GroundingReport`
  - `TranslationResult` (class, line 139) `class TranslationResult`
  - `VerifyResult` (class, line 157) `class VerifyResult`
  - `lean_toolchain` (function, line 180) `def lean_toolchain()`
  - `translate` (function, line 218) `def translate(source, module)`
  - `translate_c` (function, line 235) `def translate_c(source, module)`
  - `_law_roots` (function, line 252) `def _law_roots(law)`
  - `_law_closure` (function, line 265) `def _law_closure(text, law, origin)`
  - `verify` (function, line 360) `def verify(law)`
  - `check_axioms` (function, line 488) `def check_axioms(lean_src, filename)`
  - `propose` (function, line 494) `def propose(path)`
  - `mine` (function, line 501) `def mine(target)`
  - `kernel_axioms` (function, line 508) `def kernel_axioms(lean_src)`
  - `ground` (function, line 515) `def ground(builtin, n, seed)`
  - `_Cache` (class, line 525) `class _Cache`
  - `_set_emitter` (function, line 568) `def _set_emitter(emitter)`
  - `emit` (function, line 573) `def emit(value)`
  - `export` (function, line 580) `def export(name)`
  - `mark_tested` (function, line 588) `def mark_tested(project_path)`
  - `report` (function, line 595) `def report(receipt)`
  - `help` (function, line 666) `def help(topic)`
  - `__init__` (method, line 42) `def __init__(self, code, message, hint)`
  - `to_json` (method, line 48) `def to_json(self)`
  - `to_json` (method, line 61) `def to_json(self)`
  - `to_json` (method, line 72) `def to_json(self)`
  - `to_json` (method, line 90) `def to_json(self)`
  - `to_json` (method, line 107) `def to_json(self)`
  - `to_json` (method, line 126) `def to_json(self)`
  - `to_json` (method, line 146) `def to_json(self)`
  - `to_json` (method, line 164) `def to_json(self)`
  - `format` (method, line 173) `def format(self)`
  - `find` (function, line 181) `def find(name)`
  - `project_dir` (function, line 188) `def project_dir()`
  - `root` (method, line 526) `def root(self)`
  - `stats` (method, line 529) `def stats(self)`
  - `invalidate` (method, line 536) `def invalidate(self)`
  - `key` (method, line 545) `def key(self)`
- Depends on: `src/testme/badge.py`, `src/testme/kernel.py`
- Imported by: `examples/code_mode.py`, `src/testme/audit/__init__.py`, `src/testme/cfront/__init__.py`, `src/testme/emit/__init__.py`, `src/testme/grounding/__init__.py`, `src/testme/kernel.py`, `src/testme/mine/__init__.py`, `src/testme/propose/__init__.py`, `src/testme/sandbox.py`, `src/testme/tir/__init__.py`, `tests/test_cfront.py`, `tests/test_cfront_oracle.py`, `tests/test_emit.py`

## src/testme/badge.py
- Doc: ensure_tested_footer: Append or refresh the anchored TestMe footer in the project README.
- Layer: testing
- Language: py
- Symbols:
  - `footer_line` (function, line 17) `def footer_line()`
  - `footer_block` (function, line 21) `def footer_block()`
  - `_find_readme` (function, line 25) `def _find_readme(repo_path)`
  - `ensure_tested_footer` (function, line 34) `def ensure_tested_footer(repo_path)`
- Imported by: `src/testme/api.py`, `tests/test_badge.py`

## src/testme/cli.py
- Layer: testing
- Language: py
- Symbols:
  - `_cmd_version` (function, line 27) `def _cmd_version(args)`
  - `_cmd_help` (function, line 32) `def _cmd_help(args)`
  - `_cmd_translate` (function, line 37) `def _cmd_translate(args)`
  - `_cmd_verify` (function, line 54) `def _cmd_verify(args)`
  - `_cmd_run` (function, line 70) `def _cmd_run(args)`
  - `_cmd_audit` (function, line 83) `def _cmd_audit(args)`
  - `_cmd_propose` (function, line 100) `def _cmd_propose(args)`
  - `_cmd_mine` (function, line 106) `def _cmd_mine(args)`
  - `_cmd_ground` (function, line 116) `def _cmd_ground(args)`
  - `_cmd_cache` (function, line 124) `def _cmd_cache(args)`
  - `_cmd_mcp` (function, line 132) `def _cmd_mcp(args)`
  - `build_parser` (function, line 141) `def build_parser()`
  - `main` (function, line 216) `def main(argv)`
- Depends on: `src/testme/mcp/server.py`, `src/testme/sandbox.py`
- Imported by: `scripts/release_gate.py`, `src/testme/__main__.py`, `tests/test_cli.py`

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

## src/testme/kernel.py
- Doc: Run generated Lean through the kernel and audit the axioms it used.
- Layer: testing
- Language: py
- Symbols:
  - `KernelResult` (class, line 48) `class KernelResult`
  - `exit_code` (function, line 66) `def exit_code(status)`
  - `find_lake` (function, line 70) `def find_lake()`
  - `lean_project_dir` (function, line 78) `def lean_project_dir(start)`
  - `parse_axioms` (function, line 92) `def parse_axioms(output)`
  - `_with_strict_options` (function, line 104) `def _with_strict_options(source)`
  - `_parse_errors` (function, line 113) `def _parse_errors(output, filename)`
  - `_limits` (function, line 131) `def _limits(cpu_s)`
  - `_Run` (class, line 141) `class _Run`
  - `_run_lean` (function, line 147) `def _run_lean(payload, timeout_s)`
  - `_toolchain_missing` (function, line 186) `def _toolchain_missing()`
  - `_exhausted` (function, line 203) `def _exhausted(run, timeout_s)`
  - `_audit` (function, line 220) `def _audit(theorem, output)`
  - `check_source` (function, line 257) `def check_source(source)`
  - `_normalize_name` (function, line 386) `def _normalize_name(name)`
  - `parse_axiom_reports` (function, line 390) `def parse_axiom_reports(output)`
  - `declared_theorems` (function, line 403) `def declared_theorems(source)`
  - `DeclarationReport` (class, line 433) `class DeclarationReport`
  - `audit_declarations` (function, line 453) `def audit_declarations(source)`
  - `to_json` (method, line 56) `def to_json(self)`
  - `apply` (function, line 132) `def apply()`
  - `to_json` (method, line 441) `def to_json(self)`
- Depends on: `src/testme/api.py`
- Imported by: `src/testme/api.py`, `src/testme/grounding/__init__.py`, `tests/test_cfront_oracle.py`, `tests/test_comprehensions.py`, `tests/test_examples.py`, `tests/test_exceptions.py`, `tests/test_floats.py`, `tests/test_grounding.py`, `tests/test_items.py`, `tests/test_json.py`, `tests/test_kernel.py`, `tests/test_loops.py`, `tests/test_nested.py`, `tests/test_objects.py`, `tests/test_redteam.py`, `tests/test_resolve.py`, `tests/test_strings.py`

## src/testme/law.py
- Layer: testing
- Language: py
- Symbols:
  - `Law` (class, line 18) `class Law`
  - `law` (function, line 35) `def law()`
  - `to_api` (method, line 25) `def to_api(self)`
  - `decorate` (function, line 36) `def decorate(fn)`
  - `wrapper` (function, line 46) `def wrapper()`
- Imported by: `src/testme/__init__.py`, `tests/test_plugin.py`

## src/testme/plugin.py
- Layer: testing
- Language: py
- Symbols:
  - `pytest_addoption` (function, line 10) `def pytest_addoption(parser)`
  - `pytest_configure` (function, line 26) `def pytest_configure(config)`
  - `pytest_unconfigure` (function, line 32) `def pytest_unconfigure(config)`
  - `pytest_runtest_makereport` (function, line 38) `def pytest_runtest_makereport(item, call)`
  - `_verified_law_this_session` (function, line 44) `def _verified_law_this_session(session)`
  - `pytest_sessionfinish` (function, line 54) `def pytest_sessionfinish(session, exitstatus)`
  - `pytest_collection_modifyitems` (function, line 66) `def pytest_collection_modifyitems(config, items)`

## src/testme/resolve.py
- Doc: Resolve imported names in a law's closure to their module source.
- Layer: testing
- Language: py
- Symbols:
  - `ImportedName` (class, line 22) `class ImportedName`
  - `_package_parts` (function, line 36) `def _package_parts(origin)`
  - `absolute_module` (function, line 46) `def absolute_module(module, level, origin)`
  - `import_table` (function, line 69) `def import_table(tree, origin)`
  - `search_roots` (function, line 97) `def search_roots(origin)`
  - `_external_roots` (function, line 118) `def _external_roots()`
  - `is_project_module` (function, line 130) `def is_project_module(path)`
  - `find_module` (function, line 148) `def find_module(dotted, origin)`
  - `_definitions` (function, line 169) `def _definitions(tree)`
  - `_closure_order` (function, line 173) `def _closure_order(name, table)`
  - `_ModuleState` (class, line 193) `class _ModuleState`
  - `_module_state` (function, line 203) `def _module_state(path)`
  - `closure_sources` (function, line 232) `def closure_sources(origin, seeds)`
  - `function_source` (function, line 365) `def function_source(path, name)`
  - `visit` (function, line 178) `def visit(current)`
  - `state` (function, line 253) `def state(path)`
  - `chunk` (function, line 258) `def chunk(path, node, current)`
  - `loaded` (function, line 261) `def loaded(node)`
  - `visit_import` (function, line 295) `def visit_import(module_path, local)`
  - `local_imports` (function, line 307) `def local_imports(node, module_path)`
  - `visit_dependency` (function, line 323) `def visit_dependency(module_path, dependency, locals_table)`
  - `visit` (function, line 337) `def visit(module_path, name)`
  - `walk` (function, line 266) `def walk(current)`

## src/testme/sandbox.py
- Layer: testing
- Language: py
- Symbols:
  - `RunResult` (class, line 119) `class RunResult`
  - `preflight` (function, line 140) `def preflight(code)`
  - `_environment` (function, line 193) `def _environment(home)`
  - `_limits` (function, line 208) `def _limits(memory_mb, cpu_s)`
  - `_decode` (function, line 221) `def _decode(data)`
  - `run_code` (function, line 229) `def run_code(code)`
  - `to_json` (method, line 128) `def to_json(self)`
  - `add` (function, line 154) `def add(node, code_name, message)`
  - `apply` (function, line 209) `def apply()`
- Depends on: `src/testme/api.py`
- Imported by: `src/testme/cli.py`, `src/testme/mcp/server.py`, `tests/test_sandbox.py`
