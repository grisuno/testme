# src/testme: cli

*Community 2 | 10 files | cohesion 0.92*

## Definition

This community groups 10 file(s) rooted at `src/testme` with dominant language py (cohesion 0.92). Central symbols: `RunResult`, `_cmd_audit`, `_cmd_cache`, `_cmd_ground`, `_cmd_help`, `_cmd_mcp`, `_cmd_mine`, `_cmd_propose`. Core file: `src/testme/cli.py` (13 symbols). Documented purpose: Release gate: every front must pass before deploynator releases testme..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `scripts/release_gate.py` | py | utility | 2 | yes |
| `src/testme/__main__.py` | py | testing | 0 | no |
| `src/testme/cli.py` | py | testing | 13 | no |
| `src/testme/determinism.py` | py | testing | 10 | no |
| `src/testme/mcp/__main__.py` | py | testing | 0 | no |
| `src/testme/mcp/server.py` | py | testing | 3 | no |
| `src/testme/sandbox.py` | py | testing | 9 | no |
| `tests/test_cli.py` | py | testing | 9 | no |
| `tests/test_mcp.py` | py | testing | 3 | no |
| `tests/test_sandbox.py` | py | testing | 8 | no |

## Key Symbols

- `lean_build` (function, `scripts/release_gate.py:14`) `def lean_build()`
- `main` (function, `scripts/release_gate.py:30`) `def main()`
- `_cmd_version` (function, `src/testme/cli.py:27`) `def _cmd_version(args)`
- `_cmd_help` (function, `src/testme/cli.py:32`) `def _cmd_help(args)`
- `_cmd_translate` (function, `src/testme/cli.py:37`) `def _cmd_translate(args)`
- `_cmd_verify` (function, `src/testme/cli.py:54`) `def _cmd_verify(args)`
- `_cmd_run` (function, `src/testme/cli.py:70`) `def _cmd_run(args)`
- `_cmd_audit` (function, `src/testme/cli.py:83`) `def _cmd_audit(args)`
- `_cmd_propose` (function, `src/testme/cli.py:100`) `def _cmd_propose(args)`
- `_cmd_mine` (function, `src/testme/cli.py:106`) `def _cmd_mine(args)`
- `_cmd_ground` (function, `src/testme/cli.py:116`) `def _cmd_ground(args)`
- `_cmd_cache` (function, `src/testme/cli.py:124`) `def _cmd_cache(args)`
- `_cmd_mcp` (function, `src/testme/cli.py:132`) `def _cmd_mcp(args)`
- `build_parser` (function, `src/testme/cli.py:141`) `def build_parser()`
- `main` (function, `src/testme/cli.py:216`) `def main(argv)`
- `nfc` (function, `src/testme/determinism.py:13`) `def nfc(text)`
- `_normalize` (function, `src/testme/determinism.py:17`) `def _normalize(value)`
- `canonical_json` (function, `src/testme/determinism.py:27`) `def canonical_json(value)`
- `canonical_bytes` (function, `src/testme/determinism.py:37`) `def canonical_bytes(value)`
- `sha256_text` (function, `src/testme/determinism.py:41`) `def sha256_text(text)`
- `sha256_file` (function, `src/testme/determinism.py:45`) `def sha256_file(path)`
- `hash_map` (function, `src/testme/determinism.py:53`) `def hash_map(items)`
- `cache_key` (function, `src/testme/determinism.py:57`) `def cache_key()`
- `relative_path` (function, `src/testme/determinism.py:79`) `def relative_path(path, root)`
- `platform_fingerprint` (function, `src/testme/determinism.py:88`) `def platform_fingerprint()`
- `build_server` (function, `src/testme/mcp/server.py:10`) `def build_server()`
- `run` (function, `src/testme/mcp/server.py:29`) `def run(code, timeout_s)`
- `main` (function, `src/testme/mcp/server.py:36`) `def main()`
- `RunResult` (class, `src/testme/sandbox.py:119`) `class RunResult`
- `to_json` (method, `src/testme/sandbox.py:128`) `def to_json(self)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 11
- Cross-boundary resolved imports (EXTRACTED): 1

## Connections

- [EXTRACTED] depends_on community 2 <-> 1 (strength 0.9): Extracted import edge crosses communities: src/testme/sandbox.py imports src/testme/api.py.
- [INFERRED] bridges community 2 <-> 1 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_badge.py in 5 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_comprehensions.py in 5 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_examples.py in 5 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_exceptions.py in 5 hops.
- [INFERRED] bridges community 2 <-> 0 (strength 0.5): Inferred cross-community bridge: scripts/release_gate.py reaches tests/test_floats.py in 5 hops.
- [INFERRED] shares_context community 2 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme: cli) and community 3 (src/testme: law).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme: cli) and community 4 (orphans).

## Risks

- [taint high] `scripts/release_gate.py` -> `scripts/release_gate.py` via `subprocess` (0 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/mcp/server.py` via `subprocess` (1 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/cli.py` via `subprocess` (1 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/sandbox.py` via `subprocess` (2 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/determinism.py` via `subprocess` (2 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/api.py` via `subprocess` (3 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/badge.py` via `subprocess` (4 hops)
- [taint high] `scripts/release_gate.py` -> `src/testme/kernel.py` via `subprocess` (4 hops)
- [layer strict] `src/testme/sandbox.py` (testing) -> `src/testme/api.py` (presentation)

## Open Questions

- Why do 9 file(s) lack file-level docs (e.g. `src/testme/__main__.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `scripts/release_gate.py` still required, or can it be isolated?
- What would break if the most connected file in src/testme: cli changed?
- Should src/testme: cli be split, given cohesion 0.92?

## Sources

- `scripts/release_gate.py`
- `src/testme/__main__.py`
- `src/testme/cli.py`
- `src/testme/determinism.py`
- `src/testme/mcp/__main__.py`
- `src/testme/mcp/server.py`
- `src/testme/sandbox.py`
- `tests/test_cli.py`
- `tests/test_mcp.py`
- `tests/test_sandbox.py`
