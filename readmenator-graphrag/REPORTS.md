# GraphRAG Community Reports

Entities: 258 | Relationships: 678 | Communities: 5 | Themes: 3 | Text units: 153

Query with `readmenator . ask "<question>"` (local: BM25 + Personalized PageRank; global: map-reduce over these reports) or the MCP tool `readmenator.graphrag`.

## Project overview (`root`, root, rating 7.0)

27 files in 5 communities and 3 themes. Highest-impact communities: src/testme/grounding (7.0), src/testme: cli (5.1), unassigned files (4.4). God nodes: src/testme/api.py, src/testme/mcp/server.py, src/testme/cli.py, src/testme/sandbox.py, src/testme/law.py.

- [src/testme/grounding] rating 7.0: `src/testme/api.py` ranks 1 by PageRank, 6 importers, 35 symbols.
- [src/testme: cli] rating 5.1: `src/testme/sandbox.py` ranks 1 by PageRank, 3 importers, 9 symbols.
- [unassigned files] rating 4.4: `conftest.py` ranks 1 by PageRank, 0 importers, 0 symbols.
- [src/testme/mcp] rating 4.2: `src/testme/mcp/server.py` ranks 1 by PageRank, 3 importers, 3 symbols.
- [src/testme: law] rating 2.3: `src/testme/law.py` ranks 1 by PageRank, 2 importers, 5 symbols.
- Key entities: file:src/testme/api.py, file:src/testme/grounding/__init__.py, file:src/testme/sandbox.py, file:src/testme/cli.py, file:tests/test_api.py, file:tests/test_determinism.py
- Children: t0, t1, t2
- Root rating = highest community rating.

## src/testme/grounding + src/testme: cli +1 (`t0`, theme, rating 7.0)

Theme of 3 communities and 15 files: src/testme/grounding (6 files, rating 7.0); src/testme: cli (5 files, rating 5.1); src/testme/mcp (4 files, rating 4.2).

- [src/testme/grounding] `src/testme/api.py` ranks 1 by PageRank, 6 importers, 35 symbols.
- [src/testme/grounding] `examples/code_mode.py` ranks 2 by PageRank, 0 importers, 0 symbols.
- [src/testme: cli] `src/testme/sandbox.py` ranks 1 by PageRank, 3 importers, 9 symbols.
- [src/testme: cli] `src/testme/cli.py` ranks 2 by PageRank, 2 importers, 11 symbols.
- [src/testme/mcp] `src/testme/mcp/server.py` ranks 1 by PageRank, 3 importers, 3 symbols.
- [src/testme/mcp] `src/testme/determinism.py` ranks 2 by PageRank, 1 importers, 10 symbols.
- Key entities: file:src/testme/api.py, file:src/testme/grounding/__init__.py, file:src/testme/sandbox.py, file:src/testme/cli.py, file:src/testme/determinism.py, sym:src/testme/determinism.py::canonical_json@27
- Children: c0, c1, c2
- Theme rating = highest child community rating.

## unassigned files (`t1`, theme, rating 4.4)

Theme of 1 communities and 9 files: unassigned files (9 files, rating 4.4).

- [unassigned files] `conftest.py` ranks 1 by PageRank, 0 importers, 0 symbols.
- [unassigned files] `examples/suma.py` ranks 2 by PageRank, 0 importers, 2 symbols.
- Key entities: file:tests/test_api.py, file:tests/test_determinism.py
- Children: c4
- Theme rating = highest child community rating.

## src/testme: law (`t2`, theme, rating 2.3)

Theme of 1 communities and 3 files: src/testme: law (3 files, rating 2.3).

- [src/testme: law] `src/testme/law.py` ranks 1 by PageRank, 2 importers, 5 symbols.
- [src/testme: law] `src/testme/__init__.py` ranks 2 by PageRank, 0 importers, 0 symbols.
- Key entities: file:src/testme/law.py, file:tests/test_plugin.py
- Children: c3
- Theme rating = highest child community rating.

## src/testme/grounding (`c0`, community, rating 7.0)

6 files under src/testme/grounding (py 6), mostly testing. Core file src/testme/api.py (PageRank 0.1967, imported by 6 files). Key abstractions: TestmeError, Location, Diagnostic, Law, AxiomReport, GroundingReport. Used by src/testme: cli (1).

- `src/testme/api.py` ranks 1 by PageRank, 6 importers, 35 symbols.
- `examples/code_mode.py` ranks 2 by PageRank, 0 importers, 0 symbols.
- `src/testme/audit/__init__.py` ranks 3 by PageRank, 0 importers, 4 symbols.
- Hotspot `src/testme/api.py`: 35 symbols, 20 connections (score 1.00).
- Hotspot `src/testme/grounding/__init__.py`: 6 symbols, 7 connections (score 0.28).
- 4 layer violations, e.g. __init__.py (testing) -> api.py (presentation).
- Taint: 2 paths reach this group via subprocess.
- Surprising bridge: code_mode.py <-> __main__.py (4 hops across communities).
- Key entities: file:src/testme/api.py, file:src/testme/grounding/__init__.py, sym:src/testme/api.py::verify@223, file:src/testme/tir/__init__.py, sym:src/testme/api.py::translate@206, file:src/testme/audit/__init__.py, sym:src/testme/api.py::Diagnostic@60, sym:src/testme/grounding/__init__.py::ground_builtin@78
- Rating 7.0/10 = 7 x PageRank share 1.00 + 3 x risk 0.00. Internal imports: 5.

