# Polyglot Codebase Knowledge Graph

> Generated offline by **readmenator**. 27 files, 153 symbols, 108 imports. Supports C, C++, Python, Go, Rust, JS/TS, Java, C#, Shell, PHP, Dart, GDScript, Nim, ASM, Ruby, Swift, Kotlin, Scala, Lua, Elixir.
> No LLMs. No tokens. Pure static analysis. See more [here](https://github.com/grisuno/ReadMenator)

**Start here:** Statistics Dashboard for scope, God Nodes for blast radius, Architecture Reference for per-file API. Agents: prefer `readmenator-agent/INDEX.md` + `SYMBOLS.md`.

**Wiki:** prefer `readmenator-wiki/index.md` for progressive disclosure: one synthesis page per community, `connections.json` with EXTRACTED vs INFERRED confidence, `queries.md` log, `REPORT.md` audit.

**Confidence:** EXTRACTED = parsed from source, INFERRED = heuristic bridge, AMBIGUOUS = reported, never hidden. See `readmenator-wiki/REPORT.md`.

**Total Files Parsed:** 27 | **Total Symbols Extracted:** 153 | **Total Imports:** 108
 | **Resolved Imports:** 17

<!-- ranking_model: v1.0 | weights: {ppr:0.45,auth:0.2,test:0.15,doc:0.1,fresh:0.1} | alpha:0.85 | commit:446e019 | date:2026-07-18 -->


## Table of Contents

1. [Statistics Dashboard](#statistics-dashboard)
2. [Architectural Layers](#architectural-layers)
3. [Architecture Overview](#architecture-overview)
4. [Execution Flows](#execution-flows)
5. [Ranked Context](#ranked-context)
6. [God Nodes](#god-nodes)
7. [Community Analysis](#community-analysis)
8. [Surprising Connections](#surprising-connections)
9. [Suggested Questions](#suggested-questions)
10. [Force-Graph Explorer](#force-graph-explorer)
11. [Corpus Analytics](#corpus-analytics)
12. [Taint Propagation Map](#taint-propagation-map)
13. [Hotspot Analysis](#hotspot-analysis)
14. [Change Impact Analysis](#change-impact-analysis)
15. [Architecture Violations](#architecture-violations)
16. [Suggested Linting Rules](#suggested-linting-rules)
17. [Concept Graph](#concept-graph)
18. [Orphans](#orphans)
19. [Query Recipes](#query-recipes)
20. [Structural Knowledge Map](#structural-knowledge-map)
21. [UML Class Diagram](#uml-class-diagram)
22. [Code Property Graph](#code-property-graph)
23. [Architecture Reference](#architecture-reference)
    - [PY (27 files)](#py-27-files)

---

## Statistics Dashboard

| Metric | Value |
|--------|-------|
| Total Files | 27 |
| Total Symbols | 153 |
| Total Imports | 108 |
| Call Edges | 718 |
| Inheritance Edges | 1 |
| Languages | 1 |
| Avg Symbols/File | 5.7 |
| Avg Imports/File | 4.0 |
| Resolved Imports | 17 |

### Top Files by Import Count (Fan-Out)

| File | Imports | Symbols | Language |
|------|---------|---------|----------|
| `api.py` | 14 | 35 | py |
| `sandbox.py` | 13 | 9 | py |
| `cli.py` | 10 | 11 | py |
| `law.py` | 10 | 5 | py |
| `determinism.py` | 7 | 10 | py |
| `__init__.py` | 6 | 6 | py |
| `server.py` | 6 | 3 | py |
| `__init__.py` | 5 | 4 | py |
| `__init__.py` | 4 | 3 | py |
| `__init__.py` | 4 | 10 | py |

---

## Architectural Layers

Auto-detected from path patterns, naming conventions, and imported frameworks.

| Layer | Files |
|-------|-------|
| testing | 24 |
| utility | 2 |
| presentation | 1 |

### testing

- `conftest.py` (py, 0 symbols)
- `__init__.py` (py, 0 symbols)
- `__main__.py` (py, 0 symbols)
- `__init__.py` (py, 4 symbols)
- `cli.py` (py, 11 symbols)
- `determinism.py` (py, 10 symbols)
- `__init__.py` (py, 3 symbols)
- `__init__.py` (py, 6 symbols)
- `law.py` (py, 5 symbols)
- `__init__.py` (py, 0 symbols)
- `__main__.py` (py, 0 symbols)
- `server.py` (py, 3 symbols)
- `plugin.py` (py, 4 symbols)
- `sandbox.py` (py, 9 symbols)
- `__init__.py` (py, 10 symbols)
- *... and 9 more*

### utility

- `code_mode.py` (py, 0 symbols)
- `suma.py` (py, 2 symbols)

### presentation

- `api.py` (py, 35 symbols)

---

## Architecture Overview

2 components stacked in 1 dependency tiers (weighted Eades-Lin-Smyth ordering: arrows point from dependent to dependency, top to bottom). Labels are import counts, thick arrows the top quartile; 0 transitively implied edges are omitted. Dashed red arrows are upward dependencies: the smallest set of imports that closes every cycle and breaks the layering. Cyan components hold entry points. Interactive version: `readmenator-apidocs/index.html#/flows`.

```mermaid
flowchart TB
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    subgraph lane_0["Tier 1"]
        direction LR
        n_d_examples["examples<br/>1 files, 2 symbols<br/>Core / utility"]:::default
        n_c0["src/testme/grounding<br/>2 files, 35 symbols<br/>Presentation / entry"]:::default
    end
```

---

## Execution Flows

Entry points are scored from `__main__` guards, `main` functions, entry-style names and files, and call-graph sources. Each flow walks resolved calls in call-site order (depth <= 4, <= 40 steps); numbers give the call order, dashed arrows revisit an already expanded callee, red arrows are recursion. Interactive version with zoom and per-node docs: `readmenator-apidocs/index.html#/flows`.

### `cli.main`

`src/testme/cli.py:173`, score 9: entry-style name `main`; defined in entry file `cli.py`; called from the `__main__` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_src_testme_cli_py__main["cli.main<br/>cli.py:173"]:::entry
    n_src_testme_cli_py__build_parser["cli.build_parser<br/>cli.py:114"]:::default
    n_src_testme_cli_py__main -->|"1"| n_src_testme_cli_py__build_parser
```

### `server.main`

`src/testme/mcp/server.py:35`, score 9: entry-style name `main`; defined in entry file `server.py`; called from the `__main__` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_src_testme_mcp_server_py__main["server.main<br/>server.py:35"]:::entry
    n_src_testme_mcp_server_py__build_server["server.build_server<br/>server.py:10"]:::default
    n_src_testme_mcp_server_py__main -->|"1"| n_src_testme_mcp_server_py__build_server
```

### `server.run`

`src/testme/mcp/server.py:28`, score 5: entry-style name `run`; defined in entry file `server.py`.

Call tree:

```mermaid
flowchart LR
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_src_testme_mcp_server_py__run["server.run<br/>server.py:28"]:::entry
    n_src_testme_sandbox_py__run_code["sandbox.run_code<br/>sandbox.py:183"]:::external
    n_src_testme_sandbox_py__preflight["sandbox.preflight<br/>sandbox.py:101"]:::external
    n_src_testme_api_py__Diagnostic["api.Diagnostic<br/>api.py:60"]:::external
    n_src_testme_api_py__Location["api.Location<br/>api.py:50"]:::external
    n_src_testme_sandbox_py__add["sandbox.add<br/>sandbox.py:115"]:::external
    n_src_testme_sandbox_py__RunResult["sandbox.RunResult<br/>sandbox.py:80"]:::external
    n_src_testme_sandbox_py___environment["sandbox._environment<br/>sandbox.py:147"]:::external
    n_src_testme_sandbox_py___limits["sandbox._limits<br/>sandbox.py:162"]:::external
    n_src_testme_sandbox_py___decode["sandbox._decode<br/>sandbox.py:175"]:::external
    n_src_testme_determinism_py__canonical_json["determinism.canonical_json<br/>determinism.py:27"]:::external
    n_src_testme_determinism_py___normalize["determinism._normalize<br/>determinism.py:17"]:::external
    n_src_testme_determinism_py__nfc["determinism.nfc<br/>determinism.py:13"]:::external
    n_src_testme_mcp_server_py__run -->|"1"| n_src_testme_sandbox_py__run_code
    n_src_testme_sandbox_py__run_code -->|"1"| n_src_testme_sandbox_py__preflight
    n_src_testme_sandbox_py__preflight -->|"1"| n_src_testme_api_py__Diagnostic
    n_src_testme_sandbox_py__preflight -->|"2"| n_src_testme_api_py__Location
    n_src_testme_sandbox_py__preflight -->|"3"| n_src_testme_sandbox_py__add
    n_src_testme_sandbox_py__add -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_sandbox_py__add -.-> n_src_testme_api_py__Location
    n_src_testme_sandbox_py__run_code -->|"2"| n_src_testme_sandbox_py__RunResult
    n_src_testme_sandbox_py__run_code -->|"3"| n_src_testme_sandbox_py___environment
    n_src_testme_sandbox_py__run_code -->|"4"| n_src_testme_sandbox_py___limits
    n_src_testme_sandbox_py__run_code -->|"5"| n_src_testme_sandbox_py___decode
    n_src_testme_mcp_server_py__run -->|"2"| n_src_testme_determinism_py__canonical_json
    n_src_testme_determinism_py__canonical_json -->|"1"| n_src_testme_determinism_py___normalize
    n_src_testme_determinism_py___normalize -->|"1"| n_src_testme_determinism_py__nfc
    n_src_testme_determinism_py___normalize -.->|"recursion"| n_src_testme_determinism_py___normalize
    linkStyle 14 stroke:#f87171,stroke-width:2px;
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_src_testme_mcp_server_py as server.py
    participant p_src_testme_sandbox_py as sandbox.py
    participant p_src_testme_api_py as api.py
    participant p_src_testme_determinism_py as determinism.py
    p_src_testme_mcp_server_py->>p_src_testme_sandbox_py: run_code()
    p_src_testme_sandbox_py->>p_src_testme_api_py: Diagnostic()
    p_src_testme_sandbox_py->>p_src_testme_api_py: Location()
    p_src_testme_mcp_server_py->>p_src_testme_determinism_py: canonical_json()
```

---

## Ranked Context

Files ranked by composite score for the current query context. The ranking combines Personalized PageRank (query relevance), global authority, test coverage, documentation coverage, and code freshness. Model: v1.0.

| Rank | File | Composite | PPR | Authority | Test | Doc |
|------|------|-----------|-----|-----------|------|-----|
| 1 | `api.py` | 0.1584 | 0.2437 | 0.2437 | 0.00 | 0.00 |
| 2 | `sandbox.py` | 0.0799 | 0.1229 | 0.1229 | 0.00 | 0.00 |
| 3 | `server.py` | 0.0663 | 0.1020 | 0.1020 | 0.00 | 0.00 |
| 4 | `cli.py` | 0.0465 | 0.0716 | 0.0716 | 0.00 | 0.00 |
| 5 | `law.py` | 0.0465 | 0.0716 | 0.0716 | 0.00 | 0.00 |
| 6 | `determinism.py` | 0.0454 | 0.0699 | 0.0699 | 0.00 | 0.00 |
| 7 | `code_mode.py` | 0.0172 | 0.0265 | 0.0265 | 0.00 | 0.00 |
| 8 | `__main__.py` | 0.0172 | 0.0265 | 0.0265 | 0.00 | 0.00 |
| 9 | `__main__.py` | 0.0172 | 0.0265 | 0.0265 | 0.00 | 0.00 |
| 10 | `test_cli.py` | 0.0172 | 0.0265 | 0.0265 | 0.00 | 0.00 |

**Query anchors:** tests/test_audit.py

---

## God Nodes

Most architecturally central files ranked by combined import/export degree and symbol richness.

| File | Score | Connections | PageRank |
|------|-------|-------------|----------|
| `api.py` | 15.5 | | 0.2437 |
| `server.py` | 10.3 | | 0.1020 |
| `cli.py` | 9.1 | | 0.0716 |
| `sandbox.py` | 8.9 | | 0.1229 |
| `law.py` | 4.5 | | 0.0716 |
| `determinism.py` | 3.0 | | 0.0699 |
| `__init__.py` | 3.0 | | 0.0000 |
| `test_cli.py` | 2.8 | | 0.0265 |
| `test_sandbox.py` | 2.7 | | 0.0000 |
| `__init__.py` | 2.6 | | 0.0000 |

---

## Community Analysis

Files grouped by import-based community detection. Cohesion measures how tightly connected each community is internally.

### src/testme/grounding (Cohesion: 0.83)

**6 files** in this community:

- `code_mode.py` (py, 0 symbols)
- `api.py` (py, 35 symbols)
- `__init__.py` (py, 4 symbols)
- `__init__.py` (py, 3 symbols)
- `__init__.py` (py, 6 symbols)
- `__init__.py` (py, 10 symbols)

### src/testme: cli (Cohesion: 0.57)

**5 files** in this community:

- `__main__.py` (py, 0 symbols)
- `cli.py` (py, 11 symbols)
- `sandbox.py` (py, 9 symbols)
- `test_cli.py` (py, 8 symbols)
- `test_sandbox.py` (py, 7 symbols)

### src/testme/mcp (Cohesion: 0.60)

**4 files** in this community:

- `determinism.py` (py, 10 symbols)
- `__main__.py` (py, 0 symbols)
- `server.py` (py, 3 symbols)
- `test_mcp.py` (py, 3 symbols)

### src/testme: law (Cohesion: 1.00)

**3 files** in this community:

- `__init__.py` (py, 0 symbols)
- `law.py` (py, 5 symbols)
- `test_plugin.py` (py, 4 symbols)

---

## Surprising Connections

Files in different communities connected through 3+ indirect hops.

- `code_mode.py` <-> `__main__.py` (4 hops, across 2 communities)
- `code_mode.py` <-> `determinism.py` (4 hops, across 3 communities)
- `code_mode.py` <-> `__main__.py` (4 hops, across 3 communities)
- `code_mode.py` <-> `test_cli.py` (4 hops, across 2 communities)
- `code_mode.py` <-> `test_mcp.py` (4 hops, across 3 communities)

---

## Suggested Questions

Auto-generated exploration prompts based on graph structure:

- What does api.py depend on, and what depends on it? (6 connections)
- What does server.py depend on, and what depends on it? (5 connections)
- What does cli.py depend on, and what depends on it? (4 connections)
- How are the 6 files in 'src/testme/grounding' related to each other?
- Why are code_mode.py and __main__.py connected through 4 hops across 2 communities?

---

## Force-Graph Explorer

Heterogeneous explorer payload (files, communities, layers, externals) rendered with force-graph physics, stable family colors, log2 node sizing, and convex-hull community overlays. Open `readmenator-maps/graph-force.html` (linked from the maps gallery) or run `explorer`.

- Nodes: 62 (community: 4, external: 28, file: 27, layer: 3)
- Edges: 153

---

## Corpus Analytics

Attribution funnel and distributions for the explorer dashboard.

- Files: 27 | With symbols: 21 | Attributed: 18 | God nodes: 10 | Symbols: 153

- Layer `testing`: 24 files
- Layer `utility`: 2 files
- Layer `presentation`: 1 files

- Language `py`: 27 files

---

## Taint Propagation Map

Taint analysis traces how dangerous imports propagate through the codebase via transitive dependencies. Source files import dangerous modules directly; sink files receive the danger indirectly.

**Taint Sources:** 3 | **Taint Sinks:** 3 | **Propagation Paths:** 4

- `api.py` imports `subprocess` (0 hop to `api.py`) [high]
  Path: api.py
- `sandbox.py` imports `subprocess` (0 hop to `sandbox.py`) [high]
  Path: sandbox.py
- `sandbox.py` imports `subprocess` (1 hop to `api.py`) [high]
  Path: sandbox.py -> api.py
- `test_lean_build.py` imports `subprocess` (0 hop to `test_lean_build.py`) [high]
  Path: test_lean_build.py

---

## Hotspot Analysis

Files ranked by combined complexity (symbol count) and centrality (connection count). High-scoring files are architecturally critical and may need refactoring attention.

| File | Complexity | Centrality | Combined | Symbols | Connections |
|------|-----------|------------|----------|---------|-------------|
| `api.py` | 1.000 | 1.000 | 1.000 | 35 | 20 |
| `sandbox.py` | 0.257 | 0.850 | 0.613 | 9 | 17 |
| `server.py` | 0.086 | 0.550 | 0.364 | 3 | 11 |
| `cli.py` | 0.314 | 0.700 | 0.546 | 11 | 14 |
| `law.py` | 0.143 | 0.600 | 0.417 | 5 | 12 |
| `determinism.py` | 0.286 | 0.400 | 0.354 | 10 | 8 |
| `code_mode.py` | 0.000 | 0.100 | 0.060 | 0 | 2 |
| `__main__.py` | 0.000 | 0.100 | 0.060 | 0 | 2 |
| `__main__.py` | 0.000 | 0.100 | 0.060 | 0 | 2 |
| `test_cli.py` | 0.229 | 0.150 | 0.181 | 8 | 3 |
| `__init__.py` | 0.171 | 0.350 | 0.279 | 6 | 7 |
| `__init__.py` | 0.286 | 0.250 | 0.264 | 10 | 5 |
| `__init__.py` | 0.114 | 0.300 | 0.226 | 4 | 6 |
| `test_api.py` | 0.400 | 0.100 | 0.220 | 14 | 2 |
| `__init__.py` | 0.086 | 0.250 | 0.184 | 3 | 5 |

---

## Concept Graph

Semantic second-brain layer: nouns are concept nodes, verbs are edges. Each noun maps atomically to a file set (EXTRACTED); each verb aggregates structural imports, calls, and inherits into consumes, invokes, extends, depends_on, or bridges (INFERRED).

**50 concepts, 100 relations.**

| Concept | Files | Mentions |
|---------|-------|----------|
| `testme` | 15 | 16 |
| `json` | 7 | 15 |
| `lean` | 6 | 9 |
| `cache` | 6 | 7 |
| `run` | 5 | 8 |
| `verify` | 5 | 8 |
| `ground` | 5 | 7 |
| `translate` | 5 | 7 |
| `mcp` | 5 | 6 |
| `audit` | 4 | 7 |
| `law` | 4 | 7 |
| `axioms` | 4 | 4 |
| `help` | 4 | 4 |
| `api` | 3 | 5 |
| `canonical` | 3 | 5 |
| `grounding` | 3 | 5 |
| `report` | 3 | 5 |
| `sandbox` | 3 | 5 |
| `build` | 3 | 4 |
| `check` | 3 | 4 |
| `code` | 3 | 4 |
| `key` | 3 | 4 |
| `mode` | 3 | 4 |
| `result` | 3 | 4 |
| `source` | 3 | 4 |
| `axiom` | 3 | 3 |
| `builtin` | 3 | 3 |
| `error` | 3 | 3 |
| `stats` | 3 | 3 |
| `unknown` | 3 | 3 |

### Verb Edges

| Source | Verb | Target | Strength | Evidence |
|--------|------|--------|----------|----------|
| `testme` | `depends_on` | `json` | 1.00 | 8 |
| `run` | `depends_on` | `testme` | 0.88 | 7 |
| `testme` | `depends_on` | `cache` | 0.88 | 7 |
| `testme` | `depends_on` | `result` | 0.88 | 7 |
| `mcp` | `depends_on` | `testme` | 0.75 | 6 |
| `testme` | `depends_on` | `api` | 0.75 | 6 |
| `testme` | `depends_on` | `ground` | 0.75 | 6 |
| `testme` | `depends_on` | `help` | 0.75 | 6 |
| `testme` | `depends_on` | `key` | 0.75 | 6 |
| `testme` | `depends_on` | `law` | 0.75 | 6 |
| `testme` | `depends_on` | `translate` | 0.75 | 6 |
| `testme` | `depends_on` | `verify` | 0.75 | 6 |
| `mcp` | `depends_on` | `run` | 0.62 | 5 |
| `run` | `depends_on` | `json` | 0.62 | 5 |
| `testme` | `depends_on` | `axiom` | 0.62 | 5 |
| `testme` | `depends_on` | `axioms` | 0.62 | 5 |
| `testme` | `depends_on` | `check` | 0.62 | 5 |
| `testme` | `depends_on` | `diagnostic` | 0.62 | 5 |
| `testme` | `depends_on` | `emit` | 0.62 | 5 |
| `testme` | `depends_on` | `error` | 0.62 | 5 |
| `testme` | `depends_on` | `grounding` | 0.62 | 5 |
| `testme` | `depends_on` | `lean` | 0.62 | 5 |
| `testme` | `depends_on` | `location` | 0.62 | 5 |
| `testme` | `depends_on` | `report` | 0.62 | 5 |
| `testme` | `depends_on` | `run` | 0.62 | 5 |
| `testme` | `depends_on` | `stats` | 0.62 | 5 |
| `audit` | `depends_on` | `testme` | 0.50 | 4 |
| `build` | `depends_on` | `testme` | 0.50 | 4 |
| `ground` | `depends_on` | `testme` | 0.50 | 4 |
| `json` | `depends_on` | `api` | 0.50 | 4 |

### Dialectic Prompts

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

---

## Change Impact Analysis

Files sorted by how many other files would be affected if they changed. High-impact files should be changed with caution.

| File | Direct Dependents | Transitive Dependents | Total Impact |
|------|------------------|----------------------|--------------|
| `api.py` | 6 | 7 | 13 |
| `sandbox.py` | 3 | 4 | 7 |
| `determinism.py` | 1 | 5 | 6 |
| `server.py` | 3 | 2 | 5 |
| `cli.py` | 2 | 0 | 2 |
| `law.py` | 2 | 0 | 2 |
| `conftest.py` | 0 | 0 | 0 |
| `code_mode.py` | 0 | 0 | 0 |
| `suma.py` | 0 | 0 | 0 |
| `__init__.py` | 0 | 0 | 0 |
| `__main__.py` | 0 | 0 | 0 |
| `__init__.py` | 0 | 0 | 0 |
| `__init__.py` | 0 | 0 | 0 |
| `__init__.py` | 0 | 0 | 0 |
| `__init__.py` | 0 | 0 | 0 |

---

## Architecture Violations

Violations of architectural layer rules detected in the import graph. **5 strict violations, 0 warnings.**

| Source | Source Layer | Target | Target Layer | Description | Severity |
|--------|-------------|--------|-------------|-------------|----------|
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `sandbox.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |

---

## Suggested Linting Rules

Automatically suggested linting and security rules based on patterns detected in the codebase. These can be exported as Semgrep rules using the `--export-rules` flag.

| Rule ID | Severity | Description | Language | Matches |
|---------|----------|-------------|----------|---------|
| `RM001` | info | Large number of functions in py: 139 total | py | 139 |
| `RM002` | info | Print statement found (consider logging instead) | python | 13 |

---

## Orphans

Files with no documentation or low connectivity. These are candidates for documentation investment or cleanup.

- `api.py` (35 symbols, no doc)
- `sandbox.py` (9 symbols, no doc)
- `server.py` (3 symbols, no doc)
- `cli.py` (11 symbols, no doc)
- `law.py` (5 symbols, no doc)
- `determinism.py` (10 symbols, no doc)
- `code_mode.py` (0 symbols, no doc)
- `__main__.py` (0 symbols, no doc)
- `__main__.py` (0 symbols, no doc)
- `test_cli.py` (8 symbols, no doc)
- `conftest.py` (0 symbols, no doc)
- `suma.py` (2 symbols, no doc)
- `__init__.py` (0 symbols, no doc)
- `__init__.py` (4 symbols, no doc)
- `__init__.py` (3 symbols, no doc)
- `__init__.py` (6 symbols, no doc)
- `__init__.py` (0 symbols, no doc)
- `plugin.py` (4 symbols, no doc)
- `__init__.py` (10 symbols, no doc)
- `test_api.py` (14 symbols, no doc)
- *... and 7 more*

---

## Query Recipes

Example queries you can run against this knowledge base using the ranking engine:

```
# Find files most relevant to a concept
readmenator query "Where is the import resolver implemented?"

# Rank files by relevance to a topic
readmenator query "How does documentation generation work?"

# Explain why a file ranks highly
readmenator query "explain readmenator/_documentation.py"

# Trace dependency paths with ranked context
readmenator query "path from CLI to exporter"
```

The ranking model uses the following signals:

- **Personalized PageRank** (45% weight): query-specific relevance via seed propagation
- **Global Authority** (20% weight): structural importance via standard PageRank
- **Test Coverage** (15% weight): fraction of symbols referenced in test files
- **Doc Coverage** (10% weight): presence of docstrings and file-level docs
- **Freshness** (10% weight): recent modification activity

Results include score decomposition and justification paths for each ranked item.

---

## Structural Knowledge Map

> **Note:** The visual graph below has been intelligently pruned to the top 300 most relevant nodes to prevent rendering crashes. Full details of all files are documented in the Architecture Reference.

```mermaid
graph LR
    classDef mod fill:#1e1e1e,stroke:#ff6666,stroke-width:2px,color:#fff;
    classDef cls fill:#2d2d2d,stroke:#4ec9b0,stroke-width:2px,color:#fff;
    classDef fn fill:#333,stroke:#dcdcaa,stroke-width:1px,color:#dcdcaa;
    classDef ext fill:#111,stroke:#666,stroke-dasharray:5 5,color:#aaa;
    subgraph community_0 ["src/testme/grounding"]
    src_testme_api_py["api.py (py)"]
    class src_testme_api_py mod;
    src_testme_api_py_TestmeError["TestmeError"]
    class src_testme_api_py_TestmeError cls;
    src_testme_api_py --> src_testme_api_py_TestmeError
    src_testme_api_py_Location["Location"]
    class src_testme_api_py_Location cls;
    src_testme_api_py --> src_testme_api_py_Location
    src_testme_api_py_Diagnostic["Diagnostic"]
    class src_testme_api_py_Diagnostic cls;
    src_testme_api_py --> src_testme_api_py_Diagnostic
    src_testme_api_py_Law["Law"]
    class src_testme_api_py_Law cls;
    src_testme_api_py --> src_testme_api_py_Law
    src_testme_api_py_AxiomReport["AxiomReport"]
    class src_testme_api_py_AxiomReport cls;
    src_testme_api_py --> src_testme_api_py_AxiomReport
    end
    subgraph community_1 ["src/testme: cli"]
    src_testme_sandbox_py["sandbox.py (py)"]
    class src_testme_sandbox_py mod;
    src_testme_cli_py["cli.py (py)"]
    class src_testme_cli_py mod;
    end
    subgraph community_3 ["src/testme: law"]
    src_testme_law_py["law.py (py)"]
    class src_testme_law_py mod;
    end
    subgraph community_2 ["src/testme/mcp"]
    src_testme_mcp_server_py["server.py (py)"]
    class src_testme_mcp_server_py mod;
    src_testme_determinism_py["determinism.py (py)"]
    class src_testme_determinism_py mod;
    src_testme_grounding___init___py["__init__.py (py)"]
    class src_testme_grounding___init___py mod;
    src_testme_audit___init___py["__init__.py (py)"]
    class src_testme_audit___init___py mod;
    src_testme_tir___init___py["__init__.py (py)"]
    class src_testme_tir___init___py mod;
    src_testme_emit___init___py["__init__.py (py)"]
    class src_testme_emit___init___py mod;
    tests_test_mcp_py["test_mcp.py (py)"]
    class tests_test_mcp_py mod;
    tests_test_lean_build_py["test_lean_build.py (py)"]
    class tests_test_lean_build_py mod;
    tests_test_cli_py["test_cli.py (py)"]
    class tests_test_cli_py mod;
    src_testme_plugin_py["plugin.py (py)"]
    class src_testme_plugin_py mod;
    tests_test_plugin_py["test_plugin.py (py)"]
    class tests_test_plugin_py mod;
    src_testme___init___py["__init__.py (py)"]
    class src_testme___init___py mod;
    tests_test_api_py["test_api.py (py)"]
    class tests_test_api_py mod;
    tests_test_sandbox_py["test_sandbox.py (py)"]
    class tests_test_sandbox_py mod;
    tests_test_determinism_py["test_determinism.py (py)"]
    class tests_test_determinism_py mod;
    conftest_py["conftest.py (py)"]
    class conftest_py mod;
    examples_code_mode_py["code_mode.py (py)"]
    class examples_code_mode_py mod;
    src_testme___main___py["__main__.py (py)"]
    class src_testme___main___py mod;
    src_testme_mcp___main___py["__main__.py (py)"]
    class src_testme_mcp___main___py mod;
    tests_test_audit_py["test_audit.py (py)"]
    class tests_test_audit_py mod;
    tests_test_grounding_py["test_grounding.py (py)"]
    class tests_test_grounding_py mod;
    examples_suma_py["suma.py (py)"]
    class examples_suma_py mod;
    src_testme_mcp___init___py["__init__.py (py)"]
    class src_testme_mcp___init___py mod;
    end
    tests_test_lean_build_py ~~~ tests_test_grounding_py
    src_testme_plugin_py ~~~ examples_suma_py
    tests_test_api_py ~~~ src_testme_mcp___init___py
    examples_code_mode_py -- resolved_imports --> src_testme_api_py
    src_testme___init___py -- resolved_imports --> src_testme_law_py
    src_testme___main___py -- resolved_imports --> src_testme_cli_py
    src_testme_audit___init___py -- resolved_imports --> src_testme_api_py
    src_testme_cli_py -- resolved_imports --> src_testme_sandbox_py
    src_testme_cli_py -- resolved_imports --> src_testme_mcp_server_py
    src_testme_emit___init___py -- resolved_imports --> src_testme_api_py
    src_testme_grounding___init___py -- resolved_imports --> src_testme_api_py
    src_testme_mcp___main___py -- resolved_imports --> src_testme_mcp_server_py
    src_testme_mcp_server_py -- resolved_imports --> src_testme_determinism_py
    src_testme_mcp_server_py -- resolved_imports --> src_testme_sandbox_py
    src_testme_sandbox_py -- resolved_imports --> src_testme_api_py
    src_testme_tir___init___py -- resolved_imports --> src_testme_api_py
    tests_test_cli_py -- resolved_imports --> src_testme_cli_py
    tests_test_mcp_py -- resolved_imports --> src_testme_mcp_server_py
    tests_test_plugin_py -- resolved_imports --> src_testme_law_py
    tests_test_sandbox_py -- resolved_imports --> src_testme_sandbox_py
    ext_sys["sys"]
    class ext_sys ext;
    conftest_py -.->|imports| ext_sys
    ext_pathlib["pathlib"]
    class ext_pathlib ext;
    conftest_py -.->|imports| ext_pathlib
    ext_testme_api["testme.api"]
    class ext_testme_api ext;
    examples_code_mode_py -.->|imports| ext_testme_api
    ext_testme["testme"]
    class ext_testme ext;
    examples_suma_py -.->|imports| ext_testme
    src_testme___init___py -.->|imports| ext_testme
    ext_testme_law["testme.law"]
    class ext_testme_law ext;
    src_testme___init___py -.->|imports| ext_testme_law
    ext_testme_cli["testme.cli"]
    class ext_testme_cli ext;
    src_testme___main___py -.->|imports| ext_testme_cli
    ext___future__["__future__"]
    class ext___future__ ext;
    src_testme_api_py -.->|imports| ext___future__
    ext_functools["functools"]
    class ext_functools ext;
    src_testme_api_py -.->|imports| ext_functools
    ext_os["os"]
    class ext_os ext;
    src_testme_api_py -.->|imports| ext_os
    ext_platform["platform"]
    class ext_platform ext;
    src_testme_api_py -.->|imports| ext_platform
    ext_shutil["shutil"]
    class ext_shutil ext;
    src_testme_api_py -.->|imports| ext_shutil
    ext_subprocess["subprocess"]
    class ext_subprocess ext;
    src_testme_api_py -.->|imports| ext_subprocess
    ext_dataclasses["dataclasses"]
    class ext_dataclasses ext;
    src_testme_api_py -.->|imports| ext_dataclasses
    src_testme_api_py -.->|imports| ext_pathlib
    ext_typing["typing"]
    class ext_typing ext;
    src_testme_api_py -.->|imports| ext_typing
    src_testme_api_py -.->|imports| ext_testme
    ext_testme_tir["testme.tir"]
    class ext_testme_tir ext;
    src_testme_api_py -.->|imports| ext_testme_tir
    ext_testme_audit["testme.audit"]
    class ext_testme_audit ext;
    src_testme_api_py -.->|imports| ext_testme_audit
    ext_testme_grounding["testme.grounding"]
    class ext_testme_grounding ext;
    src_testme_api_py -.->|imports| ext_testme_grounding
    src_testme_api_py -.->|imports| ext_shutil
    src_testme_audit___init___py -.->|imports| ext___future__
    ext_re["re"]
    class ext_re ext;
    src_testme_audit___init___py -.->|imports| ext_re
    src_testme_audit___init___py -.->|imports| ext_dataclasses
    src_testme_audit___init___py -.->|imports| ext_typing
    src_testme_audit___init___py -.->|imports| ext_testme_api
    src_testme_cli_py -.->|imports| ext___future__
    ext_argparse["argparse"]
    class ext_argparse ext;
    src_testme_cli_py -.->|imports| ext_argparse
    ext_json["json"]
    class ext_json ext;
    src_testme_cli_py -.->|imports| ext_json
    src_testme_cli_py -.->|imports| ext_pathlib
    src_testme_cli_py -.->|imports| ext_typing
    src_testme_cli_py -.->|imports| ext_testme
    src_testme_cli_py -.->|imports| ext_testme
    ext_testme_sandbox["testme.sandbox"]
    class ext_testme_sandbox ext;
    src_testme_cli_py -.->|imports| ext_testme_sandbox
    src_testme_cli_py -.->|imports| ext_testme
    ext_testme_mcp_server["testme.mcp.server"]
    class ext_testme_mcp_server ext;
    src_testme_cli_py -.->|imports| ext_testme_mcp_server
    src_testme_determinism_py -.->|imports| ext___future__
    ext_hashlib["hashlib"]
    class ext_hashlib ext;
    src_testme_determinism_py -.->|imports| ext_hashlib
    src_testme_determinism_py -.->|imports| ext_json
    src_testme_determinism_py -.->|imports| ext_platform
    ext_unicodedata["unicodedata"]
    class ext_unicodedata ext;
    src_testme_determinism_py -.->|imports| ext_unicodedata
    src_testme_determinism_py -.->|imports| ext_pathlib
    src_testme_determinism_py -.->|imports| ext_typing
    src_testme_emit___init___py -.->|imports| ext___future__
    src_testme_emit___init___py -.->|imports| ext_dataclasses
    src_testme_emit___init___py -.->|imports| ext_typing
    src_testme_emit___init___py -.->|imports| ext_testme_api
    src_testme_grounding___init___py -.->|imports| ext___future__
```

---

## UML Class Diagram

Auto-generated Mermaid class diagrams from parsed class-level symbols, split into groups of at most 6 classes so each diagram stays readable. Per-module class diagrams with exact members live in `readmenator-apidocs/modules/`.

#### `src/testme/api.py`

```mermaid
classDiagram
  direction LR
  class api_py_TestmeError {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py_Location {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py_Diagnostic {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py_Law {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py_AxiomReport {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py_GroundingReport {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py_TranslationResult {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py_VerifyResult {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
  class api_py__Cache {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +verify(law)
    +check_axioms(lean_src, filename)
    +ground(builtin, n, seed)
    +_set_emitter(emitter)
    +emit(value)
    +export(name)
    +report(receipt)
    +help(topic)
  }
```

#### `src/testme/audit/__init__.py`, `src/testme/emit/__init__.py`, `src/testme/grounding/__init__.py`, `src/testme/law.py`, `src/testme/sandbox.py`

```mermaid
classDiagram
  direction LR
  class __init___py_AxiomReport {
    <<class>>
    +audit_axioms(axioms)
    +audit_lean_source(source, filename)
    +to_json(self)
  }
  class __init___py_EmitResult {
    <<class>>
    +emit_module(tir)
    +to_json(self)
  }
  class __init___py_GroundingReport {
    <<class>>
    +capture(fn, value)
    +differential(left, right, inputs)
    +_int_lists(rng, n)
    +ground_builtin(builtin)
    +to_json(self)
  }
  class law_py_Law {
    <<class>>
    +law()
    +to_api(self)
    +decorate(fn)
    +wrapper()
  }
  class sandbox_py_RunResult {
    <<class>>
    +preflight(code)
    +_environment(home)
    +_limits(memory_mb, cpu_s)
    +_decode(data)
    +run_code(code)
    +to_json(self)
    +add(node, code_name, message)
    +apply()
  }
```

---

## Code Property Graph

Machine-readable Code Property Graph (CPG) in JSON-LD format. This block allows AI agents to parse the full structural graph without additional file reads. Compatible with GraphRAG pipelines.

```json
{"@context": "https://schema.org", "analysis": {"communities": [{"cohesion": 0.833, "id": 0, "label": "src/testme/grounding", "size": 6}, {"cohesion": 0.571, "id": 1, "label": "src/testme: cli", "size": 5}, {"cohesion": 0.6, "id": 2, "label": "src/testme/mcp", "size": 4}, {"cohesion": 1.0, "id": 3, "label": "src/testme: law", "size": 3}], "god_nodes": [{"node_id": "src/testme/api.py", "score": 15.5}, {"node_id": "src/testme/mcp/server.py", "score": 10.3}, {"node_id": "src/testme/cli.py", "score": 9.1}, {"node_id": "src/testme/sandbox.py", "score": 8.9}, {"node_id": "src/testme/law.py", "score": 4.5}, {"node_id": "src/testme/determinism.py", "score": 3.0}, {"node_id": "src/testme/tir/__init__.py", "score": 3.0}, {"node_id": "tests/test_cli.py", "score": 2.8}, {"node_id": "tests/test_sandbox.py", "score": 2.7}, {"node_id": "src/testme/grounding/__init__.py", "score": 2.6}], "surprising_connections": [{"hops": 4, "source": "examples/code_mode.py", "target": "src/testme/__main__.py"}, {"hops": 4, "source": "examples/code_mode.py", "target": "src/testme/determinism.py"}, {"hops": 4, "source": "examples/code_mode.py", "target": "src/testme/mcp/__main__.py"}, {"hops": 4, "source": "examples/code_mode.py", "target": "tests/test_cli.py"}, {"hops": 4, "source": "examples/code_mode.py", "target": "tests/test_mcp.py"}]}, "edges": [{"confidence": "EXTRACTED", "relation": "imports", "source": "conftest.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "conftest.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/code_mode.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/suma.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "testme.law"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__main__.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "functools"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "platform"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.grounding"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "platform"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "unicodedata"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "builtins"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "inspect"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/__main__.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme.determinism"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "mcp.server.mcpserver"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_audit.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_determinism.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_determinism.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_grounding.py", "target": "testme.grounding"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "asyncio"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme.law"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_sandbox.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "examples/code_mode.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/__init__.py", "target": "src/testme/law.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/__main__.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/audit/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cli.py", "target": "src/testme/sandbox.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cli.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/emit/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/grounding/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/__main__.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/server.py", "target": "src/testme/determinism.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/server.py", "target": "src/testme/sandbox.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/sandbox.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/tir/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cli.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_mcp.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_plugin.py", "target": "src/testme/law.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_sandbox.py", "target": "src/testme/sandbox.py"}], "generator": "readmenator", "metadata": {"edge_count": 844, "file_count": 27, "language_count": 1, "symbol_count": 153}, "nodes": [{"id": "conftest.py", "kind": "module", "label": "conftest.py", "language": "py", "sha256": "739676dae6ce8904", "symbol_count": 0, "symbols": []}, {"id": "examples/code_mode.py", "kind": "module", "label": "code_mode.py", "language": "py", "sha256": "c574f203811d7487", "symbol_count": 0, "symbols": []}, {"id": "examples/suma.py", "kind": "module", "label": "suma.py", "language": "py", "sha256": "9fe21c49889cb918", "symbol_count": 2, "symbols": [{"kind": "function", "line": 4, "name": "suma", "signature": "def suma(xs)"}, {"kind": "function", "line": 12, "name": "test_suma_append", "signature": "def test_suma_append(l, r)"}]}, {"id": "src/testme/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "a48cd56e3b981e98", "symbol_count": 0, "symbols": []}, {"id": "src/testme/__main__.py", "kind": "module", "label": "__main__.py", "language": "py", "sha256": "eb9e0acd47368bcf", "symbol_count": 0, "symbols": []}, {"id": "src/testme/api.py", "kind": "module", "label": "api.py", "language": "py", "sha256": "5b2a2a64c59b0204", "symbol_count": 35, "symbols": [{"kind": "class", "line": 35, "name": "TestmeError", "signature": "class TestmeError(Exception)"}, {"kind": "class", "line": 50, "name": "Location", "signature": "class Location"}, {"kind": "class", "line": 60, "name": "Diagnostic", "signature": "class Diagnostic"}, {"kind": "class", "line": 76, "name": "Law", "signature": "class Law"}, {"kind": "class", "line": 92, "name": "AxiomReport", "signature": "class AxiomReport"}, {"kind": "class", "line": 108, "name": "GroundingReport", "signature": "class GroundingReport"}, {"kind": "class", "line": 130, "name": "TranslationResult", "signature": "class TranslationResult"}, {"kind": "class", "line": 148, "name": "VerifyResult", "signature": "class VerifyResult"}, {"kind": "function", "line": 171, "name": "lean_toolchain", "signature": "def lean_toolchain()"}, {"kind": "function", "line": 206, "name": "translate", "signature": "def translate(source, module)"}, {"kind": "function", "line": 223, "name": "verify", "signature": "def verify(law)"}, {"kind": "function", "line": 307, "name": "check_axioms", "signature": "def check_axioms(lean_src, filename)"}, {"kind": "function", "line": 313, "name": "ground", "signature": "def ground(builtin, n, seed)"}, {"kind": "class", "line": 319, "name": "_Cache", "signature": "class _Cache"}, {"kind": "function", "line": 362, "name": "_set_emitter", "signature": "def _set_emitter(emitter)"}, {"kind": "function", "line": 367, "name": "emit", "signature": "def emit(value)"}, {"kind": "function", "line": 374, "name": "export", "signature": "def export(name)"}, {"kind": "function", "line": 382, "name": "report", "signature": "def report(receipt)"}, {"kind": "function", "line": 434, "name": "help", "signature": "def help(topic)"}, {"kind": "method", "line": 36, "name": "__init__", "signature": "def __init__(self, code, message, hint)"}, {"kind": "method", "line": 42, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 55, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 66, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 82, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 98, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 117, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 137, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 155, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 164, "name": "format", "signature": "def format(self)"}, {"kind": "function", "line": 172, "name": "find", "signature": "def find(name)"}, {"kind": "function", "line": 179, "name": "project_dir", "signature": "def project_dir()"}, {"kind": "method", "line": 320, "name": "root", "signature": "def root(self)"}, {"kind": "method", "line": 323, "name": "stats", "signature": "def stats(self)"}, {"kind": "method", "line": 330, "name": "invalidate", "signature": "def invalidate(self)"}, {"kind": "method", "line": 339, "name": "key", "signature": "def key(self)"}]}, {"id": "src/testme/audit/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "91b5502e5a9c39ac", "symbol_count": 4, "symbols": [{"kind": "class", "line": 25, "name": "AxiomReport", "signature": "class AxiomReport"}, {"kind": "function", "line": 40, "name": "audit_axioms", "signature": "def audit_axioms(axioms)"}, {"kind": "function", "line": 54, "name": "audit_lean_source", "signature": "def audit_lean_source(source, filename)"}, {"kind": "method", "line": 31, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/cli.py", "kind": "module", "label": "cli.py", "language": "py", "sha256": "86a4ccd7a3e21bae", "symbol_count": 11, "symbols": [{"kind": "function", "line": 26, "name": "_cmd_version", "signature": "def _cmd_version(args)"}, {"kind": "function", "line": 31, "name": "_cmd_help", "signature": "def _cmd_help(args)"}, {"kind": "function", "line": 36, "name": "_cmd_translate", "signature": "def _cmd_translate(args)"}, {"kind": "function", "line": 53, "name": "_cmd_verify", "signature": "def _cmd_verify(args)"}, {"kind": "function", "line": 63, "name": "_cmd_run", "signature": "def _cmd_run(args)"}, {"kind": "function", "line": 76, "name": "_cmd_audit", "signature": "def _cmd_audit(args)"}, {"kind": "function", "line": 89, "name": "_cmd_ground", "signature": "def _cmd_ground(args)"}, {"kind": "function", "line": 97, "name": "_cmd_cache", "signature": "def _cmd_cache(args)"}, {"kind": "function", "line": 105, "name": "_cmd_mcp", "signature": "def _cmd_mcp(args)"}, {"kind": "function", "line": 114, "name": "build_parser", "signature": "def build_parser()"}, {"kind": "function", "line": 173, "name": "main", "signature": "def main(argv)"}]}, {"id": "src/testme/determinism.py", "kind": "module", "label": "determinism.py", "language": "py", "sha256": "2ad11db334fd3d6f", "symbol_count": 10, "symbols": [{"kind": "function", "line": 13, "name": "nfc", "signature": "def nfc(text)"}, {"kind": "function", "line": 17, "name": "_normalize", "signature": "def _normalize(value)"}, {"kind": "function", "line": 27, "name": "canonical_json", "signature": "def canonical_json(value)"}, {"kind": "function", "line": 37, "name": "canonical_bytes", "signature": "def canonical_bytes(value)"}, {"kind": "function", "line": 41, "name": "sha256_text", "signature": "def sha256_text(text)"}, {"kind": "function", "line": 45, "name": "sha256_file", "signature": "def sha256_file(path)"}, {"kind": "function", "line": 53, "name": "hash_map", "signature": "def hash_map(items)"}, {"kind": "function", "line": 57, "name": "cache_key", "signature": "def cache_key()"}, {"kind": "function", "line": 79, "name": "relative_path", "signature": "def relative_path(path, root)"}, {"kind": "function", "line": 88, "name": "platform_fingerprint", "signature": "def platform_fingerprint()"}]}, {"id": "src/testme/emit/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "5c6797326b91580d", "symbol_count": 3, "symbols": [{"kind": "class", "line": 10, "name": "EmitResult", "signature": "class EmitResult"}, {"kind": "function", "line": 23, "name": "emit_module", "signature": "def emit_module(tir)"}, {"kind": "method", "line": 15, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/grounding/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "02399862908d6cb8", "symbol_count": 6, "symbols": [{"kind": "class", "line": 14, "name": "GroundingReport", "signature": "class GroundingReport"}, {"kind": "function", "line": 35, "name": "capture", "signature": "def capture(fn, value)"}, {"kind": "function", "line": 42, "name": "differential", "signature": "def differential(left, right, inputs)"}, {"kind": "function", "line": 58, "name": "_int_lists", "signature": "def _int_lists(rng, n)"}, {"kind": "function", "line": 78, "name": "ground_builtin", "signature": "def ground_builtin(builtin)"}, {"kind": "method", "line": 23, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/law.py", "kind": "module", "label": "law.py", "language": "py", "sha256": "9d7424ef00b91d44", "symbol_count": 5, "symbols": [{"kind": "class", "line": 17, "name": "Law", "signature": "class Law"}, {"kind": "function", "line": 33, "name": "law", "signature": "def law()"}, {"kind": "method", "line": 24, "name": "to_api", "signature": "def to_api(self)"}, {"kind": "function", "line": 34, "name": "decorate", "signature": "def decorate(fn)"}, {"kind": "function", "line": 44, "name": "wrapper", "signature": "def wrapper()"}]}, {"id": "src/testme/mcp/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "5de3708104e501e7", "symbol_count": 0, "symbols": []}, {"id": "src/testme/mcp/__main__.py", "kind": "module", "label": "__main__.py", "language": "py", "sha256": "6502feef0e44f175", "symbol_count": 0, "symbols": []}, {"id": "src/testme/mcp/server.py", "kind": "module", "label": "server.py", "language": "py", "sha256": "ab1a602d7a057e67", "symbol_count": 3, "symbols": [{"kind": "function", "line": 10, "name": "build_server", "signature": "def build_server()"}, {"kind": "function", "line": 35, "name": "main", "signature": "def main()"}, {"kind": "function", "line": 28, "name": "run", "signature": "def run(code, timeout_s)"}]}, {"id": "src/testme/plugin.py", "kind": "module", "label": "plugin.py", "language": "py", "sha256": "e72f11dc29f6c8cf", "symbol_count": 4, "symbols": [{"kind": "function", "line": 10, "name": "pytest_addoption", "signature": "def pytest_addoption(parser)"}, {"kind": "function", "line": 26, "name": "pytest_configure", "signature": "def pytest_configure(config)"}, {"kind": "function", "line": 32, "name": "pytest_unconfigure", "signature": "def pytest_unconfigure(config)"}, {"kind": "function", "line": 37, "name": "pytest_collection_modifyitems", "signature": "def pytest_collection_modifyitems(config, items)"}]}, {"id": "src/testme/sandbox.py", "kind": "module", "label": "sandbox.py", "language": "py", "sha256": "0a4eb358f66a3312", "symbol_count": 9, "symbols": [{"kind": "class", "line": 80, "name": "RunResult", "signature": "class RunResult"}, {"kind": "function", "line": 101, "name": "preflight", "signature": "def preflight(code)"}, {"kind": "function", "line": 147, "name": "_environment", "signature": "def _environment(home)"}, {"kind": "function", "line": 162, "name": "_limits", "signature": "def _limits(memory_mb, cpu_s)"}, {"kind": "function", "line": 175, "name": "_decode", "signature": "def _decode(data)"}, {"kind": "function", "line": 183, "name": "run_code", "signature": "def run_code(code)"}, {"kind": "method", "line": 89, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 115, "name": "add", "signature": "def add(node, code_name, message)"}, {"kind": "function", "line": 163, "name": "apply", "signature": "def apply()"}]}, {"id": "src/testme/tir/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "9a0862ab1e4567cf", "symbol_count": 10, "symbols": [{"kind": "function", "line": 148, "name": "_location", "signature": "def _location(filename, node)"}, {"kind": "function", "line": 156, "name": "_diagnostic", "signature": "def _diagnostic(filename, node, code, message, hint)"}, {"kind": "function", "line": 160, "name": "_dedupe", "signature": "def _dedupe(diagnostics)"}, {"kind": "function", "line": 171, "name": "_is_law_decorator", "signature": "def _is_law_decorator(node)"}, {"kind": "function", "line": 179, "name": "_check_function", "signature": "def _check_function(node, defined, filename)"}, {"kind": "function", "line": 236, "name": "_check_call", "signature": "def _check_call(node, defined, local_names, filename)"}, {"kind": "function", "line": 277, "name": "_expr", "signature": "def _expr(node)"}, {"kind": "function", "line": 355, "name": "_statement", "signature": "def _statement(node)"}, {"kind": "function", "line": 401, "name": "_function", "signature": "def _function(node)"}, {"kind": "function", "line": 415, "name": "translate_source", "signature": "def translate_source(source, module, filename)"}]}, {"id": "tests/test_api.py", "kind": "module", "label": "test_api.py", "language": "py", "sha256": "a862fdb5b3c9581f", "symbol_count": 14, "symbols": [{"kind": "function", "line": 5, "name": "test_translate_pure_function", "signature": "def test_translate_pure_function()"}, {"kind": "function", "line": 14, "name": "test_translate_from_path", "signature": "def test_translate_from_path(tmp_path)"}, {"kind": "function", "line": 22, "name": "test_reject_impure_builtin", "signature": "def test_reject_impure_builtin()"}, {"kind": "function", "line": 29, "name": "test_reject_foreign_import", "signature": "def test_reject_foreign_import()"}, {"kind": "function", "line": 35, "name": "test_reject_mutation", "signature": "def test_reject_mutation()"}, {"kind": "function", "line": 41, "name": "test_reject_class", "signature": "def test_reject_class()"}, {"kind": "function", "line": 46, "name": "test_reject_syntax_error", "signature": "def test_reject_syntax_error()"}, {"kind": "function", "line": 52, "name": "test_reject_unknown_callable", "signature": "def test_reject_unknown_callable()"}, {"kind": "function", "line": 58, "name": "test_verify_is_structured_and_deterministic", "signature": "def test_verify_is_structured_and_deterministic()"}, {"kind": "function", "line": 69, "name": "test_receipt_shape_matches_schema_contract", "signature": "def test_receipt_shape_matches_schema_contract()"}, {"kind": "function", "line": 85, "name": "test_verify_reports_missing_proof", "signature": "def test_verify_reports_missing_proof()"}, {"kind": "function", "line": 90, "name": "test_check_axioms", "signature": "def test_check_axioms()"}, {"kind": "function", "line": 95, "name": "test_cache_stats", "signature": "def test_cache_stats(tmp_path, monkeypatch)"}, {"kind": "function", "line": 104, "name": "test_help_topics", "signature": "def test_help_topics()"}]}, {"id": "tests/test_audit.py", "kind": "module", "label": "test_audit.py", "language": "py", "sha256": "0610bb8c858fe23c", "symbol_count": 4, "symbols": [{"kind": "function", "line": 4, "name": "test_allowed_axioms", "signature": "def test_allowed_axioms()"}, {"kind": "function", "line": 10, "name": "test_forbidden_axiom", "signature": "def test_forbidden_axiom()"}, {"kind": "function", "line": 17, "name": "test_lean_source_patterns", "signature": "def test_lean_source_patterns()"}, {"kind": "function", "line": 25, "name": "test_lean_source_clean", "signature": "def test_lean_source_clean()"}]}, {"id": "tests/test_cli.py", "kind": "module", "label": "test_cli.py", "language": "py", "sha256": "991fb6e846b03f38", "symbol_count": 8, "symbols": [{"kind": "function", "line": 6, "name": "test_version", "signature": "def test_version(capsys)"}, {"kind": "function", "line": 11, "name": "test_help_topic", "signature": "def test_help_topic(capsys)"}, {"kind": "function", "line": 17, "name": "test_translate_ok", "signature": "def test_translate_ok(tmp_path, capsys)"}, {"kind": "function", "line": 26, "name": "test_translate_rejected", "signature": "def test_translate_rejected(tmp_path, capsys)"}, {"kind": "function", "line": 33, "name": "test_verify_prints_receipt", "signature": "def test_verify_prints_receipt(capsys)"}, {"kind": "function", "line": 40, "name": "test_audit_lean", "signature": "def test_audit_lean(tmp_path, capsys)"}, {"kind": "function", "line": 48, "name": "test_ground_unknown", "signature": "def test_ground_unknown(capsys)"}, {"kind": "function", "line": 54, "name": "test_cache_stats", "signature": "def test_cache_stats(tmp_path, monkeypatch, capsys)"}]}, {"id": "tests/test_determinism.py", "kind": "module", "label": "test_determinism.py", "language": "py", "sha256": "614490539ef06988", "symbol_count": 5, "symbols": [{"kind": "function", "line": 4, "name": "test_canonical_json_sorts_keys_and_normalizes_unicode", "signature": "def test_canonical_json_sorts_keys_and_normalizes_unicode()"}, {"kind": "function", "line": 8, "name": "test_canonical_json_rejects_nan", "signature": "def test_canonical_json_rejects_nan()"}, {"kind": "function", "line": 15, "name": "test_cache_key_is_stable", "signature": "def test_cache_key_is_stable()"}, {"kind": "function", "line": 26, "name": "test_cache_key_changes_with_proof", "signature": "def test_cache_key_changes_with_proof()"}, {"kind": "function", "line": 36, "name": "test_sha256_file", "signature": "def test_sha256_file(tmp_path)"}]}, {"id": "tests/test_grounding.py", "kind": "module", "label": "test_grounding.py", "language": "py", "sha256": "8002b0d9cf6e8d00", "symbol_count": 4, "symbols": [{"kind": "function", "line": 4, "name": "test_differential_detects_divergence", "signature": "def test_differential_detects_divergence()"}, {"kind": "function", "line": 11, "name": "test_ground_without_lean_is_explicit", "signature": "def test_ground_without_lean_is_explicit()"}, {"kind": "function", "line": 17, "name": "test_ground_with_reference_model", "signature": "def test_ground_with_reference_model()"}, {"kind": "function", "line": 23, "name": "test_ground_unknown_builtin", "signature": "def test_ground_unknown_builtin()"}]}, {"id": "tests/test_lean_build.py", "kind": "module", "label": "test_lean_build.py", "language": "py", "sha256": "0e605ef779ec840b", "symbol_count": 2, "symbols": [{"kind": "function", "line": 10, "name": "_lake", "signature": "def _lake()"}, {"kind": "function", "line": 19, "name": "test_lean_library_builds", "signature": "def test_lean_library_builds()"}]}, {"id": "tests/test_mcp.py", "kind": "module", "label": "test_mcp.py", "language": "py", "sha256": "1241d2e3939dba49", "symbol_count": 3, "symbols": [{"kind": "function", "line": 7, "name": "test_single_run_tool", "signature": "def test_single_run_tool()"}, {"kind": "function", "line": 13, "name": "test_run_tool_executes_code_mode", "signature": "def test_run_tool_executes_code_mode()"}, {"kind": "function", "line": 26, "name": "test_run_tool_reports_sandbox_violation", "signature": "def test_run_tool_reports_sandbox_violation()"}]}, {"id": "tests/test_plugin.py", "kind": "module", "label": "test_plugin.py", "language": "py", "sha256": "ef30f4627194c897", "symbol_count": 4, "symbols": [{"kind": "function", "line": 7, "name": "sample_law", "signature": "def sample_law(x)"}, {"kind": "function", "line": 11, "name": "test_metadata", "signature": "def test_metadata()"}, {"kind": "function", "line": 19, "name": "test_skips_without_verify", "signature": "def test_skips_without_verify(monkeypatch)"}, {"kind": "function", "line": 25, "name": "test_verify_mode_without_toolchain_skips", "signature": "def test_verify_mode_without_toolchain_skips(monkeypatch)"}]}, {"id": "tests/test_sandbox.py", "kind": "module", "label": "test_sandbox.py", "language": "py", "sha256": "ecc98abbec23b7d4", "symbol_count": 7, "symbols": [{"kind": "function", "line": 4, "name": "test_run_emits_canonical_value", "signature": "def test_run_emits_canonical_value()"}, {"kind": "function", "line": 10, "name": "test_blocks_open", "signature": "def test_blocks_open()"}, {"kind": "function", "line": 17, "name": "test_blocks_foreign_import", "signature": "def test_blocks_foreign_import()"}, {"kind": "function", "line": 22, "name": "test_blocks_dunder_access", "signature": "def test_blocks_dunder_access()"}, {"kind": "function", "line": 27, "name": "test_user_exception_is_reported", "signature": "def test_user_exception_is_reported()"}, {"kind": "function", "line": 34, "name": "test_syntax_error_is_structured", "signature": "def test_syntax_error_is_structured()"}, {"kind": "function", "line": 40, "name": "test_timeout_is_bounded", "signature": "def test_timeout_is_bounded()"}]}], "type": "CodePropertyGraph", "version": "1.0"}
```

---

## Architecture Reference

### PY (27 files)

#### `conftest.py`
**Path:** `conftest.py`

*No symbols extracted*

#### `code_mode.py`
**Path:** `examples/code_mode.py`

*No symbols extracted*

#### `suma.py`
**Path:** `examples/suma.py`

**Functions:**
- `suma` (line 4) `def suma(xs)`
- `test_suma_append` (line 12) `def test_suma_append(l, r)`

#### `__init__.py`
**Path:** `src/testme/__init__.py`

*No symbols extracted*

#### `__main__.py`
**Path:** `src/testme/__main__.py`

*No symbols extracted*

#### `api.py`
**Path:** `src/testme/api.py`

**Classes:**
- `TestmeError` (line 35) `class TestmeError(Exception)`
- `Location` (line 50) `class Location`
- `Diagnostic` (line 60) `class Diagnostic`
- `Law` (line 76) `class Law`
- `AxiomReport` (line 92) `class AxiomReport`
- `GroundingReport` (line 108) `class GroundingReport`
- `TranslationResult` (line 130) `class TranslationResult`
- `VerifyResult` (line 148) `class VerifyResult`
- `_Cache` (line 319) `class _Cache`

**Functions:**
- `lean_toolchain` (line 171) `def lean_toolchain()`
- `translate` (line 206) `def translate(source, module)`
- `verify` (line 223) `def verify(law)`
- `check_axioms` (line 307) `def check_axioms(lean_src, filename)`
- `ground` (line 313) `def ground(builtin, n, seed)`
- `_set_emitter` (line 362) `def _set_emitter(emitter)`
- `emit` (line 367) `def emit(value)`
- `export` (line 374) `def export(name)`
- `report` (line 382) `def report(receipt)`
- `help` (line 434) `def help(topic)`
- `find` (line 172) `def find(name)`
- `project_dir` (line 179) `def project_dir()`

**Methods:**
- `__init__` (line 36) `def __init__(self, code, message, hint)`
- `to_json` (line 42) `def to_json(self)`
- `to_json` (line 55) `def to_json(self)`
- `to_json` (line 66) `def to_json(self)`
- `to_json` (line 82) `def to_json(self)`
- `to_json` (line 98) `def to_json(self)`
- `to_json` (line 117) `def to_json(self)`
- `to_json` (line 137) `def to_json(self)`
- `to_json` (line 155) `def to_json(self)`
- `format` (line 164) `def format(self)`
- `root` (line 320) `def root(self)`
- `stats` (line 323) `def stats(self)`
- `invalidate` (line 330) `def invalidate(self)`
- `key` (line 339) `def key(self)`

#### `__init__.py`
**Path:** `src/testme/audit/__init__.py`

**Classes:**
- `AxiomReport` (line 25) `class AxiomReport`

**Functions:**
- `audit_axioms` (line 40) `def audit_axioms(axioms)`
- `audit_lean_source` (line 54) `def audit_lean_source(source, filename)`

**Methods:**
- `to_json` (line 31) `def to_json(self)`

#### `cli.py`
**Path:** `src/testme/cli.py`

**Functions:**
- `_cmd_version` (line 26) `def _cmd_version(args)`
- `_cmd_help` (line 31) `def _cmd_help(args)`
- `_cmd_translate` (line 36) `def _cmd_translate(args)`
- `_cmd_verify` (line 53) `def _cmd_verify(args)`
- `_cmd_run` (line 63) `def _cmd_run(args)`
- `_cmd_audit` (line 76) `def _cmd_audit(args)`
- `_cmd_ground` (line 89) `def _cmd_ground(args)`
- `_cmd_cache` (line 97) `def _cmd_cache(args)`
- `_cmd_mcp` (line 105) `def _cmd_mcp(args)`
- `build_parser` (line 114) `def build_parser()`
- `main` (line 173) `def main(argv)`

#### `determinism.py`
**Path:** `src/testme/determinism.py`

**Functions:**
- `nfc` (line 13) `def nfc(text)`
- `_normalize` (line 17) `def _normalize(value)`
- `canonical_json` (line 27) `def canonical_json(value)`
- `canonical_bytes` (line 37) `def canonical_bytes(value)`
- `sha256_text` (line 41) `def sha256_text(text)`
- `sha256_file` (line 45) `def sha256_file(path)`
- `hash_map` (line 53) `def hash_map(items)`
- `cache_key` (line 57) `def cache_key()`
- `relative_path` (line 79) `def relative_path(path, root)`
- `platform_fingerprint` (line 88) `def platform_fingerprint()`

#### `__init__.py`
**Path:** `src/testme/emit/__init__.py`

**Classes:**
- `EmitResult` (line 10) `class EmitResult`

**Functions:**
- `emit_module` (line 23) `def emit_module(tir)`

**Methods:**
- `to_json` (line 15) `def to_json(self)`

#### `__init__.py`
**Path:** `src/testme/grounding/__init__.py`

**Classes:**
- `GroundingReport` (line 14) `class GroundingReport`

**Functions:**
- `capture` (line 35) `def capture(fn, value)`
- `differential` (line 42) `def differential(left, right, inputs)`
- `_int_lists` (line 58) `def _int_lists(rng, n)`
- `ground_builtin` (line 78) `def ground_builtin(builtin)`

**Methods:**
- `to_json` (line 23) `def to_json(self)`

#### `law.py`
**Path:** `src/testme/law.py`

**Classes:**
- `Law` (line 17) `class Law`

**Functions:**
- `law` (line 33) `def law()`
- `decorate` (line 34) `def decorate(fn)`
- `wrapper` (line 44) `def wrapper()`

**Methods:**
- `to_api` (line 24) `def to_api(self)`

#### `__init__.py`
**Path:** `src/testme/mcp/__init__.py`

*No symbols extracted*

#### `__main__.py`
**Path:** `src/testme/mcp/__main__.py`

*No symbols extracted*

#### `server.py`
**Path:** `src/testme/mcp/server.py`

**Functions:**
- `build_server` (line 10) `def build_server()`
- `main` (line 35) `def main()`
- `run` (line 28) `def run(code, timeout_s)`

#### `plugin.py`
**Path:** `src/testme/plugin.py`

**Functions:**
- `pytest_addoption` (line 10) `def pytest_addoption(parser)`
- `pytest_configure` (line 26) `def pytest_configure(config)`
- `pytest_unconfigure` (line 32) `def pytest_unconfigure(config)`
- `pytest_collection_modifyitems` (line 37) `def pytest_collection_modifyitems(config, items)`

#### `sandbox.py`
**Path:** `src/testme/sandbox.py`

**Classes:**
- `RunResult` (line 80) `class RunResult`

**Functions:**
- `preflight` (line 101) `def preflight(code)`
- `_environment` (line 147) `def _environment(home)`
- `_limits` (line 162) `def _limits(memory_mb, cpu_s)`
- `_decode` (line 175) `def _decode(data)`
- `run_code` (line 183) `def run_code(code)`
- `add` (line 115) `def add(node, code_name, message)`
- `apply` (line 163) `def apply()`

**Methods:**
- `to_json` (line 89) `def to_json(self)`

#### `__init__.py`
**Path:** `src/testme/tir/__init__.py`

**Functions:**
- `_location` (line 148) `def _location(filename, node)`
- `_diagnostic` (line 156) `def _diagnostic(filename, node, code, message, hint)`
- `_dedupe` (line 160) `def _dedupe(diagnostics)`
- `_is_law_decorator` (line 171) `def _is_law_decorator(node)`
- `_check_function` (line 179) `def _check_function(node, defined, filename)`
- `_check_call` (line 236) `def _check_call(node, defined, local_names, filename)`
- `_expr` (line 277) `def _expr(node)`
- `_statement` (line 355) `def _statement(node)`
- `_function` (line 401) `def _function(node)`
- `translate_source` (line 415) `def translate_source(source, module, filename)`

#### `test_api.py`
**Path:** `tests/test_api.py`

**Functions:**
- `test_translate_pure_function` (line 5) `def test_translate_pure_function()`
- `test_translate_from_path` (line 14) `def test_translate_from_path(tmp_path)`
- `test_reject_impure_builtin` (line 22) `def test_reject_impure_builtin()`
- `test_reject_foreign_import` (line 29) `def test_reject_foreign_import()`
- `test_reject_mutation` (line 35) `def test_reject_mutation()`
- `test_reject_class` (line 41) `def test_reject_class()`
- `test_reject_syntax_error` (line 46) `def test_reject_syntax_error()`
- `test_reject_unknown_callable` (line 52) `def test_reject_unknown_callable()`
- `test_verify_is_structured_and_deterministic` (line 58) `def test_verify_is_structured_and_deterministic()`
- `test_receipt_shape_matches_schema_contract` (line 69) `def test_receipt_shape_matches_schema_contract()`
- `test_verify_reports_missing_proof` (line 85) `def test_verify_reports_missing_proof()`
- `test_check_axioms` (line 90) `def test_check_axioms()`
- `test_cache_stats` (line 95) `def test_cache_stats(tmp_path, monkeypatch)`
- `test_help_topics` (line 104) `def test_help_topics()`

#### `test_audit.py`
**Path:** `tests/test_audit.py`

**Functions:**
- `test_allowed_axioms` (line 4) `def test_allowed_axioms()`
- `test_forbidden_axiom` (line 10) `def test_forbidden_axiom()`
- `test_lean_source_patterns` (line 17) `def test_lean_source_patterns()`
- `test_lean_source_clean` (line 25) `def test_lean_source_clean()`

#### `test_cli.py`
**Path:** `tests/test_cli.py`

**Functions:**
- `test_version` (line 6) `def test_version(capsys)`
- `test_help_topic` (line 11) `def test_help_topic(capsys)`
- `test_translate_ok` (line 17) `def test_translate_ok(tmp_path, capsys)`
- `test_translate_rejected` (line 26) `def test_translate_rejected(tmp_path, capsys)`
- `test_verify_prints_receipt` (line 33) `def test_verify_prints_receipt(capsys)`
- `test_audit_lean` (line 40) `def test_audit_lean(tmp_path, capsys)`
- `test_ground_unknown` (line 48) `def test_ground_unknown(capsys)`
- `test_cache_stats` (line 54) `def test_cache_stats(tmp_path, monkeypatch, capsys)`

#### `test_determinism.py`
**Path:** `tests/test_determinism.py`

**Functions:**
- `test_canonical_json_sorts_keys_and_normalizes_unicode` (line 4) `def test_canonical_json_sorts_keys_and_normalizes_unicode()`
- `test_canonical_json_rejects_nan` (line 8) `def test_canonical_json_rejects_nan()`
- `test_cache_key_is_stable` (line 15) `def test_cache_key_is_stable()`
- `test_cache_key_changes_with_proof` (line 26) `def test_cache_key_changes_with_proof()`
- `test_sha256_file` (line 36) `def test_sha256_file(tmp_path)`

#### `test_grounding.py`
**Path:** `tests/test_grounding.py`

**Functions:**
- `test_differential_detects_divergence` (line 4) `def test_differential_detects_divergence()`
- `test_ground_without_lean_is_explicit` (line 11) `def test_ground_without_lean_is_explicit()`
- `test_ground_with_reference_model` (line 17) `def test_ground_with_reference_model()`
- `test_ground_unknown_builtin` (line 23) `def test_ground_unknown_builtin()`

#### `test_lean_build.py`
**Path:** `tests/test_lean_build.py`

**Functions:**
- `_lake` (line 10) `def _lake()`
- `test_lean_library_builds` (line 19) `def test_lean_library_builds()`

#### `test_mcp.py`
**Path:** `tests/test_mcp.py`

**Functions:**
- `test_single_run_tool` (line 7) `def test_single_run_tool()`
- `test_run_tool_executes_code_mode` (line 13) `def test_run_tool_executes_code_mode()`
- `test_run_tool_reports_sandbox_violation` (line 26) `def test_run_tool_reports_sandbox_violation()`

#### `test_plugin.py`
**Path:** `tests/test_plugin.py`

**Functions:**
- `sample_law` (line 7) `def sample_law(x)`
- `test_metadata` (line 11) `def test_metadata()`
- `test_skips_without_verify` (line 19) `def test_skips_without_verify(monkeypatch)`
- `test_verify_mode_without_toolchain_skips` (line 25) `def test_verify_mode_without_toolchain_skips(monkeypatch)`

#### `test_sandbox.py`
**Path:** `tests/test_sandbox.py`

**Functions:**
- `test_run_emits_canonical_value` (line 4) `def test_run_emits_canonical_value()`
- `test_blocks_open` (line 10) `def test_blocks_open()`
- `test_blocks_foreign_import` (line 17) `def test_blocks_foreign_import()`
- `test_blocks_dunder_access` (line 22) `def test_blocks_dunder_access()`
- `test_user_exception_is_reported` (line 27) `def test_user_exception_is_reported()`
- `test_syntax_error_is_structured` (line 34) `def test_syntax_error_is_structured()`
- `test_timeout_is_bounded` (line 40) `def test_timeout_is_bounded()`
