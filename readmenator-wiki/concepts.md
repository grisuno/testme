# Concepts

Second-brain semantic layer: nouns map atomically to file sets (EXTRACTED); verbs aggregate structural edges (INFERRED).

| Concept | Files | Mentions | Top Files |
|---------|-------|----------|-----------|
| `testme` | 15 | 16 | `src/testme/__init__.py`, `src/testme/__main__.py`, `src/testme/api.py`, `src/testme/audit/__init__.py`, `src/testme/cli.py` |
| `json` | 7 | 15 | `src/testme/api.py`, `src/testme/audit/__init__.py`, `src/testme/determinism.py`, `src/testme/emit/__init__.py`, `src/testme/grounding/__init__.py` |
| `lean` | 6 | 9 | `src/testme/api.py`, `src/testme/audit/__init__.py`, `tests/test_audit.py`, `tests/test_cli.py`, `tests/test_grounding.py` |
| `cache` | 6 | 7 | `src/testme/api.py`, `src/testme/cli.py`, `src/testme/determinism.py`, `tests/test_api.py`, `tests/test_cli.py` |
| `run` | 5 | 8 | `src/testme/cli.py`, `src/testme/mcp/server.py`, `src/testme/sandbox.py`, `tests/test_mcp.py`, `tests/test_sandbox.py` |
| `verify` | 5 | 8 | `src/testme/api.py`, `src/testme/cli.py`, `tests/test_api.py`, `tests/test_cli.py`, `tests/test_plugin.py` |
| `ground` | 5 | 7 | `src/testme/api.py`, `src/testme/cli.py`, `src/testme/grounding/__init__.py`, `tests/test_cli.py`, `tests/test_grounding.py` |
| `translate` | 5 | 7 | `src/testme/api.py`, `src/testme/cli.py`, `src/testme/tir/__init__.py`, `tests/test_api.py`, `tests/test_cli.py` |
| `mcp` | 5 | 6 | `src/testme/cli.py`, `src/testme/mcp/__init__.py`, `src/testme/mcp/__main__.py`, `src/testme/mcp/server.py`, `tests/test_mcp.py` |
| `audit` | 4 | 7 | `src/testme/audit/__init__.py`, `src/testme/cli.py`, `tests/test_audit.py`, `tests/test_cli.py` |
| `law` | 4 | 7 | `src/testme/api.py`, `src/testme/law.py`, `src/testme/tir/__init__.py`, `tests/test_plugin.py` |
| `axioms` | 4 | 4 | `src/testme/api.py`, `src/testme/audit/__init__.py`, `tests/test_api.py`, `tests/test_audit.py` |
| `help` | 4 | 4 | `src/testme/api.py`, `src/testme/cli.py`, `tests/test_api.py`, `tests/test_cli.py` |
| `api` | 3 | 5 | `src/testme/api.py`, `src/testme/law.py`, `tests/test_api.py` |
| `canonical` | 3 | 5 | `src/testme/determinism.py`, `tests/test_determinism.py`, `tests/test_sandbox.py` |
| `grounding` | 3 | 5 | `src/testme/api.py`, `src/testme/grounding/__init__.py`, `tests/test_grounding.py` |
| `report` | 3 | 5 | `src/testme/api.py`, `src/testme/audit/__init__.py`, `src/testme/grounding/__init__.py` |
| `sandbox` | 3 | 5 | `src/testme/sandbox.py`, `tests/test_mcp.py`, `tests/test_sandbox.py` |
| `build` | 3 | 4 | `src/testme/cli.py`, `src/testme/mcp/server.py`, `tests/test_lean_build.py` |
| `check` | 3 | 4 | `src/testme/api.py`, `src/testme/tir/__init__.py`, `tests/test_api.py` |
| `code` | 3 | 4 | `examples/code_mode.py`, `src/testme/sandbox.py`, `tests/test_mcp.py` |
| `key` | 3 | 4 | `src/testme/api.py`, `src/testme/determinism.py`, `tests/test_determinism.py` |
| `mode` | 3 | 4 | `examples/code_mode.py`, `tests/test_mcp.py`, `tests/test_plugin.py` |
| `result` | 3 | 4 | `src/testme/api.py`, `src/testme/emit/__init__.py`, `src/testme/sandbox.py` |
| `source` | 3 | 4 | `src/testme/audit/__init__.py`, `src/testme/tir/__init__.py`, `tests/test_audit.py` |
| `axiom` | 3 | 3 | `src/testme/api.py`, `src/testme/audit/__init__.py`, `tests/test_audit.py` |
| `builtin` | 3 | 3 | `src/testme/grounding/__init__.py`, `tests/test_api.py`, `tests/test_grounding.py` |
| `error` | 3 | 3 | `src/testme/api.py`, `tests/test_api.py`, `tests/test_sandbox.py` |
| `stats` | 3 | 3 | `src/testme/api.py`, `tests/test_api.py`, `tests/test_cli.py` |
| `unknown` | 3 | 3 | `tests/test_api.py`, `tests/test_cli.py`, `tests/test_grounding.py` |
| `cli` | 2 | 4 | `src/testme/cli.py`, `tests/test_cli.py` |
| `determinism` | 2 | 4 | `src/testme/determinism.py`, `tests/test_determinism.py` |
| `emit` | 2 | 4 | `src/testme/api.py`, `src/testme/emit/__init__.py` |
| `plugin` | 2 | 4 | `src/testme/plugin.py`, `tests/test_plugin.py` |
| `function` | 2 | 3 | `src/testme/tir/__init__.py`, `tests/test_api.py` |
| `sha256` | 2 | 3 | `src/testme/determinism.py`, `tests/test_determinism.py` |
| `without` | 2 | 3 | `tests/test_grounding.py`, `tests/test_plugin.py` |
| `diagnostic` | 2 | 2 | `src/testme/api.py`, `src/testme/tir/__init__.py` |
| `differential` | 2 | 2 | `src/testme/grounding/__init__.py`, `tests/test_grounding.py` |
| `examples` | 2 | 2 | `examples/code_mode.py`, `examples/suma.py` |
| `file` | 2 | 2 | `src/testme/determinism.py`, `tests/test_determinism.py` |
| `foreign` | 2 | 2 | `tests/test_api.py`, `tests/test_sandbox.py` |
| `import` | 2 | 2 | `tests/test_api.py`, `tests/test_sandbox.py` |
| `location` | 2 | 2 | `src/testme/api.py`, `src/testme/tir/__init__.py` |
| `path` | 2 | 2 | `src/testme/determinism.py`, `tests/test_api.py` |
| `proof` | 2 | 2 | `tests/test_api.py`, `tests/test_determinism.py` |
| `receipt` | 2 | 2 | `tests/test_api.py`, `tests/test_cli.py` |
| `reports` | 2 | 2 | `tests/test_api.py`, `tests/test_mcp.py` |
| `structured` | 2 | 2 | `tests/test_api.py`, `tests/test_sandbox.py` |
| `syntax` | 2 | 2 | `tests/test_api.py`, `tests/test_sandbox.py` |

