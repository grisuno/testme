# src/testme: cli

*Community 1 | 5 files | cohesion 0.57*

## Definition

This community groups 5 file(s) rooted at `src/testme` with dominant language py (cohesion 0.57). Central symbols: `RunResult`, `_cmd_audit`, `_cmd_cache`, `_cmd_ground`, `_cmd_help`, `_cmd_mcp`, `_cmd_run`, `_cmd_translate`. Core file: `src/testme/cli.py` (11 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/testme/__main__.py` | py | testing | 0 | no |
| `src/testme/cli.py` | py | testing | 11 | no |
| `src/testme/sandbox.py` | py | testing | 9 | no |
| `tests/test_cli.py` | py | testing | 8 | no |
| `tests/test_sandbox.py` | py | testing | 7 | no |

## Key Symbols

- `_cmd_version` (function, `src/testme/cli.py:26`) `def _cmd_version(args)`
- `_cmd_help` (function, `src/testme/cli.py:31`) `def _cmd_help(args)`
- `_cmd_translate` (function, `src/testme/cli.py:36`) `def _cmd_translate(args)`
- `_cmd_verify` (function, `src/testme/cli.py:53`) `def _cmd_verify(args)`
- `_cmd_run` (function, `src/testme/cli.py:63`) `def _cmd_run(args)`
- `_cmd_audit` (function, `src/testme/cli.py:76`) `def _cmd_audit(args)`
- `_cmd_ground` (function, `src/testme/cli.py:89`) `def _cmd_ground(args)`
- `_cmd_cache` (function, `src/testme/cli.py:97`) `def _cmd_cache(args)`
- `_cmd_mcp` (function, `src/testme/cli.py:105`) `def _cmd_mcp(args)`
- `build_parser` (function, `src/testme/cli.py:114`) `def build_parser()`
- `main` (function, `src/testme/cli.py:173`) `def main(argv)`
- `RunResult` (class, `src/testme/sandbox.py:80`) `class RunResult`
- `to_json` (method, `src/testme/sandbox.py:89`) `def to_json(self)`
- `preflight` (function, `src/testme/sandbox.py:101`) `def preflight(code)`
- `add` (function, `src/testme/sandbox.py:115`) `def add(node, code_name, message)`
- `_environment` (function, `src/testme/sandbox.py:147`) `def _environment(home)`
- `_limits` (function, `src/testme/sandbox.py:162`) `def _limits(memory_mb, cpu_s)`
- `apply` (function, `src/testme/sandbox.py:163`) `def apply()`
- `_decode` (function, `src/testme/sandbox.py:175`) `def _decode(data)`
- `run_code` (function, `src/testme/sandbox.py:183`) `def run_code(code)`
- `test_version` (function, `tests/test_cli.py:6`) `def test_version(capsys)`
- `test_help_topic` (function, `tests/test_cli.py:11`) `def test_help_topic(capsys)`
- `test_translate_ok` (function, `tests/test_cli.py:17`) `def test_translate_ok(tmp_path, capsys)`
- `test_translate_rejected` (function, `tests/test_cli.py:26`) `def test_translate_rejected(tmp_path, capsys)`
- `test_verify_prints_receipt` (function, `tests/test_cli.py:33`) `def test_verify_prints_receipt(capsys)`
- `test_audit_lean` (function, `tests/test_cli.py:40`) `def test_audit_lean(tmp_path, capsys)`
- `test_ground_unknown` (function, `tests/test_cli.py:48`) `def test_ground_unknown(capsys)`
- `test_cache_stats` (function, `tests/test_cli.py:54`) `def test_cache_stats(tmp_path, monkeypatch, capsys)`
- `test_run_emits_canonical_value` (function, `tests/test_sandbox.py:4`) `def test_run_emits_canonical_value()`
- `test_blocks_open` (function, `tests/test_sandbox.py:10`) `def test_blocks_open()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 4
- Cross-boundary resolved imports (EXTRACTED): 3

## Connections

- [EXTRACTED] depends_on community 1 <-> 2 (strength 0.9): Extracted import edge crosses communities: src/testme/cli.py imports src/testme/mcp/server.py.
- [EXTRACTED] depends_on community 1 <-> 0 (strength 0.9): Extracted import edge crosses communities: src/testme/sandbox.py imports src/testme/api.py.
- [INFERRED] bridges community 0 <-> 1 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches src/testme/__main__.py in 4 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches tests/test_cli.py in 4 hops.
- [INFERRED] shares_context community 1 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: cli) and community 3 (src/testme: law).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: cli) and community 4 (orphans).

## Risks

- [taint high] `src/testme/sandbox.py` -> `src/testme/sandbox.py` via `subprocess` (0 hops)
- [taint high] `src/testme/sandbox.py` -> `src/testme/api.py` via `subprocess` (1 hops)
- [layer strict] `src/testme/sandbox.py` (testing) -> `src/testme/api.py` (presentation)

## Open Questions

- Why do 5 file(s) lack file-level docs (e.g. `src/testme/__main__.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `src/testme/sandbox.py` still required, or can it be isolated?
- What would break if the most connected file in src/testme: cli changed?
- Should src/testme: cli be split, given cohesion 0.57?

## Sources

- `src/testme/__main__.py`
- `src/testme/cli.py`
- `src/testme/sandbox.py`
- `tests/test_cli.py`
- `tests/test_sandbox.py`