## src/testme: cli (`c1`, community, rating 5.1)

5 files under src/testme (py 5), mostly testing. Core file src/testme/sandbox.py (PageRank 0.0992, imported by 3 files). Key abstractions: RunResult, to_json, preflight, add, apply, run_code. Depends on src/testme/grounding (1), src/testme/mcp (1). Used by src/testme/mcp (1).

- `src/testme/sandbox.py` ranks 1 by PageRank, 3 importers, 9 symbols.
- `src/testme/cli.py` ranks 2 by PageRank, 2 importers, 11 symbols.
- `src/testme/__main__.py` ranks 3 by PageRank, 0 importers, 0 symbols.
- Hotspot `src/testme/sandbox.py`: 9 symbols, 17 connections (score 0.61).
- Hotspot `src/testme/cli.py`: 11 symbols, 14 connections (score 0.55).
- 1 layer violations, e.g. sandbox.py (testing) -> api.py (presentation).
- Taint: 1 paths reach this group via subprocess.
- Surprising bridge: code_mode.py <-> __main__.py (4 hops across communities).
- Key entities: file:src/testme/sandbox.py, file:src/testme/cli.py, sym:src/testme/sandbox.py::run_code@183, file:tests/test_cli.py, file:tests/test_sandbox.py, sym:src/testme/sandbox.py::add@115, sym:src/testme/sandbox.py::preflight@101, sym:src/testme/cli.py::_cmd_cache@97
- Rating 5.1/10 = 7 x PageRank share 0.73 + 3 x risk 0.00. Internal imports: 4.

## unassigned files (`c4`, community, rating 4.4)

9 files under tests (py 9), mostly testing. Core file conftest.py (PageRank 0.0214, imported by 0 files). Key abstractions: suma, test_suma_append, pytest_addoption, pytest_configure, pytest_unconfigure, pytest_collection_modifyitems.

- `conftest.py` ranks 1 by PageRank, 0 importers, 0 symbols.
- `examples/suma.py` ranks 2 by PageRank, 0 importers, 2 symbols.
- `src/testme/mcp/__init__.py` ranks 3 by PageRank, 0 importers, 0 symbols.
- Hotspot `tests/test_api.py`: 14 symbols, 2 connections (score 0.22).
- Hotspot `tests/test_lean_build.py`: 2 symbols, 4 connections (score 0.14).
- Taint: 1 paths reach this group via subprocess.
- Key entities: file:tests/test_api.py, file:tests/test_determinism.py, file:src/testme/plugin.py, file:tests/test_grounding.py, file:tests/test_audit.py, file:tests/test_lean_build.py, file:examples/suma.py, sym:examples/suma.py::test_suma_append@12
- Rating 4.4/10 = 7 x PageRank share 0.63 + 3 x risk 0.00. Internal imports: 0.

## src/testme/mcp (`c2`, community, rating 4.2)

4 files under src/testme/mcp (py 4), mostly testing. Core file src/testme/mcp/server.py (PageRank 0.0824, imported by 3 files). Key abstractions: build_server, run, main, nfc, canonical_json, canonical_bytes. Depends on src/testme: cli (1). Used by src/testme: cli (1).

- `src/testme/mcp/server.py` ranks 1 by PageRank, 3 importers, 3 symbols.
- `src/testme/determinism.py` ranks 2 by PageRank, 1 importers, 10 symbols.
- `src/testme/mcp/__main__.py` ranks 3 by PageRank, 0 importers, 0 symbols.
- Hotspot `src/testme/mcp/server.py`: 3 symbols, 11 connections (score 0.36).
- Hotspot `src/testme/determinism.py`: 10 symbols, 8 connections (score 0.35).
- Surprising bridge: code_mode.py <-> determinism.py (4 hops across communities).
- Key entities: file:src/testme/determinism.py, sym:src/testme/determinism.py::canonical_json@27, file:src/testme/mcp/server.py, sym:src/testme/mcp/server.py::run@28, file:tests/test_mcp.py, sym:src/testme/determinism.py::cache_key@57, sym:src/testme/determinism.py::sha256_text@41, sym:src/testme/mcp/server.py::build_server@10
- Rating 4.2/10 = 7 x PageRank share 0.60 + 3 x risk 0.00. Internal imports: 3.

## src/testme: law (`c3`, community, rating 2.3)

3 files under src/testme (py 3), mostly testing. Core file src/testme/law.py (PageRank 0.0578, imported by 2 files). Key abstractions: Law, to_api, law, decorate, wrapper, sample_law.

- `src/testme/law.py` ranks 1 by PageRank, 2 importers, 5 symbols.
- `src/testme/__init__.py` ranks 2 by PageRank, 0 importers, 0 symbols.
- `tests/test_plugin.py` ranks 3 by PageRank, 0 importers, 4 symbols.
- Hotspot `src/testme/law.py`: 5 symbols, 12 connections (score 0.42).
- Hotspot `tests/test_plugin.py`: 4 symbols, 3 connections (score 0.14).
- Key entities: file:src/testme/law.py, file:tests/test_plugin.py, sym:src/testme/law.py::law@33, sym:tests/test_plugin.py::sample_law@7, sym:src/testme/law.py::to_api@24, sym:src/testme/law.py::decorate@34, sym:src/testme/law.py::Law@17, sym:src/testme/law.py::wrapper@44
- Rating 2.3/10 = 7 x PageRank share 0.33 + 3 x risk 0.00. Internal imports: 2.