## Verb Edges

| Source | Verb | Target | Strength |
|--------|------|--------|----------|
| `testme` | `depends_on` | `json` | 1.00 |
| `run` | `depends_on` | `testme` | 0.88 |
| `testme` | `depends_on` | `cache` | 0.88 |
| `testme` | `depends_on` | `result` | 0.88 |
| `mcp` | `depends_on` | `testme` | 0.75 |
| `testme` | `depends_on` | `api` | 0.75 |
| `testme` | `depends_on` | `ground` | 0.75 |
| `testme` | `depends_on` | `help` | 0.75 |
| `testme` | `depends_on` | `key` | 0.75 |
| `testme` | `depends_on` | `law` | 0.75 |
| `testme` | `depends_on` | `translate` | 0.75 |
| `testme` | `depends_on` | `verify` | 0.75 |
| `mcp` | `depends_on` | `run` | 0.62 |
| `run` | `depends_on` | `json` | 0.62 |
| `testme` | `depends_on` | `axiom` | 0.62 |
| `testme` | `depends_on` | `axioms` | 0.62 |
| `testme` | `depends_on` | `check` | 0.62 |
| `testme` | `depends_on` | `diagnostic` | 0.62 |
| `testme` | `depends_on` | `emit` | 0.62 |
| `testme` | `depends_on` | `error` | 0.62 |
| `testme` | `depends_on` | `grounding` | 0.62 |
| `testme` | `depends_on` | `lean` | 0.62 |
| `testme` | `depends_on` | `location` | 0.62 |
| `testme` | `depends_on` | `report` | 0.62 |
| `testme` | `depends_on` | `run` | 0.62 |
| `testme` | `depends_on` | `stats` | 0.62 |
| `audit` | `depends_on` | `testme` | 0.50 |
| `build` | `depends_on` | `testme` | 0.50 |
| `ground` | `depends_on` | `testme` | 0.50 |
| `json` | `depends_on` | `api` | 0.50 |
| `json` | `depends_on` | `axiom` | 0.50 |
| `json` | `depends_on` | `axioms` | 0.50 |
| `json` | `depends_on` | `cache` | 0.50 |
| `json` | `depends_on` | `check` | 0.50 |
| `json` | `depends_on` | `diagnostic` | 0.50 |
| `json` | `depends_on` | `emit` | 0.50 |
| `json` | `depends_on` | `error` | 0.50 |
| `json` | `depends_on` | `ground` | 0.50 |
| `json` | `depends_on` | `grounding` | 0.50 |
| `json` | `depends_on` | `help` | 0.50 |
| `json` | `depends_on` | `key` | 0.50 |
| `json` | `depends_on` | `law` | 0.50 |
| `json` | `depends_on` | `lean` | 0.50 |
| `json` | `depends_on` | `location` | 0.50 |
| `json` | `depends_on` | `report` | 0.50 |
| `json` | `depends_on` | `result` | 0.50 |
| `json` | `depends_on` | `stats` | 0.50 |
| `json` | `depends_on` | `testme` | 0.50 |
| `json` | `depends_on` | `translate` | 0.50 |
| `json` | `depends_on` | `verify` | 0.50 |

## Dialectic Prompts

- Thesis: `api` centralizes 3 files; Antithesis: `axioms` pulls 4 files with 2 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 3 files; Antithesis: `check` pulls 3 files with 2 shared (Jaccard 0.50); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 3 files; Antithesis: `error` pulls 3 files with 2 shared (Jaccard 0.50); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 3 files; Antithesis: `help` pulls 4 files with 2 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 3 files; Antithesis: `law` pulls 4 files with 2 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 3 files; Antithesis: `stats` pulls 3 files with 2 shared (Jaccard 0.50); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 3 files; Antithesis: `translate` pulls 5 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 3 files; Antithesis: `verify` pulls 5 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 4 files; Antithesis: `axiom` pulls 3 files with 2 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 4 files; Antithesis: `axioms` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
