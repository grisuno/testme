# src/testme/mcp

*Community 2 | 4 files | cohesion 0.60*

## Definition

This community groups 4 file(s) rooted at `src/testme/mcp` with dominant language py (cohesion 0.60). Central symbols: `_normalize`, `build_server`, `cache_key`, `canonical_bytes`, `canonical_json`, `hash_map`, `main`, `nfc`. Core file: `src/testme/determinism.py` (10 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/testme/determinism.py` | py | testing | 10 | no |
| `src/testme/mcp/__main__.py` | py | testing | 0 | no |
| `src/testme/mcp/server.py` | py | testing | 3 | no |
| `tests/test_mcp.py` | py | testing | 3 | no |

## Key Symbols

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
- `run` (function, `src/testme/mcp/server.py:28`) `def run(code, timeout_s)`
- `main` (function, `src/testme/mcp/server.py:35`) `def main()`
- `test_single_run_tool` (function, `tests/test_mcp.py:7`) `def test_single_run_tool()`
- `test_run_tool_executes_code_mode` (function, `tests/test_mcp.py:13`) `def test_run_tool_executes_code_mode()`
- `test_run_tool_reports_sandbox_violation` (function, `tests/test_mcp.py:26`) `def test_run_tool_reports_sandbox_violation()`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 3
- Cross-boundary resolved imports (EXTRACTED): 2

## Connections

- [EXTRACTED] depends_on community 1 <-> 2 (strength 0.9): Extracted import edge crosses communities: src/testme/cli.py imports src/testme/mcp/server.py.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches src/testme/determinism.py in 4 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches src/testme/mcp/__main__.py in 4 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.6): Inferred cross-community bridge: examples/code_mode.py reaches tests/test_mcp.py in 4 hops.
- [INFERRED] shares_context community 2 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/mcp) and community 3 (src/testme: law).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/mcp) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 4 file(s) lack file-level docs (e.g. `src/testme/determinism.py`)? What purpose do they serve?
- What would break if the most connected file in src/testme/mcp changed?
- Should src/testme/mcp be split, given cohesion 0.60?

## Sources

- `src/testme/determinism.py`
- `src/testme/mcp/__main__.py`
- `src/testme/mcp/server.py`
- `tests/test_mcp.py`
