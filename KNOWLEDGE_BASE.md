# Polyglot Codebase Knowledge Graph

> Generated offline by **readmenator**. 44 files, 445 symbols, 214 imports. Supports C, C++, Python, Go, Rust, JS/TS, Java, C#, Shell, PHP, Dart, GDScript, Nim, ASM, Ruby, Swift, Kotlin, Scala, Lua, Elixir.
> No LLMs. No tokens. Pure static analysis. See more [here](https://github.com/grisuno/ReadMenator)

**Start here:** Statistics Dashboard for scope, God Nodes for blast radius, Architecture Reference for per-file API. Agents: prefer `readmenator-agent/INDEX.md` + `SYMBOLS.md`.

**Wiki:** prefer `readmenator-wiki/index.md` for progressive disclosure: one synthesis page per community, `connections.json` with EXTRACTED vs INFERRED confidence, `queries.md` log, `REPORT.md` audit.

**Confidence:** EXTRACTED = parsed from source, INFERRED = heuristic bridge, AMBIGUOUS = reported, never hidden. See `readmenator-wiki/REPORT.md`.

**Total Files Parsed:** 44 | **Total Symbols Extracted:** 445 | **Total Imports:** 214
 | **Resolved Imports:** 41

<!-- ranking_model: v1.0 | weights: {ppr:0.45,auth:0.2,test:0.15,doc:0.1,fresh:0.1} | alpha:0.85 | commit:bc0a0b3 | date:2026-07-18 -->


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
14. [Dependency Cycles](#dependency-cycles)
15. [Change Impact Analysis](#change-impact-analysis)
16. [Architecture Violations](#architecture-violations)
17. [Suggested Linting Rules](#suggested-linting-rules)
18. [Concept Graph](#concept-graph)
19. [Orphans](#orphans)
20. [Query Recipes](#query-recipes)
21. [Structural Knowledge Map](#structural-knowledge-map)
22. [UML Class Diagram](#uml-class-diagram)
23. [Code Property Graph](#code-property-graph)
24. [Architecture Reference](#architecture-reference)
    - [PY (44 files)](#py-44-files)

---

## Statistics Dashboard

| Metric | Value |
|--------|-------|
| Total Files | 44 |
| Total Symbols | 445 |
| Total Imports | 214 |
| Call Edges | 2206 |
| Inheritance Edges | 3 |
| Languages | 1 |
| Avg Symbols/File | 10.1 |
| Avg Imports/File | 4.9 |
| Resolved Imports | 41 |

### Top Files by Import Count (Fan-Out)

| File | Imports | Symbols | Language |
|------|---------|---------|----------|
| `api.py` | 23 | 42 | py |
| `kernel.py` | 13 | 22 | py |
| `sandbox.py` | 13 | 9 | py |
| `law.py` | 11 | 5 | py |
| `cli.py` | 10 | 13 | py |
| `__init__.py` | 9 | 13 | py |
| `__init__.py` | 9 | 13 | py |
| `release_gate.py` | 8 | 2 | py |
| `__init__.py` | 8 | 13 | py |
| `test_redteam.py` | 8 | 15 | py |

---

## Architectural Layers

Auto-detected from path patterns, naming conventions, and imported frameworks.

| Layer | Files |
|-------|-------|
| testing | 39 |
| utility | 4 |
| presentation | 1 |

### testing

- `conftest.py` (py, 0 symbols)
- `__init__.py` (py, 0 symbols)
- `__main__.py` (py, 0 symbols)
- `__init__.py` (py, 5 symbols)
- `badge.py` (py, 4 symbols)
- `__init__.py` (py, 46 symbols)
- `cli.py` (py, 13 symbols)
- `determinism.py` (py, 10 symbols)
- `__init__.py` (py, 26 symbols)
- `__init__.py` (py, 13 symbols)
- `kernel.py` (py, 22 symbols)
- `law.py` (py, 5 symbols)
- `__init__.py` (py, 0 symbols)
- `__main__.py` (py, 0 symbols)
- `server.py` (py, 3 symbols)
- *... and 24 more*

### utility

- `code_mode.py` (py, 0 symbols)
- `suma.py` (py, 3 symbols)
- `total.py` (py, 6 symbols)
- `release_gate.py` (py, 2 symbols)

### presentation

- `api.py` (py, 42 symbols)

---

## Architecture Overview

3 components stacked in 1 dependency tiers (weighted Eades-Lin-Smyth ordering: arrows point from dependent to dependency, top to bottom). Labels are import counts, thick arrows the top quartile; 0 transitively implied edges are omitted. Dashed red arrows are upward dependencies: the smallest set of imports that closes every cycle and breaks the layering. Cyan components hold entry points. Interactive version: `readmenator-apidocs/index.html#/flows`.

```mermaid
flowchart TB
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    subgraph lane_0["Tier 1"]
        direction LR
        n_d_examples["examples<br/>2 files, 9 symbols<br/>Core / utility"]:::default
        n_c1["src/testme: cli<br/>1 files, 2 symbols<br/>Core / utility"]:::default
        n_c0["src/testme: __init__<br/>2 files, 42 symbols<br/>Presentation / entry"]:::default
    end
```

---

## Execution Flows

Entry points are scored from `__main__` guards, `main` functions, entry-style names and files, and call-graph sources. Each flow walks resolved calls in call-site order (depth <= 4, <= 40 steps); numbers give the call order, dashed arrows revisit an already expanded callee, red arrows are recursion. Interactive version with zoom and per-node docs: `readmenator-apidocs/index.html#/flows`.

### `cli.main`

`src/testme/cli.py:216`, score 9: entry-style name `main`; defined in entry file `cli.py`; called from the `__main__` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_src_testme_cli_py__main["cli.main<br/>cli.py:216"]:::entry
    n_src_testme_cli_py__build_parser["cli.build_parser<br/>cli.py:141"]:::default
    n_src_testme_cli_py__main -->|"1"| n_src_testme_cli_py__build_parser
```

### `server.main`

`src/testme/mcp/server.py:36`, score 9: entry-style name `main`; defined in entry file `server.py`; called from the `__main__` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_src_testme_mcp_server_py__main["server.main<br/>server.py:36"]:::entry
    n_src_testme_mcp_server_py__build_server["server.build_server<br/>server.py:10"]:::default
    n_src_testme_mcp_server_py__main -->|"1"| n_src_testme_mcp_server_py__build_server
```

### `release_gate (__main__)`

`scripts/release_gate.py:59`, score 8: `if __name__ == "__main__"` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_scripts_release_gate_py___main_["release_gate (__main__)<br/>release_gate.py"]:::entry
    n_scripts_release_gate_py__main["release_gate.main<br/>release_gate.py:30"]:::default
    n_scripts_release_gate_py__lean_build["release_gate.lean_build<br/>release_gate.py:14"]:::default
    n_src_testme_mcp_server_py__build_server["server.build_server<br/>server.py:10"]:::external
    n_src_testme_api_py__verify["api.verify<br/>api.py:305"]:::external
    n_src_testme_api_py__Diagnostic["api.Diagnostic<br/>api.py:66"]:::external
    n_src_testme_api_py__lean_toolchain["api.lean_toolchain<br/>api.py:179"]:::external
    n_src_testme_api_py__find["api.find<br/>api.py:180"]:::external
    n_src_testme_api_py__project_dir["api.project_dir<br/>api.py:187"]:::external
    n_src_testme_api_py___law_closure["api._law_closure<br/>Keep only the functions the law reaches#59; None...<br/>api.py:264"]:::external
    n_src_testme_api_py___law_roots["api._law_roots<br/>api.py:251"]:::external
    n_src_testme_api_py__translate["api.translate<br/>api.py:217"]:::external
    n_src_testme_emit___init___py__emit_module["__init__.emit_module<br/>__init__.py:584"]:::external
    n_src_testme_emit___init___py__EmitResult["__init__.EmitResult<br/>__init__.py:51"]:::external
    n_src_testme_emit___init___py___function["__init__._function<br/>__init__.py:478"]:::external
    n_src_testme_emit___init___py__emit_law["__init__.emit_law<br/>Emit #96;requires#96;/#96;ensures#96; definitions and the...<br/>__init__.py:504"]:::external
    n_src_testme_emit___init___py__law_ident["__init__.law_ident<br/>__init__.py:486"]:::external
    n_src_testme_tir___init___py__translate_expression["__init__.translate_expression<br/>Parse one Python expression into TIR, or reje...<br/>__init__.py:451"]:::external
    n_src_testme_audit___init___py__audit_proof["__init__.audit_proof<br/>Reject command-level escapes in a proof: it m...<br/>__init__.py:20"]:::external
    n_src_testme_emit___init___py___law_def["__init__._law_def<br/>__init__.py:490"]:::external
    n_src_testme_emit___init___py___name["__init__._name<br/>__init__.py:92"]:::external
    n_src_testme_emit___init___py___proof_block["__init__._proof_block<br/>__init__.py:499"]:::external
    n_src_testme_kernel_py__check_source["kernel.check_source<br/>Elaborate #96;source#96; and, when #96;theorem#96; is giv...<br/>kernel.py:257"]:::external
    n_src_testme_audit___init___py__audit_lean_source["__init__.audit_lean_source<br/>__init__.py:81"]:::external
    n_src_testme_kernel_py__KernelResult["kernel.KernelResult<br/>kernel.py:48"]:::external
    n_src_testme_kernel_py___run_lean["kernel._run_lean<br/>kernel.py:147"]:::external
    n_src_testme_kernel_py___toolchain_missing["kernel._toolchain_missing<br/>kernel.py:186"]:::external
    n_src_testme_kernel_py___exhausted["kernel._exhausted<br/>kernel.py:203"]:::external
    n_src_testme_kernel_py___parse_errors["kernel._parse_errors<br/>kernel.py:113"]:::external
    n_src_testme_kernel_py___with_strict_options["kernel._with_strict_options<br/>kernel.py:104"]:::external
    n_src_testme_kernel_py___audit["kernel._audit<br/>kernel.py:220"]:::external
    n_src_testme_api_py__to_json_89["api.Law.to_json<br/>api.py:89"]:::external
    n_src_testme_api_py__VerifyResult["api.VerifyResult<br/>api.py:156"]:::external
    n_scripts_release_gate_py___main_ -->|"1"| n_scripts_release_gate_py__main
    n_scripts_release_gate_py__main -->|"1"| n_scripts_release_gate_py__lean_build
    n_scripts_release_gate_py__main -->|"2"| n_src_testme_mcp_server_py__build_server
    n_scripts_release_gate_py__main -->|"3"| n_src_testme_api_py__verify
    n_src_testme_api_py__verify -->|"1"| n_src_testme_api_py__Diagnostic
    n_src_testme_api_py__verify -->|"2"| n_src_testme_api_py__lean_toolchain
    n_src_testme_api_py__lean_toolchain -->|"1"| n_src_testme_api_py__find
    n_src_testme_api_py__lean_toolchain -->|"2"| n_src_testme_api_py__project_dir
    n_src_testme_api_py__verify -->|"3"| n_src_testme_api_py___law_closure
    n_src_testme_api_py___law_closure -->|"1"| n_src_testme_api_py___law_roots
    n_src_testme_api_py__verify -->|"4"| n_src_testme_api_py__translate
    n_src_testme_api_py__verify -->|"5"| n_src_testme_emit___init___py__emit_module
    n_src_testme_emit___init___py__emit_module -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_emit___init___py__emit_module -->|"1"| n_src_testme_emit___init___py__EmitResult
    n_src_testme_emit___init___py__emit_module -->|"2"| n_src_testme_emit___init___py___function
    n_src_testme_api_py__verify -->|"6"| n_src_testme_emit___init___py__emit_law
    n_src_testme_emit___init___py__emit_law -->|"1"| n_src_testme_emit___init___py__law_ident
    n_src_testme_emit___init___py__emit_law -->|"2"| n_src_testme_tir___init___py__translate_expression
    n_src_testme_emit___init___py__emit_law -->|"3"| n_src_testme_emit___init___py__EmitResult
    n_src_testme_emit___init___py__emit_law -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_emit___init___py__emit_law -->|"4"| n_src_testme_audit___init___py__audit_proof
    n_src_testme_emit___init___py__emit_law -->|"5"| n_src_testme_emit___init___py___law_def
    n_src_testme_emit___init___py__emit_law -->|"6"| n_src_testme_emit___init___py___name
    n_src_testme_emit___init___py__emit_law -->|"7"| n_src_testme_emit___init___py___proof_block
    n_src_testme_api_py__verify -->|"7"| n_src_testme_kernel_py__check_source
    n_src_testme_kernel_py__check_source -->|"1"| n_src_testme_audit___init___py__audit_lean_source
    n_src_testme_kernel_py__check_source -->|"2"| n_src_testme_kernel_py__KernelResult
    n_src_testme_kernel_py__check_source -->|"3"| n_src_testme_kernel_py___run_lean
    n_src_testme_kernel_py__check_source -->|"4"| n_src_testme_kernel_py___toolchain_missing
    n_src_testme_kernel_py__check_source -->|"5"| n_src_testme_kernel_py___exhausted
    n_src_testme_kernel_py__check_source -->|"6"| n_src_testme_kernel_py___parse_errors
    n_src_testme_kernel_py__check_source -->|"7"| n_src_testme_kernel_py___with_strict_options
    n_src_testme_kernel_py__check_source -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_kernel_py__check_source -->|"8"| n_src_testme_kernel_py___audit
    n_src_testme_api_py__verify -->|"8"| n_src_testme_emit___init___py__law_ident
    n_src_testme_emit___init___py__law_ident -->|"1"| n_src_testme_emit___init___py___name
    n_src_testme_api_py__verify -->|"9"| n_src_testme_api_py__to_json_89
    n_src_testme_api_py__verify -->|"10"| n_src_testme_api_py__VerifyResult
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_scripts_release_gate_py as release_gate.py
    participant p_src_testme_mcp_server_py as server.py
    participant p_src_testme_api_py as api.py
    participant p_src_testme_emit___init___py as __init__.py
    participant p_src_testme_tir___init___py as __init__.py
    participant p_src_testme_audit___init___py as __init__.py
    participant p_src_testme_kernel_py as kernel.py
    p_scripts_release_gate_py->>p_src_testme_mcp_server_py: build_server()
    p_scripts_release_gate_py->>p_src_testme_api_py: verify()
    p_src_testme_api_py->>p_src_testme_emit___init___py: emit_module()
    p_src_testme_api_py->>p_src_testme_emit___init___py: emit_law()
    p_src_testme_emit___init___py->>p_src_testme_tir___init___py: translate_expression()
    p_src_testme_emit___init___py->>p_src_testme_audit___init___py: audit_proof()
    p_src_testme_api_py->>p_src_testme_kernel_py: check_source()
    p_src_testme_kernel_py->>p_src_testme_audit___init___py: audit_lean_source()
    p_src_testme_api_py->>p_src_testme_emit___init___py: law_ident()
```

---

## Ranked Context

Files ranked by composite score for the current query context. The ranking combines Personalized PageRank (query relevance), global authority, test coverage, documentation coverage, and code freshness. Model: v1.0.

| Rank | File | Composite | PPR | Authority | Test | Doc |
|------|------|-----------|-----|-----------|------|-----|
| 1 | `api.py` | 0.2248 | 0.3239 | 0.3239 | 0.00 | 0.14 |
| 2 | `kernel.py` | 0.1801 | 0.2491 | 0.2491 | 0.00 | 0.18 |
| 3 | `badge.py` | 0.0795 | 0.0839 | 0.0839 | 0.00 | 0.25 |
| 4 | `release_gate.py` | 0.0553 | 0.0081 | 0.0081 | 0.00 | 0.50 |
| 5 | `sandbox.py` | 0.0268 | 0.0412 | 0.0412 | 0.00 | 0.00 |
| 6 | `server.py` | 0.0235 | 0.0362 | 0.0362 | 0.00 | 0.00 |
| 7 | `test_examples.py` | 0.0219 | 0.0081 | 0.0081 | 0.00 | 0.17 |
| 8 | `test_emit.py` | 0.0196 | 0.0081 | 0.0081 | 0.00 | 0.14 |
| 9 | `__init__.py` | 0.0177 | 0.0081 | 0.0081 | 0.00 | 0.20 |
| 10 | `cli.py` | 0.0165 | 0.0254 | 0.0254 | 0.00 | 0.00 |

**Query anchors:** tests/test_audit.py

---

## God Nodes

Most architecturally central files ranked by combined import/export degree and symbol richness.

| File | Score | Connections | PageRank |
|------|-------|-------------|----------|
| `api.py` | 32.2 | | 0.3239 |
| `kernel.py` | 16.2 | | 0.2491 |
| `server.py` | 12.3 | | 0.0362 |
| `cli.py` | 11.3 | | 0.0254 |
| `sandbox.py` | 8.9 | | 0.0412 |
| `__init__.py` | 6.6 | | 0.0000 |
| `test_cfront_oracle.py` | 5.4 | | 0.0000 |
| `__init__.py` | 5.3 | | 0.0000 |
| `__init__.py` | 4.6 | | 0.0000 |
| `law.py` | 4.5 | | 0.0000 |

---

## Community Analysis

Files grouped by import-based community detection. Cohesion measures how tightly connected each community is internally.

### src/testme: __init__ (Cohesion: 0.73)

**12 files** in this community:

- `code_mode.py` (py, 0 symbols)
- `api.py` (py, 42 symbols)
- `__init__.py` (py, 5 symbols)
- `badge.py` (py, 4 symbols)
- `__init__.py` (py, 46 symbols)
- `__init__.py` (py, 26 symbols)
- `__init__.py` (py, 13 symbols)
- `__init__.py` (py, 13 symbols)
- `__init__.py` (py, 12 symbols)
- `test_badge.py` (py, 6 symbols)
- `test_cfront.py` (py, 11 symbols)
- `test_emit.py` (py, 7 symbols)

### src/testme: cli (Cohesion: 0.92)

**10 files** in this community:

- `release_gate.py` (py, 2 symbols)
- `__main__.py` (py, 0 symbols)
- `cli.py` (py, 13 symbols)
- `determinism.py` (py, 10 symbols)
- `__main__.py` (py, 0 symbols)
- `server.py` (py, 3 symbols)
- `sandbox.py` (py, 9 symbols)
- `test_cli.py` (py, 9 symbols)
- `test_mcp.py` (py, 3 symbols)
- `test_sandbox.py` (py, 8 symbols)

### src/testme/grounding (Cohesion: 0.67)

**7 files** in this community:

- `__init__.py` (py, 13 symbols)
- `kernel.py` (py, 22 symbols)
- `test_cfront_oracle.py` (py, 14 symbols)
- `test_examples.py` (py, 6 symbols)
- `test_grounding.py` (py, 10 symbols)
- `test_kernel.py` (py, 18 symbols)
- `test_redteam.py` (py, 15 symbols)

### src/testme: law (Cohesion: 1.00)

**3 files** in this community:

- `__init__.py` (py, 0 symbols)
- `law.py` (py, 5 symbols)
- `test_plugin.py` (py, 19 symbols)

---

## Surprising Connections

Files in different communities connected through 3+ indirect hops.

- `release_gate.py` <-> `test_badge.py` (5 hops, across 2 communities)
- `release_gate.py` <-> `test_examples.py` (5 hops, across 3 communities)
- `release_gate.py` <-> `test_grounding.py` (5 hops, across 3 communities)
- `release_gate.py` <-> `test_kernel.py` (5 hops, across 3 communities)
- `release_gate.py` <-> `test_redteam.py` (5 hops, across 3 communities)

---

## Suggested Questions

Auto-generated exploration prompts based on graph structure:

- What does api.py depend on, and what depends on it? (14 connections)
- What does kernel.py depend on, and what depends on it? (7 connections)
- What does server.py depend on, and what depends on it? (6 connections)
- How are the 12 files in 'src/testme: __init__' related to each other?
- Why are release_gate.py and test_badge.py connected through 5 hops across 2 communities?

---

## Force-Graph Explorer

Heterogeneous explorer payload (files, communities, layers, externals) rendered with force-graph physics, stable family colors, log2 node sizing, and convex-hull community overlays. Open `readmenator-maps/graph-force.html` (linked from the maps gallery) or run `explorer`.

- Nodes: 87 (community: 4, external: 36, file: 44, layer: 3)
- Edges: 290

---

## Corpus Analytics

Attribution funnel and distributions for the explorer dashboard.

- Files: 44 | With symbols: 38 | Attributed: 32 | God nodes: 10 | Symbols: 445

- Layer `testing`: 39 files
- Layer `utility`: 4 files
- Layer `presentation`: 1 files

- Language `py`: 44 files

---

## Taint Propagation Map

Taint analysis traces how dangerous imports propagate through the codebase via transitive dependencies. Source files import dangerous modules directly; sink files receive the danger indirectly.

**Taint Sources:** 4 | **Taint Sinks:** 9 | **Propagation Paths:** 20

- `release_gate.py` imports `subprocess` (0 hop to `release_gate.py`) [high]
  Path: release_gate.py
- `release_gate.py` imports `subprocess` (1 hop to `server.py`) [high]
  Path: release_gate.py -> server.py
- `release_gate.py` imports `subprocess` (1 hop to `cli.py`) [high]
  Path: release_gate.py -> cli.py
- `release_gate.py` imports `subprocess` (2 hops to `sandbox.py`) [high]
  Path: release_gate.py -> server.py -> sandbox.py
- `release_gate.py` imports `subprocess` (2 hops to `determinism.py`) [high]
  Path: release_gate.py -> server.py -> determinism.py
- `release_gate.py` imports `subprocess` (3 hops to `api.py`) [high]
  Path: release_gate.py -> server.py -> sandbox.py -> api.py
- `release_gate.py` imports `subprocess` (4 hops to `kernel.py`) [high]
  Path: release_gate.py -> server.py -> sandbox.py -> api.py -> kernel.py
- `release_gate.py` imports `subprocess` (4 hops to `badge.py`) [high]
  Path: release_gate.py -> server.py -> sandbox.py -> api.py -> badge.py
- `api.py` imports `subprocess` (0 hop to `api.py`) [high]
  Path: api.py
- `api.py` imports `subprocess` (1 hop to `kernel.py`) [high]
  Path: api.py -> kernel.py
- `api.py` imports `subprocess` (1 hop to `badge.py`) [high]
  Path: api.py -> badge.py
- `api.py` imports `subprocess` (2 hops to `api.py`) [high]
  Path: api.py -> kernel.py -> api.py
- `kernel.py` imports `subprocess` (0 hop to `kernel.py`) [high]
  Path: kernel.py
- `kernel.py` imports `subprocess` (1 hop to `api.py`) [high]
  Path: kernel.py -> api.py
- `kernel.py` imports `subprocess` (2 hops to `kernel.py`) [high]
  Path: kernel.py -> api.py -> kernel.py
- `kernel.py` imports `subprocess` (2 hops to `badge.py`) [high]
  Path: kernel.py -> api.py -> badge.py
- `__init__.py` imports `subprocess` (0 hop to `__init__.py`) [high]
  Path: __init__.py
- `__init__.py` imports `subprocess` (1 hop to `api.py`) [high]
  Path: __init__.py -> api.py
- `__init__.py` imports `subprocess` (2 hops to `kernel.py`) [high]
  Path: __init__.py -> api.py -> kernel.py
- `__init__.py` imports `subprocess` (2 hops to `badge.py`) [high]
  Path: __init__.py -> api.py -> badge.py

---

## Hotspot Analysis

Files ranked by combined complexity (symbol count) and centrality (connection count). High-scoring files are architecturally critical and may need refactoring attention.

| File | Complexity | Centrality | Combined | Symbols | Connections |
|------|-----------|------------|----------|---------|-------------|
| `api.py` | 0.913 | 1.000 | 0.965 | 42 | 40 |
| `kernel.py` | 0.478 | 0.675 | 0.596 | 22 | 27 |
| `badge.py` | 0.087 | 0.100 | 0.095 | 4 | 4 |
| `release_gate.py` | 0.043 | 0.250 | 0.167 | 2 | 10 |
| `sandbox.py` | 0.196 | 0.425 | 0.333 | 9 | 17 |
| `server.py` | 0.065 | 0.300 | 0.206 | 3 | 12 |
| `test_examples.py` | 0.130 | 0.125 | 0.127 | 6 | 5 |
| `test_emit.py` | 0.152 | 0.075 | 0.106 | 7 | 3 |
| `__init__.py` | 0.109 | 0.150 | 0.134 | 5 | 6 |
| `cli.py` | 0.283 | 0.375 | 0.338 | 13 | 15 |
| `__init__.py` | 1.000 | 0.125 | 0.475 | 46 | 5 |
| `__init__.py` | 0.565 | 0.175 | 0.331 | 26 | 7 |
| `test_redteam.py` | 0.326 | 0.325 | 0.325 | 15 | 13 |
| `test_plugin.py` | 0.413 | 0.200 | 0.285 | 19 | 8 |
| `__init__.py` | 0.283 | 0.275 | 0.278 | 13 | 11 |

---

## Concept Graph

Semantic second-brain layer: nouns are concept nodes, verbs are edges. Each noun maps atomically to a file set (EXTRACTED); each verb aggregates structural imports, calls, and inherits into consumes, invokes, extends, depends_on, or bridges (INFERRED).

**50 concepts, 100 relations.**

| Concept | Files | Mentions |
|---------|-------|----------|
| `testme` | 21 | 24 |
| `lean` | 14 | 31 |
| `law` | 12 | 31 |
| `json` | 11 | 24 |
| `source` | 9 | 13 |
| `only` | 9 | 11 |
| `rejected` | 8 | 17 |
| `without` | 8 | 12 |
| `report` | 8 | 10 |
| `audit` | 7 | 18 |
| `verify` | 7 | 14 |
| `not` | 7 | 12 |
| `run` | 7 | 12 |
| `every` | 7 | 9 |
| `when` | 7 | 9 |
| `axioms` | 6 | 17 |
| `proof` | 6 | 13 |
| `canonical` | 6 | 10 |
| `function` | 6 | 10 |
| `translate` | 6 | 10 |
| `axiom` | 6 | 9 |
| `module` | 6 | 8 |
| `cache` | 6 | 7 |
| `file` | 6 | 7 |
| `unknown` | 6 | 6 |
| `kernel` | 5 | 20 |
| `emit` | 5 | 11 |
| `ground` | 5 | 10 |
| `reject` | 5 | 10 |
| `builtin` | 5 | 9 |

### Verb Edges

| Source | Verb | Target | Strength | Evidence |
|--------|------|--------|----------|----------|
| `lean` | `depends_on` | `testme` | 1.00 | 10 |
| `lean` | `depends_on` | `audit` | 0.88 | 10 |
| `testme` | `depends_on` | `json` | 0.88 | 10 |
| `lean` | `depends_on` | `when` | 0.81 | 10 |
| `testme` | `depends_on` | `audit` | 0.81 | 10 |
| `testme` | `depends_on` | `code` | 0.81 | 10 |
| `lean` | `depends_on` | `axiom` | 0.75 | 10 |
| `lean` | `depends_on` | `axioms` | 0.75 | 10 |
| `lean` | `depends_on` | `code` | 0.75 | 10 |
| `lean` | `depends_on` | `every` | 0.75 | 10 |
| `lean` | `depends_on` | `json` | 0.75 | 10 |
| `lean` | `depends_on` | `kernel` | 0.75 | 10 |
| `lean` | `depends_on` | `only` | 0.75 | 10 |
| `lean` | `depends_on` | `parse` | 0.75 | 10 |
| `lean` | `depends_on` | `report` | 0.75 | 10 |
| `lean` | `depends_on` | `source` | 0.75 | 10 |
| `lean` | `depends_on` | `theorem` | 0.75 | 10 |
| `testme` | `depends_on` | `cache` | 0.75 | 10 |
| `testme` | `depends_on` | `when` | 0.75 | 10 |
| `testme` | `depends_on` | `axiom` | 0.69 | 10 |
| `testme` | `depends_on` | `axioms` | 0.69 | 10 |
| `testme` | `depends_on` | `every` | 0.69 | 10 |
| `testme` | `depends_on` | `ground` | 0.69 | 10 |
| `testme` | `depends_on` | `kernel` | 0.69 | 10 |
| `testme` | `depends_on` | `lean` | 0.69 | 10 |
| `testme` | `depends_on` | `mine` | 0.69 | 10 |
| `testme` | `depends_on` | `only` | 0.69 | 10 |
| `testme` | `depends_on` | `parse` | 0.69 | 10 |
| `testme` | `depends_on` | `propose` | 0.69 | 10 |
| `testme` | `depends_on` | `report` | 0.69 | 10 |

### Dialectic Prompts

- Thesis: `api` centralizes 5 files; Antithesis: `cache` pulls 6 files with 3 shared (Jaccard 0.38); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 5 files; Antithesis: `translate` pulls 6 files with 3 shared (Jaccard 0.38); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `api` centralizes 5 files; Antithesis: `verify` pulls 7 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `axiom` pulls 6 files with 5 shared (Jaccard 0.62); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `axioms` pulls 6 files with 5 shared (Jaccard 0.62); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `cache` pulls 6 files with 3 shared (Jaccard 0.30); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `ground` pulls 5 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `kernel` pulls 5 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `lean` pulls 14 files with 5 shared (Jaccard 0.31); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `only` pulls 9 files with 4 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?

---

## Dependency Cycles

Circular dependencies detected in the resolved import graph. Cycles increase coupling and make refactoring harder.

| Cycle | Length | Files |
|-------|--------|-------|
| `api.py -> kernel.py -> api.py` | 2 | 2 |

---

## Change Impact Analysis

Files sorted by how many other files would be affected if they changed. High-impact files should be changed with caution.

| File | Direct Dependents | Transitive Dependents | Total Impact |
|------|------------------|----------------------|--------------|
| `badge.py` | 2 | 25 | 27 |
| `api.py` | 13 | 12 | 25 |
| `kernel.py` | 7 | 18 | 25 |
| `sandbox.py` | 3 | 5 | 8 |
| `determinism.py` | 1 | 6 | 7 |
| `server.py` | 4 | 2 | 6 |
| `cli.py` | 3 | 0 | 3 |
| `law.py` | 2 | 0 | 2 |
| `conftest.py` | 0 | 0 | 0 |
| `code_mode.py` | 0 | 0 | 0 |
| `suma.py` | 0 | 0 | 0 |
| `total.py` | 0 | 0 | 0 |
| `release_gate.py` | 0 | 0 | 0 |
| `__init__.py` | 0 | 0 | 0 |
| `__main__.py` | 0 | 0 | 0 |

---

## Architecture Violations

Violations of architectural layer rules detected in the import graph. **12 strict violations, 0 warnings.**

| Source | Source Layer | Target | Target Layer | Description | Severity |
|--------|-------------|--------|-------------|-------------|----------|
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `kernel.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `sandbox.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `__init__.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `test_cfront.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `test_cfront_oracle.py` | testing | `api.py` | presentation | testing must not import presentation | strict |
| `test_emit.py` | testing | `api.py` | presentation | testing must not import presentation | strict |

---

## Suggested Linting Rules

Automatically suggested linting and security rules based on patterns detected in the codebase. These can be exported as Semgrep rules using the `--export-rules` flag.

| Rule ID | Severity | Description | Language | Matches |
|---------|----------|-------------|----------|---------|
| `RM001` | info | Large number of functions in py: 415 total | py | 415 |
| `RM002` | info | Print statement found (consider logging instead) | python | 23 |

---

## Orphans

Files with no documentation or low connectivity. These are candidates for documentation investment or cleanup.

- `sandbox.py` (9 symbols, no doc)
- `server.py` (3 symbols, no doc)
- `cli.py` (13 symbols, no doc)
- `conftest.py` (0 symbols, no doc)
- `code_mode.py` (0 symbols, no doc)
- `suma.py` (3 symbols, no doc)
- `total.py` (6 symbols, no doc)
- `__init__.py` (0 symbols, no doc)
- `__main__.py` (0 symbols, no doc)
- `determinism.py` (10 symbols, no doc)
- `__init__.py` (13 symbols, no doc)
- `law.py` (5 symbols, no doc)
- `__init__.py` (0 symbols, no doc)
- `__main__.py` (0 symbols, no doc)
- `plugin.py` (7 symbols, no doc)
- `test_api.py` (16 symbols, no doc)
- `test_audit.py` (7 symbols, no doc)
- `test_badge.py` (6 symbols, no doc)
- `test_cli.py` (9 symbols, no doc)
- `test_determinism.py` (5 symbols, no doc)
- *... and 5 more*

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
    subgraph community_0 ["src/testme: __init__"]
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
    subgraph community_2 ["src/testme/grounding"]
    src_testme_kernel_py["kernel.py (py)"]
    class src_testme_kernel_py mod;
    end
    subgraph community_1 ["src/testme: cli"]
    src_testme_sandbox_py["sandbox.py (py)"]
    class src_testme_sandbox_py mod;
    tests_test_redteam_py["test_redteam.py (py)"]
    class tests_test_redteam_py mod;
    src_testme_cli_py["cli.py (py)"]
    class src_testme_cli_py mod;
    src_testme_grounding___init___py["__init__.py (py)"]
    class src_testme_grounding___init___py mod;
    end
    subgraph community_3 ["src/testme: law"]
    src_testme_law_py["law.py (py)"]
    class src_testme_law_py mod;
    src_testme_mine___init___py["__init__.py (py)"]
    class src_testme_mine___init___py mod;
    scripts_release_gate_py["release_gate.py (py)"]
    class scripts_release_gate_py mod;
    src_testme_propose___init___py["__init__.py (py)"]
    class src_testme_propose___init___py mod;
    tests_test_plugin_py["test_plugin.py (py)"]
    class tests_test_plugin_py mod;
    tests_test_cfront_oracle_py["test_cfront_oracle.py (py)"]
    class tests_test_cfront_oracle_py mod;
    src_testme_mcp_server_py["server.py (py)"]
    class src_testme_mcp_server_py mod;
    src_testme_emit___init___py["__init__.py (py)"]
    class src_testme_emit___init___py mod;
    src_testme_determinism_py["determinism.py (py)"]
    class src_testme_determinism_py mod;
    tests_test_mine_py["test_mine.py (py)"]
    class tests_test_mine_py mod;
    src_testme_audit___init___py["__init__.py (py)"]
    class src_testme_audit___init___py mod;
    src_testme_cfront___init___py["__init__.py (py)"]
    class src_testme_cfront___init___py mod;
    src_testme_tir___init___py["__init__.py (py)"]
    class src_testme_tir___init___py mod;
    tests_test_examples_py["test_examples.py (py)"]
    class tests_test_examples_py mod;
    tests_test_kernel_py["test_kernel.py (py)"]
    class tests_test_kernel_py mod;
    tests_test_cfront_py["test_cfront.py (py)"]
    class tests_test_cfront_py mod;
    tests_test_grounding_py["test_grounding.py (py)"]
    class tests_test_grounding_py mod;
    tests_test_cli_py["test_cli.py (py)"]
    class tests_test_cli_py mod;
    src_testme_plugin_py["plugin.py (py)"]
    class src_testme_plugin_py mod;
    tests_test_mcp_py["test_mcp.py (py)"]
    class tests_test_mcp_py mod;
    tests_test_lean_build_py["test_lean_build.py (py)"]
    class tests_test_lean_build_py mod;
    src_testme___init___py["__init__.py (py)"]
    class src_testme___init___py mod;
    tests_test_emit_py["test_emit.py (py)"]
    class tests_test_emit_py mod;
    tests_test_api_py["test_api.py (py)"]
    class tests_test_api_py mod;
    tests_test_loops_py["test_loops.py (py)"]
    class tests_test_loops_py mod;
    tests_test_sandbox_py["test_sandbox.py (py)"]
    class tests_test_sandbox_py mod;
    tests_test_badge_py["test_badge.py (py)"]
    class tests_test_badge_py mod;
    tests_test_determinism_py["test_determinism.py (py)"]
    class tests_test_determinism_py mod;
    src_testme_badge_py["badge.py (py)"]
    class src_testme_badge_py mod;
    conftest_py["conftest.py (py)"]
    class conftest_py mod;
    examples_code_mode_py["code_mode.py (py)"]
    class examples_code_mode_py mod;
    src_testme___main___py["__main__.py (py)"]
    class src_testme___main___py mod;
    src_testme_mcp___main___py["__main__.py (py)"]
    class src_testme_mcp___main___py mod;
    tests_test_propose_py["test_propose.py (py)"]
    class tests_test_propose_py mod;
    tests_test_audit_py["test_audit.py (py)"]
    class tests_test_audit_py mod;
    examples_total_py["total.py (py)"]
    class examples_total_py mod;
    examples_suma_py["suma.py (py)"]
    class examples_suma_py mod;
    src_testme_mcp___init___py["__init__.py (py)"]
    class src_testme_mcp___init___py mod;
    end
    src_testme_api_py ~~~ src_testme_tir___init___py
    src_testme_mine___init___py ~~~ tests_test_cfront_py
    src_testme_propose___init___py ~~~ tests_test_emit_py
    src_testme_emit___init___py ~~~ tests_test_badge_py
    src_testme_audit___init___py ~~~ src_testme_badge_py
    src_testme_cfront___init___py ~~~ examples_code_mode_py
    src_testme_kernel_py ~~~ tests_test_grounding_py
    src_testme_sandbox_py ~~~ tests_test_mcp_py
    src_testme_cli_py ~~~ tests_test_sandbox_py
    scripts_release_gate_py ~~~ src_testme___main___py
    src_testme_mcp_server_py ~~~ src_testme_mcp___main___py
    tests_test_mine_py ~~~ conftest_py
    src_testme_plugin_py ~~~ tests_test_propose_py
    tests_test_lean_build_py ~~~ tests_test_audit_py
    tests_test_api_py ~~~ examples_total_py
    tests_test_loops_py ~~~ examples_suma_py
    tests_test_determinism_py ~~~ src_testme_mcp___init___py
    examples_code_mode_py -- resolved_imports --> src_testme_api_py
    scripts_release_gate_py -- resolved_imports --> src_testme_cli_py
    scripts_release_gate_py -- resolved_imports --> src_testme_mcp_server_py
    src_testme___init___py -- resolved_imports --> src_testme_law_py
    src_testme___main___py -- resolved_imports --> src_testme_cli_py
    src_testme_api_py -- resolved_imports --> src_testme_kernel_py
    src_testme_api_py -- resolved_imports --> src_testme_kernel_py
    src_testme_api_py -- resolved_imports --> src_testme_badge_py
    src_testme_api_py -- resolved_imports --> src_testme_kernel_py
    src_testme_audit___init___py -- resolved_imports --> src_testme_api_py
    src_testme_cfront___init___py -- resolved_imports --> src_testme_api_py
    src_testme_cli_py -- resolved_imports --> src_testme_sandbox_py
    src_testme_cli_py -- resolved_imports --> src_testme_mcp_server_py
    src_testme_emit___init___py -- resolved_imports --> src_testme_api_py
    src_testme_grounding___init___py -- resolved_imports --> src_testme_api_py
    src_testme_grounding___init___py -- resolved_imports --> src_testme_kernel_py
    src_testme_kernel_py -- resolved_imports --> src_testme_api_py
    src_testme_mcp___main___py -- resolved_imports --> src_testme_mcp_server_py
    src_testme_mcp_server_py -- resolved_imports --> src_testme_determinism_py
    src_testme_mcp_server_py -- resolved_imports --> src_testme_sandbox_py
    src_testme_mine___init___py -- resolved_imports --> src_testme_api_py
    src_testme_propose___init___py -- resolved_imports --> src_testme_api_py
    src_testme_sandbox_py -- resolved_imports --> src_testme_api_py
    src_testme_tir___init___py -- resolved_imports --> src_testme_api_py
    tests_test_badge_py -- resolved_imports --> src_testme_badge_py
    tests_test_cfront_py -- resolved_imports --> src_testme_api_py
    tests_test_cfront_oracle_py -- resolved_imports --> src_testme_api_py
    tests_test_cfront_oracle_py -- resolved_imports --> src_testme_kernel_py
    tests_test_cli_py -- resolved_imports --> src_testme_cli_py
    tests_test_emit_py -- resolved_imports --> src_testme_api_py
    tests_test_examples_py -- resolved_imports --> src_testme_kernel_py
    tests_test_grounding_py -- resolved_imports --> src_testme_kernel_py
    tests_test_kernel_py -- resolved_imports --> src_testme_kernel_py
    tests_test_mcp_py -- resolved_imports --> src_testme_mcp_server_py
    tests_test_plugin_py -- resolved_imports --> src_testme_law_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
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
    examples_total_py -.->|imports| ext_testme
    ext_asyncio["asyncio"]
    class ext_asyncio ext;
    scripts_release_gate_py -.->|imports| ext_asyncio
    ext_shutil["shutil"]
    class ext_shutil ext;
    scripts_release_gate_py -.->|imports| ext_shutil
    ext_subprocess["subprocess"]
    class ext_subprocess ext;
    scripts_release_gate_py -.->|imports| ext_subprocess
    scripts_release_gate_py -.->|imports| ext_sys
    scripts_release_gate_py -.->|imports| ext_pathlib
    scripts_release_gate_py -.->|imports| ext_testme
    ext_testme_cli["testme.cli"]
    class ext_testme_cli ext;
    scripts_release_gate_py -.->|imports| ext_testme_cli
    ext_testme_mcp_server["testme.mcp.server"]
    class ext_testme_mcp_server ext;
    scripts_release_gate_py -.->|imports| ext_testme_mcp_server
    ext_importlib_metadata["importlib.metadata"]
    class ext_importlib_metadata ext;
    src_testme___init___py -.->|imports| ext_importlib_metadata
    src_testme___init___py -.->|imports| ext_testme
    ext_testme_law["testme.law"]
    class ext_testme_law ext;
    src_testme___init___py -.->|imports| ext_testme_law
    src_testme___main___py -.->|imports| ext_testme_cli
    ext___future__["__future__"]
    class ext___future__ ext;
    src_testme_api_py -.->|imports| ext___future__
    ext_ast["ast"]
    class ext_ast ext;
    src_testme_api_py -.->|imports| ext_ast
    ext_functools["functools"]
    class ext_functools ext;
    src_testme_api_py -.->|imports| ext_functools
    ext_os["os"]
    class ext_os ext;
    src_testme_api_py -.->|imports| ext_os
    ext_platform["platform"]
    class ext_platform ext;
    src_testme_api_py -.->|imports| ext_platform
    src_testme_api_py -.->|imports| ext_shutil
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
    ext_testme_cfront["testme.cfront"]
    class ext_testme_cfront ext;
    src_testme_api_py -.->|imports| ext_testme_cfront
    ext_testme_audit["testme.audit"]
    class ext_testme_audit ext;
    src_testme_api_py -.->|imports| ext_testme_audit
    ext_testme_propose["testme.propose"]
    class ext_testme_propose ext;
    src_testme_api_py -.->|imports| ext_testme_propose
    ext_testme_mine["testme.mine"]
    class ext_testme_mine ext;
    src_testme_api_py -.->|imports| ext_testme_mine
    ext_testme_kernel["testme.kernel"]
    class ext_testme_kernel ext;
    src_testme_api_py -.->|imports| ext_testme_kernel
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
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py_Location {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py_Diagnostic {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py_Law {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py_AxiomReport {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py_GroundingReport {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py_TranslationResult {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py_VerifyResult {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
  class api_py__Cache {
    <<class>>
    +lean_toolchain()
    +translate(source, module)
    +translate_c(source, module)
    +_law_roots(law)
    +_law_closure(text, law)
    +verify(law)
    +check_axioms(lean_src, filename)
    +propose(path)
    +mine(target)
    +kernel_axioms(lean_src)
  }
```

#### `src/testme/audit/__init__.py`, `src/testme/cfront/__init__.py`, `src/testme/emit/__init__.py`

```mermaid
classDiagram
  direction LR
  class __init___py_AxiomReport {
    <<class>>
    +audit_proof(proof, filename)
    +audit_axioms(axioms)
    +audit_lean_source(source, filename)
    +to_json(self)
  }
  class __init___py_Token {
    <<class>>
    +_tokenize(source, filename)
    +_unescape(text)
    +_canonical_words(text)
    +_call(callee, args)
    +_strcmp_idiom(op, left, right)
    +_promote(spec)
    +_common(a, b)
    +_literal_type(node)
    +_cast(bits, signed, value)
    +_convert(value, frm, to)
  }
  class __init___py__Reject {
    <<class>>
    +_tokenize(source, filename)
    +_unescape(text)
    +_canonical_words(text)
    +_call(callee, args)
    +_strcmp_idiom(op, left, right)
    +_promote(spec)
    +_common(a, b)
    +_literal_type(node)
    +_cast(bits, signed, value)
    +_convert(value, frm, to)
  }
  class __init___py__Parser {
    <<class>>
    +_tokenize(source, filename)
    +_unescape(text)
    +_canonical_words(text)
    +_call(callee, args)
    +_strcmp_idiom(op, left, right)
    +_promote(spec)
    +_common(a, b)
    +_literal_type(node)
    +_cast(bits, signed, value)
    +_convert(value, frm, to)
  }
  class __init___py__Unsupported {
    <<class>>
    +_char(c)
    +_chars(text)
    +_int(text)
    +_name(name)
    +_prefix_name(tir, name)
    +_is_call(node)
    +_expr(node, tir)
    +_builtin(node, tir)
    +_call(node, tir)
    +_rewrite_calls(node, counter, bindings, strict)
  }
  class __init___py_EmitResult {
    <<class>>
    +_char(c)
    +_chars(text)
    +_int(text)
    +_name(name)
    +_prefix_name(tir, name)
    +_is_call(node)
    +_expr(node, tir)
    +_builtin(node, tir)
    +_call(node, tir)
    +_rewrite_calls(node, counter, bindings, strict)
  }
```

#### `src/testme/grounding/__init__.py`, `src/testme/kernel.py`, `src/testme/law.py`

```mermaid
classDiagram
  direction LR
  class __init___py_GroundingReport {
    <<class>>
    +capture(fn, value)
    +differential(left, right, inputs)
    +_int_lists(rng, n)
    +_len_values(rng, n)
    +_ints(rng, n)
    +_char(c)
    +_encode(value)
    +_eval_source(lean, inputs)
    +ground_builtin(builtin)
    +to_json(self)
  }
  class __init___py_LeanEvaluator {
    <<class>>
    +capture(fn, value)
    +differential(left, right, inputs)
    +_int_lists(rng, n)
    +_len_values(rng, n)
    +_ints(rng, n)
    +_char(c)
    +_encode(value)
    +_eval_source(lean, inputs)
    +ground_builtin(builtin)
    +to_json(self)
  }
  class kernel_py_KernelResult {
    <<class>>
    +exit_code(status)
    +find_lake()
    +lean_project_dir(start)
    +parse_axioms(output)
    +_with_strict_options(source)
    +_parse_errors(output, filename)
    +_limits(cpu_s)
    +_run_lean(payload, timeout_s)
    +_toolchain_missing()
    +_exhausted(run, timeout_s)
  }
  class kernel_py__Run {
    <<class>>
    +exit_code(status)
    +find_lake()
    +lean_project_dir(start)
    +parse_axioms(output)
    +_with_strict_options(source)
    +_parse_errors(output, filename)
    +_limits(cpu_s)
    +_run_lean(payload, timeout_s)
    +_toolchain_missing()
    +_exhausted(run, timeout_s)
  }
  class kernel_py_DeclarationReport {
    <<class>>
    +exit_code(status)
    +find_lake()
    +lean_project_dir(start)
    +parse_axioms(output)
    +_with_strict_options(source)
    +_parse_errors(output, filename)
    +_limits(cpu_s)
    +_run_lean(payload, timeout_s)
    +_toolchain_missing()
    +_exhausted(run, timeout_s)
  }
  class law_py_Law {
    <<class>>
    +law()
    +to_api(self)
    +decorate(fn)
    +wrapper()
  }
```

#### `src/testme/mine/__init__.py`, `src/testme/propose/__init__.py`, `src/testme/sandbox.py`

```mermaid
classDiagram
  direction LR
  class __init___py_Candidate {
    <<class>>
    +_functions(graph)
    +_calls(graph)
    +_is_test(name)
    +_pure_functions(table, calls)
    +_closure(key, table, calls)
    +mine_graph(graph)
    +mine(target)
    +to_json(self)
    +to_json(self)
    +display(node)
  }
  class __init___py_MiningReport {
    <<class>>
    +_functions(graph)
    +_calls(graph)
    +_is_test(name)
    +_pure_functions(table, calls)
    +_closure(key, table, calls)
    +mine_graph(graph)
    +mine(target)
    +to_json(self)
    +to_json(self)
    +display(node)
  }
  class __init___py_ProposedLaw {
    <<class>>
    +_is_law_decorator(node)
    +_has_law_import(tree)
    +_test_functions(tree)
    +_called_functions(asserts, defined)
    +_has_literal(asserts)
    +_ensures(asserts)
    +_decorator_lines(ensures)
    +propose(source)
    +propose_file(path)
    +to_json(self)
  }
  class __init___py_ProposalReport {
    <<class>>
    +_is_law_decorator(node)
    +_has_law_import(tree)
    +_test_functions(tree)
    +_called_functions(asserts, defined)
    +_has_literal(asserts)
    +_ensures(asserts)
    +_decorator_lines(ensures)
    +propose(source)
    +propose_file(path)
    +to_json(self)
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

#### `tests/test_plugin.py`

```mermaid
classDiagram
  direction LR
  class test_plugin_py__FakeConfig {
    <<class>>
    +sample_law(x)
    +test_metadata()
    +test_skips_without_verify(monkeypatch)
    +test_verify_mode_without_toolchain_skips(monkeypatch)
    +test_sessionfinish_marks_tested(tmp_path)
    +test_sessionfinish_skips_without_flag(tmp_path)
    +test_sessionfinish_skips_on_failure(tmp_path)
    +test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)
    +test_sessionfinish_skips_when_no_law_ran(tmp_path)
    +__init__(self, rootpath, testme)
  }
  class test_plugin_py__FakeReport {
    <<class>>
    +sample_law(x)
    +test_metadata()
    +test_skips_without_verify(monkeypatch)
    +test_verify_mode_without_toolchain_skips(monkeypatch)
    +test_sessionfinish_marks_tested(tmp_path)
    +test_sessionfinish_skips_without_flag(tmp_path)
    +test_sessionfinish_skips_on_failure(tmp_path)
    +test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)
    +test_sessionfinish_skips_when_no_law_ran(tmp_path)
    +__init__(self, rootpath, testme)
  }
  class test_plugin_py__FakeItem {
    <<class>>
    +sample_law(x)
    +test_metadata()
    +test_skips_without_verify(monkeypatch)
    +test_verify_mode_without_toolchain_skips(monkeypatch)
    +test_sessionfinish_marks_tested(tmp_path)
    +test_sessionfinish_skips_without_flag(tmp_path)
    +test_sessionfinish_skips_on_failure(tmp_path)
    +test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)
    +test_sessionfinish_skips_when_no_law_ran(tmp_path)
    +__init__(self, rootpath, testme)
  }
  class test_plugin_py__FakeSession {
    <<class>>
    +sample_law(x)
    +test_metadata()
    +test_skips_without_verify(monkeypatch)
    +test_verify_mode_without_toolchain_skips(monkeypatch)
    +test_sessionfinish_marks_tested(tmp_path)
    +test_sessionfinish_skips_without_flag(tmp_path)
    +test_sessionfinish_skips_on_failure(tmp_path)
    +test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)
    +test_sessionfinish_skips_when_no_law_ran(tmp_path)
    +__init__(self, rootpath, testme)
  }
```

---

## Code Property Graph

Machine-readable Code Property Graph (CPG) in JSON-LD format. This block allows AI agents to parse the full structural graph without additional file reads. Compatible with GraphRAG pipelines.

```json
{"@context": "https://schema.org", "analysis": {"communities": [{"cohesion": 0.733, "id": 0, "label": "src/testme: __init__", "size": 12}, {"cohesion": 0.917, "id": 1, "label": "src/testme: cli", "size": 10}, {"cohesion": 0.667, "id": 2, "label": "src/testme/grounding", "size": 7}, {"cohesion": 1.0, "id": 3, "label": "src/testme: law", "size": 3}], "god_nodes": [{"node_id": "src/testme/api.py", "score": 32.2}, {"node_id": "src/testme/kernel.py", "score": 16.2}, {"node_id": "src/testme/mcp/server.py", "score": 12.3}, {"node_id": "src/testme/cli.py", "score": 11.3}, {"node_id": "src/testme/sandbox.py", "score": 8.9}, {"node_id": "src/testme/cfront/__init__.py", "score": 6.6}, {"node_id": "tests/test_cfront_oracle.py", "score": 5.4}, {"node_id": "src/testme/grounding/__init__.py", "score": 5.3}, {"node_id": "src/testme/emit/__init__.py", "score": 4.6}, {"node_id": "src/testme/law.py", "score": 4.5}], "surprising_connections": [{"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_badge.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_examples.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_grounding.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_kernel.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_redteam.py"}]}, "edges": [{"confidence": "EXTRACTED", "relation": "imports", "source": "conftest.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "conftest.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/code_mode.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/suma.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/total.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "asyncio"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "importlib.metadata"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "testme.law"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__main__.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "functools"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "platform"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.cfront"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.propose"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.mine"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.grounding"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.badge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/badge.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/badge.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "platform"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "unicodedata"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "builtins"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "operator"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "signal"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "inspect"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/__main__.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme.determinism"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "mcp.server.mcpserver"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "difflib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_audit.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_badge.py", "target": "testme.badge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_determinism.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_determinism.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_emit.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_emit.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_grounding.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_grounding.py", "target": "testme.grounding"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_grounding.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_kernel.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_kernel.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_kernel.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "asyncio"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "testme.mine"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme.law"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_propose.py", "target": "testme.propose"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_sandbox.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "examples/code_mode.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "scripts/release_gate.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "scripts/release_gate.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/__init__.py", "target": "src/testme/law.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/__main__.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/badge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/audit/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cfront/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cli.py", "target": "src/testme/sandbox.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cli.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/emit/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/grounding/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/grounding/__init__.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/kernel.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/__main__.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/server.py", "target": "src/testme/determinism.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/server.py", "target": "src/testme/sandbox.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mine/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/propose/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/sandbox.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/tir/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_badge.py", "target": "src/testme/badge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cfront.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cfront_oracle.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cfront_oracle.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cli.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_emit.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_examples.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_grounding.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_kernel.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_mcp.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_plugin.py", "target": "src/testme/law.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_sandbox.py", "target": "src/testme/sandbox.py"}], "generator": "readmenator", "metadata": {"edge_count": 2464, "file_count": 44, "language_count": 1, "symbol_count": 445}, "nodes": [{"id": "conftest.py", "kind": "module", "label": "conftest.py", "language": "py", "sha256": "739676dae6ce8904", "symbol_count": 0, "symbols": []}, {"id": "examples/code_mode.py", "kind": "module", "label": "code_mode.py", "language": "py", "sha256": "c574f203811d7487", "symbol_count": 0, "symbols": []}, {"id": "examples/suma.py", "kind": "module", "label": "suma.py", "language": "py", "sha256": "f255737a7180e985", "symbol_count": 3, "symbols": [{"kind": "function", "line": 4, "name": "suma", "signature": "def suma(xs)"}, {"kind": "function", "line": 19, "name": "test_suma_append", "signature": "def test_suma_append(l, r)"}, {"kind": "function", "line": 24, "name": "test_sum_empty", "signature": "def test_sum_empty()"}]}, {"id": "examples/total.py", "kind": "module", "label": "total.py", "language": "py", "sha256": "69f4ae8e6b275122", "symbol_count": 6, "symbols": [{"kind": "function", "line": 4, "name": "total", "signature": "def total()"}, {"kind": "function", "line": 12, "name": "test_total", "signature": "def test_total()"}, {"kind": "function", "line": 16, "name": "sum_all", "signature": "def sum_all(xs)"}, {"kind": "function", "line": 28, "name": "test_sum_all", "signature": "def test_sum_all()"}, {"kind": "function", "line": 32, "name": "countdown", "signature": "def countdown(n)"}, {"kind": "function", "line": 43, "name": "test_countdown", "signature": "def test_countdown()"}]}, {"doc": "Release gate: every front must pass before deploynator releases testme.", "id": "scripts/release_gate.py", "kind": "module", "label": "release_gate.py", "language": "py", "sha256": "a001b666262c551a", "symbol_count": 2, "symbols": [{"kind": "function", "line": 14, "name": "lean_build", "signature": "def lean_build()"}, {"kind": "function", "line": 30, "name": "main", "signature": "def main()"}]}, {"id": "src/testme/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "a48cd56e3b981e98", "symbol_count": 0, "symbols": []}, {"id": "src/testme/__main__.py", "kind": "module", "label": "__main__.py", "language": "py", "sha256": "eb9e0acd47368bcf", "symbol_count": 0, "symbols": []}, {"id": "src/testme/api.py", "kind": "module", "label": "api.py", "language": "py", "sha256": "3ef40f3ec97a7246", "symbol_count": 42, "symbols": [{"kind": "class", "line": 41, "name": "TestmeError", "signature": "class TestmeError(Exception)"}, {"kind": "class", "line": 56, "name": "Location", "signature": "class Location"}, {"kind": "class", "line": 66, "name": "Diagnostic", "signature": "class Diagnostic"}, {"kind": "class", "line": 82, "name": "Law", "signature": "class Law"}, {"kind": "class", "line": 100, "name": "AxiomReport", "signature": "class AxiomReport"}, {"kind": "class", "line": 116, "name": "GroundingReport", "signature": "class GroundingReport"}, {"kind": "class", "line": 138, "name": "TranslationResult", "signature": "class TranslationResult"}, {"kind": "class", "line": 156, "name": "VerifyResult", "signature": "class VerifyResult"}, {"kind": "function", "line": 179, "name": "lean_toolchain", "signature": "def lean_toolchain()"}, {"kind": "function", "line": 217, "name": "translate", "signature": "def translate(source, module)"}, {"doc": "Parse pure C source into the same TIR as Python, or reject it.", "kind": "function", "line": 234, "name": "translate_c", "signature": "def translate_c(source, module)"}, {"kind": "function", "line": 251, "name": "_law_roots", "signature": "def _law_roots(law)"}, {"doc": "Keep only the functions the law reaches; None when it needs none.\n\nThis is the PLAN's dependency cutoff: unrelated imports and test helpers\nnever enter the translation, so a law verifies the code it names.", "kind": "function", "line": 264, "name": "_law_closure", "signature": "def _law_closure(text, law)"}, {"kind": "function", "line": 305, "name": "verify", "signature": "def verify(law)"}, {"kind": "function", "line": 433, "name": "check_axioms", "signature": "def check_axioms(lean_src, filename)"}, {"doc": "Propose `@law` decorators as a diff; never silently rewrites a test body.", "kind": "function", "line": 439, "name": "propose", "signature": "def propose(path)"}, {"doc": "Mine a ReadMenator graph (or a directory through the CLI) into law candidates.", "kind": "function", "line": 446, "name": "mine", "signature": "def mine(target)"}, {"doc": "Audit the axioms of every theorem with the kernel, per declaration.", "kind": "function", "line": 453, "name": "kernel_axioms", "signature": "def kernel_axioms(lean_src)"}, {"kind": "function", "line": 460, "name": "ground", "signature": "def ground(builtin, n, seed)"}, {"kind": "class", "line": 470, "name": "_Cache", "signature": "class _Cache"}, {"kind": "function", "line": 513, "name": "_set_emitter", "signature": "def _set_emitter(emitter)"}, {"kind": "function", "line": 518, "name": "emit", "signature": "def emit(value)"}, {"kind": "function", "line": 525, "name": "export", "signature": "def export(name)"}, {"doc": "Leave the anchored TestMe footer in the project README.", "kind": "function", "line": 533, "name": "mark_tested", "signature": "def mark_tested(project_path)"}, {"kind": "function", "line": 540, "name": "report", "signature": "def report(receipt)"}, {"kind": "function", "line": 611, "name": "help", "signature": "def help(topic)"}, {"kind": "method", "line": 42, "name": "__init__", "signature": "def __init__(self, code, message, hint)"}, {"kind": "method", "line": 48, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 61, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 72, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 89, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 106, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 125, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 145, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 163, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 172, "name": "format", "signature": "def format(self)"}, {"kind": "function", "line": 180, "name": "find", "signature": "def find(name)"}, {"kind": "function", "line": 187, "name": "project_dir", "signature": "def project_dir()"}, {"kind": "method", "line": 471, "name": "root", "signature": "def root(self)"}, {"kind": "method", "line": 474, "name": "stats", "signature": "def stats(self)"}, {"kind": "method", "line": 481, "name": "invalidate", "signature": "def invalidate(self)"}, {"kind": "method", "line": 490, "name": "key", "signature": "def key(self)"}]}, {"id": "src/testme/audit/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "ad2f11a87a0ebf3f", "symbol_count": 5, "symbols": [{"doc": "Reject command-level escapes in a proof: it may only contain tactics.", "kind": "function", "line": 20, "name": "audit_proof", "signature": "def audit_proof(proof, filename)"}, {"kind": "class", "line": 52, "name": "AxiomReport", "signature": "class AxiomReport"}, {"kind": "function", "line": 67, "name": "audit_axioms", "signature": "def audit_axioms(axioms)"}, {"kind": "function", "line": 81, "name": "audit_lean_source", "signature": "def audit_lean_source(source, filename)"}, {"kind": "method", "line": 58, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/badge.py", "kind": "module", "label": "badge.py", "language": "py", "sha256": "87a55a2c1d0d1a01", "symbol_count": 4, "symbols": [{"kind": "function", "line": 17, "name": "footer_line", "signature": "def footer_line()"}, {"kind": "function", "line": 21, "name": "footer_block", "signature": "def footer_block()"}, {"kind": "function", "line": 25, "name": "_find_readme", "signature": "def _find_readme(repo_path)"}, {"doc": "Append or refresh the anchored TestMe footer in the project README.\n\nReturns True when the README was created or modified, False otherwise.", "kind": "function", "line": 34, "name": "ensure_tested_footer", "signature": "def ensure_tested_footer(repo_path)"}]}, {"doc": "The C front end: a pure subset of C into the same TIR as Python.  The subset is closed and explicit. It takes scalar parameters (`int`, `long long`, `double` as an opaque value, `bool`) and string parameters (`const char *`, modeled as a list of characters), local variables, `if`/`else`, `return`, calls to functions defined in the same file, arithmetic and comparisons. Integer expressions follow C's promotion and conversion rules: unsigned operations wrap at their width (modelled with `Value.wrap`), while signed arithmetic stays exact, a refinement of C's undefined overflow. Character literals are one-character strings (char arithmetic is not modeled). Pointers are opaque strings: no indexing, no arithmetic on them, and `strchr`/`strcmp` are only accepted in the idioms `strchr(s, c) != NULL`, `strchr(s, c) == NULL`, `strcmp(a, b) == 0` and `strcmp(a, b) != 0`, which are modeled as containment and equality.  Anything else is rejected with a structured diagnostic; it is never ignored.", "id": "src/testme/cfront/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "e8499a7ec488f916", "symbol_count": 46, "symbols": [{"kind": "class", "line": 51, "name": "Token", "signature": "class Token"}, {"kind": "class", "line": 58, "name": "_Reject", "signature": "class _Reject(Exception)"}, {"kind": "function", "line": 65, "name": "_tokenize", "signature": "def _tokenize(source, filename)"}, {"kind": "function", "line": 153, "name": "_unescape", "signature": "def _unescape(text)"}, {"kind": "class", "line": 183, "name": "_Parser", "signature": "class _Parser"}, {"kind": "function", "line": 528, "name": "_canonical_words", "signature": "def _canonical_words(text)"}, {"kind": "function", "line": 545, "name": "_call", "signature": "def _call(callee, args)"}, {"doc": "`strchr(s, c) != NULL` -> contains, `strcmp(a, b) == 0` -> equal.", "kind": "function", "line": 552, "name": "_strcmp_idiom", "signature": "def _strcmp_idiom(op, left, right)"}, {"doc": "C integer promotion: anything narrower than int becomes int.", "kind": "function", "line": 615, "name": "_promote", "signature": "def _promote(spec)"}, {"doc": "Usual arithmetic conversions on two promoted types.", "kind": "function", "line": 620, "name": "_common", "signature": "def _common(a, b)"}, {"kind": "function", "line": 630, "name": "_literal_type", "signature": "def _literal_type(node)"}, {"kind": "function", "line": 661, "name": "_cast", "signature": "def _cast(bits, signed, value)"}, {"doc": "C conversion of an expression from type `frm` to type `to`.\n\nUnsigned targets wrap (well defined in C). Signed targets reinterpret an\nunsigned source and wrap narrower values (what gcc/clang do for the\nimplementation-defined cases). Widening signed conversions stay exact.", "kind": "function", "line": 665, "name": "_convert", "signature": "def _convert(value, frm, to)"}, {"doc": "Annotate `expr` with the C conversions the model needs; return (node, type).", "kind": "function", "line": 681, "name": "_type_expr", "signature": "def _type_expr(expr, env, sigs)"}, {"kind": "function", "line": 756, "name": "_convert_body", "signature": "def _convert_body(body, env, ret_type, sigs)"}, {"kind": "function", "line": 805, "name": "_def", "signature": "def _def(name, ret, params, body, sigs)"}, {"kind": "function", "line": 831, "name": "_clean", "signature": "def _clean(body)"}, {"kind": "function", "line": 841, "name": "translate_source", "signature": "def translate_source(source, module, filename)"}, {"kind": "method", "line": 59, "name": "__init__", "signature": "def __init__(self, message, hint)"}, {"kind": "function", "line": 72, "name": "advance", "signature": "def advance(text)"}, {"kind": "method", "line": 184, "name": "__init__", "signature": "def __init__(self, tokens, filename)"}, {"kind": "method", "line": 189, "name": "peek", "signature": "def peek(self, offset)"}, {"kind": "method", "line": 192, "name": "next", "signature": "def next(self)"}, {"kind": "method", "line": 197, "name": "at", "signature": "def at(self, text)"}, {"kind": "method", "line": 201, "name": "accept", "signature": "def accept(self, text)"}, {"kind": "method", "line": 207, "name": "expect", "signature": "def expect(self, text)"}, {"kind": "method", "line": 213, "name": "location", "signature": "def location(self, token)"}, {"doc": "A canonical C type and whether it points at a string.", "kind": "method", "line": 218, "name": "type_spec", "signature": "def type_spec(self)"}, {"kind": "method", "line": 237, "name": "program", "signature": "def program(self)"}, {"kind": "method", "line": 243, "name": "declaration", "signature": "def declaration(self)"}, {"kind": "method", "line": 256, "name": "expect_name", "signature": "def expect_name(self)"}, {"kind": "method", "line": 263, "name": "function", "signature": "def function(self, ret, name, token)"}, {"kind": "method", "line": 293, "name": "block_statements", "signature": "def block_statements(self)"}, {"kind": "method", "line": 303, "name": "statement", "signature": "def statement(self)"}, {"kind": "method", "line": 359, "name": "branch", "signature": "def branch(self)"}, {"kind": "method", "line": 367, "name": "simple_statement", "signature": "def simple_statement(self)"}, {"kind": "method", "line": 404, "name": "expr", "signature": "def expr(self)"}, {"kind": "method", "line": 407, "name": "logical_or", "signature": "def logical_or(self)"}, {"kind": "method", "line": 416, "name": "logical_and", "signature": "def logical_and(self)"}, {"kind": "method", "line": 424, "name": "equality", "signature": "def equality(self)"}, {"kind": "method", "line": 432, "name": "relational", "signature": "def relational(self)"}, {"kind": "method", "line": 441, "name": "additive", "signature": "def additive(self)"}, {"kind": "method", "line": 449, "name": "multiplicative", "signature": "def multiplicative(self)"}, {"kind": "method", "line": 457, "name": "unary", "signature": "def unary(self)"}, {"kind": "method", "line": 468, "name": "postfix", "signature": "def postfix(self)"}, {"kind": "method", "line": 491, "name": "primary", "signature": "def primary(self)"}]}, {"id": "src/testme/cli.py", "kind": "module", "label": "cli.py", "language": "py", "sha256": "fc4f7393e5511a7d", "symbol_count": 13, "symbols": [{"kind": "function", "line": 27, "name": "_cmd_version", "signature": "def _cmd_version(args)"}, {"kind": "function", "line": 32, "name": "_cmd_help", "signature": "def _cmd_help(args)"}, {"kind": "function", "line": 37, "name": "_cmd_translate", "signature": "def _cmd_translate(args)"}, {"kind": "function", "line": 54, "name": "_cmd_verify", "signature": "def _cmd_verify(args)"}, {"kind": "function", "line": 70, "name": "_cmd_run", "signature": "def _cmd_run(args)"}, {"kind": "function", "line": 83, "name": "_cmd_audit", "signature": "def _cmd_audit(args)"}, {"kind": "function", "line": 100, "name": "_cmd_propose", "signature": "def _cmd_propose(args)"}, {"kind": "function", "line": 106, "name": "_cmd_mine", "signature": "def _cmd_mine(args)"}, {"kind": "function", "line": 116, "name": "_cmd_ground", "signature": "def _cmd_ground(args)"}, {"kind": "function", "line": 124, "name": "_cmd_cache", "signature": "def _cmd_cache(args)"}, {"kind": "function", "line": 132, "name": "_cmd_mcp", "signature": "def _cmd_mcp(args)"}, {"kind": "function", "line": 141, "name": "build_parser", "signature": "def build_parser()"}, {"kind": "function", "line": 216, "name": "main", "signature": "def main(argv)"}]}, {"id": "src/testme/determinism.py", "kind": "module", "label": "determinism.py", "language": "py", "sha256": "2ad11db334fd3d6f", "symbol_count": 10, "symbols": [{"kind": "function", "line": 13, "name": "nfc", "signature": "def nfc(text)"}, {"kind": "function", "line": 17, "name": "_normalize", "signature": "def _normalize(value)"}, {"kind": "function", "line": 27, "name": "canonical_json", "signature": "def canonical_json(value)"}, {"kind": "function", "line": 37, "name": "canonical_bytes", "signature": "def canonical_bytes(value)"}, {"kind": "function", "line": 41, "name": "sha256_text", "signature": "def sha256_text(text)"}, {"kind": "function", "line": 45, "name": "sha256_file", "signature": "def sha256_file(path)"}, {"kind": "function", "line": 53, "name": "hash_map", "signature": "def hash_map(items)"}, {"kind": "function", "line": 57, "name": "cache_key", "signature": "def cache_key()"}, {"kind": "function", "line": 79, "name": "relative_path", "signature": "def relative_path(path, root)"}, {"kind": "function", "line": 88, "name": "platform_fingerprint", "signature": "def platform_fingerprint()"}]}, {"doc": "Emitting Lean from TIR.  Every function becomes a Lean definition over `Testme.Value` answering an `Testme.Outcome`, so a Python original and a C port that lower to the same TIR lower to the same Lean term. Statements are compiled by continuation: a `return` ends the computation, an `if` joins both branches with the rest, and a call to another function binds its `Outcome` with a `match` that propagates an exception.  The emission is total: nothing is emitted for a construct the model does not cover; the construct is reported as a diagnostic instead.", "id": "src/testme/emit/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "14f3a29cd1428faf", "symbol_count": 26, "symbols": [{"kind": "class", "line": 43, "name": "_Unsupported", "signature": "class _Unsupported(Exception)"}, {"kind": "class", "line": 51, "name": "EmitResult", "signature": "class EmitResult"}, {"kind": "function", "line": 64, "name": "_char", "signature": "def _char(c)"}, {"kind": "function", "line": 82, "name": "_chars", "signature": "def _chars(text)"}, {"kind": "function", "line": 88, "name": "_int", "signature": "def _int(text)"}, {"kind": "function", "line": 92, "name": "_name", "signature": "def _name(name)"}, {"kind": "function", "line": 96, "name": "_prefix_name", "signature": "def _prefix_name(tir, name)"}, {"kind": "function", "line": 100, "name": "_is_call", "signature": "def _is_call(node)"}, {"kind": "function", "line": 104, "name": "_expr", "signature": "def _expr(node, tir)"}, {"kind": "function", "line": 229, "name": "_builtin", "signature": "def _builtin(node, tir)"}, {"kind": "function", "line": 240, "name": "_call", "signature": "def _call(node, tir)"}, {"doc": "Bind every call to a function of the module, left to right.\n\nA call under `and`/`or`/a conditional would be evaluated unconditionally,\nso it is rejected instead of changing the meaning of the expression.", "kind": "function", "line": 251, "name": "_rewrite_calls", "signature": "def _rewrite_calls(node, counter, bindings, strict)"}, {"kind": "function", "line": 283, "name": "_outcome_expr", "signature": "def _outcome_expr(node, tir)"}, {"kind": "function", "line": 293, "name": "_references", "signature": "def _references(body)"}, {"kind": "function", "line": 310, "name": "_stmts", "signature": "def _stmts(body, tir, cont, owner, loops, bound)"}, {"kind": "function", "line": 437, "name": "_loop_writes", "signature": "def _loop_writes(body, writes)"}, {"doc": "The static iterations of a loop, or None when the bound is not literal.", "kind": "function", "line": 460, "name": "_unroll", "signature": "def _unroll(node)"}, {"kind": "function", "line": 478, "name": "_function", "signature": "def _function(fn, tir)"}, {"kind": "function", "line": 486, "name": "law_ident", "signature": "def law_ident(name)"}, {"kind": "function", "line": 490, "name": "_law_def", "signature": "def _law_def(ident, kind, arity, expr, params, context)"}, {"kind": "function", "line": 499, "name": "_proof_block", "signature": "def _proof_block(proof)"}, {"doc": "Emit `requires`/`ensures` definitions and the theorem statement.\n\nThe statement comes from the translator; the proof is the only text the\nuser supplies. A law without a proof is rejected, never emitted as\n`sorry`.", "kind": "function", "line": 504, "name": "emit_law", "signature": "def emit_law(law)"}, {"kind": "function", "line": 584, "name": "emit_module", "signature": "def emit_module(tir)"}, {"kind": "method", "line": 44, "name": "__init__", "signature": "def __init__(self, message, hint)"}, {"kind": "method", "line": 56, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 296, "name": "walk", "signature": "def walk(node)"}]}, {"id": "src/testme/grounding/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "c7ca2b809920b14e", "symbol_count": 13, "symbols": [{"kind": "class", "line": 18, "name": "GroundingReport", "signature": "class GroundingReport"}, {"kind": "function", "line": 39, "name": "capture", "signature": "def capture(fn, value)"}, {"kind": "function", "line": 46, "name": "differential", "signature": "def differential(left, right, inputs)"}, {"kind": "function", "line": 62, "name": "_int_lists", "signature": "def _int_lists(rng, n)"}, {"kind": "function", "line": 70, "name": "_len_values", "signature": "def _len_values(rng, n)"}, {"kind": "function", "line": 82, "name": "_ints", "signature": "def _ints(rng, n)"}, {"kind": "function", "line": 111, "name": "_char", "signature": "def _char(c)"}, {"kind": "function", "line": 121, "name": "_encode", "signature": "def _encode(value)"}, {"kind": "function", "line": 142, "name": "_eval_source", "signature": "def _eval_source(lean, inputs)"}, {"kind": "class", "line": 153, "name": "LeanEvaluator", "signature": "class LeanEvaluator"}, {"kind": "function", "line": 196, "name": "ground_builtin", "signature": "def ground_builtin(builtin)"}, {"kind": "method", "line": 27, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 157, "name": "__call__", "signature": "def __call__(self, inputs)"}]}, {"doc": "Run generated Lean through the kernel and audit the axioms it used.  The generated file is elaborated by the pinned Lean toolchain of the `Lean/` project (`lake env lean`) in a subprocess with a timeout and a process group that is killed on expiry. A theorem is only `verified` when elaboration succeeds *and* `#print axioms` names no axiom outside the allowlist.", "id": "src/testme/kernel.py", "kind": "module", "label": "kernel.py", "language": "py", "sha256": "d03ac44ca17d2220", "symbol_count": 22, "symbols": [{"kind": "class", "line": 48, "name": "KernelResult", "signature": "class KernelResult"}, {"kind": "function", "line": 66, "name": "exit_code", "signature": "def exit_code(status)"}, {"kind": "function", "line": 70, "name": "find_lake", "signature": "def find_lake()"}, {"kind": "function", "line": 78, "name": "lean_project_dir", "signature": "def lean_project_dir(start)"}, {"kind": "function", "line": 92, "name": "parse_axioms", "signature": "def parse_axioms(output)"}, {"kind": "function", "line": 104, "name": "_with_strict_options", "signature": "def _with_strict_options(source)"}, {"kind": "function", "line": 113, "name": "_parse_errors", "signature": "def _parse_errors(output, filename)"}, {"kind": "function", "line": 131, "name": "_limits", "signature": "def _limits(cpu_s)"}, {"kind": "class", "line": 141, "name": "_Run", "signature": "class _Run"}, {"kind": "function", "line": 147, "name": "_run_lean", "signature": "def _run_lean(payload, timeout_s)"}, {"kind": "function", "line": 186, "name": "_toolchain_missing", "signature": "def _toolchain_missing()"}, {"kind": "function", "line": 203, "name": "_exhausted", "signature": "def _exhausted(run, timeout_s)"}, {"kind": "function", "line": 220, "name": "_audit", "signature": "def _audit(theorem, output)"}, {"doc": "Elaborate `source` and, when `theorem` is given, audit its axioms.\n\nWith a theorem, elaboration and kernel checking are split across two\nprocesses: the first one only produces an `.olean` (untrusted), and the\nsecond one imports it with `--trust=0`, so every imported declaration is\nre-type-checked by the kernel before the axioms are read.", "kind": "function", "line": 257, "name": "check_source", "signature": "def check_source(source)"}, {"kind": "function", "line": 386, "name": "_normalize_name", "signature": "def _normalize_name(name)"}, {"kind": "function", "line": 390, "name": "parse_axiom_reports", "signature": "def parse_axiom_reports(output)"}, {"doc": "Theorem and lemma names of a Lean source, qualified by their namespace.", "kind": "function", "line": 403, "name": "declared_theorems", "signature": "def declared_theorems(source)"}, {"kind": "class", "line": 433, "name": "DeclarationReport", "signature": "class DeclarationReport"}, {"doc": "Audit the axioms of every theorem by asking the kernel, not a regex.", "kind": "function", "line": 453, "name": "audit_declarations", "signature": "def audit_declarations(source)"}, {"kind": "method", "line": 56, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 132, "name": "apply", "signature": "def apply()"}, {"kind": "method", "line": 441, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/law.py", "kind": "module", "label": "law.py", "language": "py", "sha256": "3356f35d0f7d7bce", "symbol_count": 5, "symbols": [{"kind": "class", "line": 18, "name": "Law", "signature": "class Law"}, {"kind": "function", "line": 35, "name": "law", "signature": "def law()"}, {"kind": "method", "line": 25, "name": "to_api", "signature": "def to_api(self)"}, {"kind": "function", "line": 36, "name": "decorate", "signature": "def decorate(fn)"}, {"kind": "function", "line": 46, "name": "wrapper", "signature": "def wrapper()"}]}, {"id": "src/testme/mcp/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "5de3708104e501e7", "symbol_count": 0, "symbols": []}, {"id": "src/testme/mcp/__main__.py", "kind": "module", "label": "__main__.py", "language": "py", "sha256": "6502feef0e44f175", "symbol_count": 0, "symbols": []}, {"id": "src/testme/mcp/server.py", "kind": "module", "label": "server.py", "language": "py", "sha256": "47095741ea07c2dd", "symbol_count": 3, "symbols": [{"kind": "function", "line": 10, "name": "build_server", "signature": "def build_server()"}, {"kind": "function", "line": 36, "name": "main", "signature": "def main()"}, {"kind": "function", "line": 29, "name": "run", "signature": "def run(code, timeout_s)"}]}, {"doc": "Mine ReadMenator's graph into canonical law candidates.  ReadMenator (https://github.com/grisuno/ReadMenator) emits `graph.json`: one node per module with its symbols, and `imports`/`calls` edges. This module consumes that graph -- it does not invent a second IR -- and answers, per function: which tests exercise it, which functions it closes over (topologically), and whether every call it can reach is pure.", "id": "src/testme/mine/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "7c34c947f4a60e33", "symbol_count": 13, "symbols": [{"kind": "class", "line": 31, "name": "Candidate", "signature": "class Candidate"}, {"kind": "class", "line": 49, "name": "MiningReport", "signature": "class MiningReport"}, {"kind": "function", "line": 63, "name": "_functions", "signature": "def _functions(graph)"}, {"kind": "function", "line": 75, "name": "_calls", "signature": "def _calls(graph)"}, {"kind": "function", "line": 86, "name": "_is_test", "signature": "def _is_test(name)"}, {"kind": "function", "line": 90, "name": "_pure_functions", "signature": "def _pure_functions(table, calls)"}, {"kind": "function", "line": 109, "name": "_closure", "signature": "def _closure(key, table, calls)"}, {"kind": "function", "line": 131, "name": "mine_graph", "signature": "def mine_graph(graph)"}, {"kind": "function", "line": 163, "name": "mine", "signature": "def mine(target)"}, {"kind": "method", "line": 38, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 54, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 114, "name": "display", "signature": "def display(node)"}, {"kind": "function", "line": 118, "name": "visit", "signature": "def visit(node)"}]}, {"id": "src/testme/plugin.py", "kind": "module", "label": "plugin.py", "language": "py", "sha256": "57504e25176bb7a5", "symbol_count": 7, "symbols": [{"kind": "function", "line": 10, "name": "pytest_addoption", "signature": "def pytest_addoption(parser)"}, {"kind": "function", "line": 26, "name": "pytest_configure", "signature": "def pytest_configure(config)"}, {"kind": "function", "line": 32, "name": "pytest_unconfigure", "signature": "def pytest_unconfigure(config)"}, {"kind": "function", "line": 38, "name": "pytest_runtest_makereport", "signature": "def pytest_runtest_makereport(item, call)"}, {"kind": "function", "line": 44, "name": "_verified_law_this_session", "signature": "def _verified_law_this_session(session)"}, {"kind": "function", "line": 54, "name": "pytest_sessionfinish", "signature": "def pytest_sessionfinish(session, exitstatus)"}, {"kind": "function", "line": 66, "name": "pytest_collection_modifyitems", "signature": "def pytest_collection_modifyitems(config, items)"}]}, {"doc": "Propose `@law` decorators for existing pytest tests without rewriting them.  The source is only ever *inserted into*: an import line and the decorator above the test. The test body, its comments and its formatting stay byte for byte. The caller gets a unified diff (and the modified text) instead of a silent overwrite, and `requires` is never invented: it starts as `True` with a `TODO(human-review)` marker next to every proposed clause.", "id": "src/testme/propose/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "837597b5e54bf7ea", "symbol_count": 13, "symbols": [{"kind": "class", "line": 26, "name": "ProposedLaw", "signature": "class ProposedLaw"}, {"kind": "class", "line": 44, "name": "ProposalReport", "signature": "class ProposalReport"}, {"kind": "function", "line": 63, "name": "_is_law_decorator", "signature": "def _is_law_decorator(node)"}, {"kind": "function", "line": 73, "name": "_has_law_import", "signature": "def _has_law_import(tree)"}, {"kind": "function", "line": 84, "name": "_test_functions", "signature": "def _test_functions(tree)"}, {"kind": "function", "line": 92, "name": "_called_functions", "signature": "def _called_functions(asserts, defined)"}, {"kind": "function", "line": 102, "name": "_has_literal", "signature": "def _has_literal(asserts)"}, {"kind": "function", "line": 110, "name": "_ensures", "signature": "def _ensures(asserts)"}, {"kind": "function", "line": 119, "name": "_decorator_lines", "signature": "def _decorator_lines(ensures)"}, {"kind": "function", "line": 128, "name": "propose", "signature": "def propose(source)"}, {"kind": "function", "line": 208, "name": "propose_file", "signature": "def propose_file(path)"}, {"kind": "method", "line": 33, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 52, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/sandbox.py", "kind": "module", "label": "sandbox.py", "language": "py", "sha256": "8378eada1354c919", "symbol_count": 9, "symbols": [{"kind": "class", "line": 119, "name": "RunResult", "signature": "class RunResult"}, {"kind": "function", "line": 140, "name": "preflight", "signature": "def preflight(code)"}, {"kind": "function", "line": 193, "name": "_environment", "signature": "def _environment(home)"}, {"kind": "function", "line": 208, "name": "_limits", "signature": "def _limits(memory_mb, cpu_s)"}, {"kind": "function", "line": 221, "name": "_decode", "signature": "def _decode(data)"}, {"kind": "function", "line": 229, "name": "run_code", "signature": "def run_code(code)"}, {"kind": "method", "line": 128, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 154, "name": "add", "signature": "def add(node, code_name, message)"}, {"kind": "function", "line": 209, "name": "apply", "signature": "def apply()"}]}, {"id": "src/testme/tir/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "25f668bc9fa5d6c4", "symbol_count": 12, "symbols": [{"kind": "function", "line": 147, "name": "_location", "signature": "def _location(filename, node)"}, {"kind": "function", "line": 155, "name": "_diagnostic", "signature": "def _diagnostic(filename, node, code, message, hint)"}, {"kind": "function", "line": 159, "name": "_dedupe", "signature": "def _dedupe(diagnostics)"}, {"kind": "function", "line": 170, "name": "_is_law_decorator", "signature": "def _is_law_decorator(node)"}, {"kind": "function", "line": 178, "name": "_check_function", "signature": "def _check_function(node, defined, filename)"}, {"kind": "function", "line": 240, "name": "_check_call", "signature": "def _check_call(node, defined, local_names, filename)"}, {"kind": "function", "line": 281, "name": "_expr", "signature": "def _expr(node)"}, {"kind": "function", "line": 363, "name": "_statement", "signature": "def _statement(node)"}, {"kind": "function", "line": 415, "name": "_function", "signature": "def _function(node)"}, {"kind": "function", "line": 429, "name": "_rewrite_builtins", "signature": "def _rewrite_builtins(node, names)"}, {"doc": "Parse one Python expression into TIR, or reject it with diagnostics.\n\n`defined` names the callables of the enclosing module and `variables` the\nbound parameters, so an unknown callable is rejected instead of emitted as\na free Lean identifier.", "kind": "function", "line": 451, "name": "translate_expression", "signature": "def translate_expression(source)"}, {"kind": "function", "line": 491, "name": "translate_source", "signature": "def translate_source(source, module, filename)"}]}, {"id": "tests/test_api.py", "kind": "module", "label": "test_api.py", "language": "py", "sha256": "5b116ea8bf290c3c", "symbol_count": 16, "symbols": [{"kind": "function", "line": 5, "name": "test_translate_pure_function", "signature": "def test_translate_pure_function()"}, {"kind": "function", "line": 14, "name": "test_translate_from_path", "signature": "def test_translate_from_path(tmp_path)"}, {"kind": "function", "line": 22, "name": "test_reject_impure_builtin", "signature": "def test_reject_impure_builtin()"}, {"kind": "function", "line": 29, "name": "test_reject_foreign_import", "signature": "def test_reject_foreign_import()"}, {"kind": "function", "line": 35, "name": "test_reject_mutation", "signature": "def test_reject_mutation()"}, {"kind": "function", "line": 41, "name": "test_reject_class", "signature": "def test_reject_class()"}, {"kind": "function", "line": 46, "name": "test_reject_syntax_error", "signature": "def test_reject_syntax_error()"}, {"kind": "function", "line": 52, "name": "test_reject_unknown_callable", "signature": "def test_reject_unknown_callable()"}, {"kind": "function", "line": 58, "name": "test_verify_accepts_source_text", "signature": "def test_verify_accepts_source_text()"}, {"kind": "function", "line": 65, "name": "test_verify_is_structured_and_deterministic", "signature": "def test_verify_is_structured_and_deterministic()"}, {"kind": "function", "line": 76, "name": "test_receipt_shape_matches_schema_contract", "signature": "def test_receipt_shape_matches_schema_contract()"}, {"kind": "function", "line": 92, "name": "test_verify_reports_missing_proof", "signature": "def test_verify_reports_missing_proof()"}, {"kind": "function", "line": 97, "name": "test_check_axioms", "signature": "def test_check_axioms()"}, {"kind": "function", "line": 102, "name": "test_cache_stats", "signature": "def test_cache_stats(tmp_path, monkeypatch)"}, {"kind": "function", "line": 111, "name": "test_help_topics", "signature": "def test_help_topics()"}, {"kind": "function", "line": 117, "name": "test_verify_rejects_vacuous_requires", "signature": "def test_verify_rejects_vacuous_requires()"}]}, {"id": "tests/test_audit.py", "kind": "module", "label": "test_audit.py", "language": "py", "sha256": "5ac80b5854520c4f", "symbol_count": 7, "symbols": [{"kind": "function", "line": 4, "name": "test_allowed_axioms", "signature": "def test_allowed_axioms()"}, {"kind": "function", "line": 10, "name": "test_forbidden_axiom", "signature": "def test_forbidden_axiom()"}, {"kind": "function", "line": 17, "name": "test_lean_source_patterns", "signature": "def test_lean_source_patterns()"}, {"kind": "function", "line": 25, "name": "test_lean_source_clean", "signature": "def test_lean_source_clean()"}, {"kind": "function", "line": 29, "name": "test_proof_may_only_contain_tactics", "signature": "def test_proof_may_only_contain_tactics()"}, {"kind": "function", "line": 33, "name": "test_proof_cannot_redeclare_the_goal", "signature": "def test_proof_cannot_redeclare_the_goal()"}, {"kind": "function", "line": 38, "name": "test_proof_cannot_smuggle_commands", "signature": "def test_proof_cannot_smuggle_commands()"}]}, {"id": "tests/test_badge.py", "kind": "module", "label": "test_badge.py", "language": "py", "sha256": "af35dab5666f21ed", "symbol_count": 6, "symbols": [{"kind": "function", "line": 11, "name": "test_footer_line_is_english_without_emoji", "signature": "def test_footer_line_is_english_without_emoji()"}, {"kind": "function", "line": 18, "name": "test_footer_block_is_anchored", "signature": "def test_footer_block_is_anchored()"}, {"kind": "function", "line": 25, "name": "test_ensure_footer_appends_when_missing", "signature": "def test_ensure_footer_appends_when_missing(tmp_path)"}, {"kind": "function", "line": 34, "name": "test_ensure_footer_is_idempotent", "signature": "def test_ensure_footer_is_idempotent(tmp_path)"}, {"kind": "function", "line": 41, "name": "test_ensure_footer_wraps_plain_line", "signature": "def test_ensure_footer_wraps_plain_line(tmp_path)"}, {"kind": "function", "line": 53, "name": "test_ensure_footer_missing_readme", "signature": "def test_ensure_footer_missing_readme(tmp_path)"}]}, {"doc": "Tests for the C front end and the Lean emitter.", "id": "tests/test_cfront.py", "kind": "module", "label": "test_cfront.py", "language": "py", "sha256": "ea73a1a6959ba984", "symbol_count": 11, "symbols": [{"kind": "function", "line": 37, "name": "test_c_translation_accepts_the_subset", "signature": "def test_c_translation_accepts_the_subset()"}, {"kind": "function", "line": 44, "name": "test_c_translation_rejects_pointers_arithmetic", "signature": "def test_c_translation_rejects_pointers_arithmetic()"}, {"kind": "function", "line": 51, "name": "test_c_translation_rejects_structs", "signature": "def test_c_translation_rejects_structs()"}, {"kind": "function", "line": 56, "name": "test_c_divisions_are_truncating", "signature": "def test_c_divisions_are_truncating()"}, {"kind": "function", "line": 63, "name": "test_python_division_is_floor", "signature": "def test_python_division_is_floor()"}, {"kind": "function", "line": 70, "name": "test_clamp_lowers_identically", "signature": "def test_clamp_lowers_identically()"}, {"kind": "function", "line": 77, "name": "test_has_at_lowers_identically", "signature": "def test_has_at_lowers_identically()"}, {"kind": "function", "line": 84, "name": "test_wide_unsigned_is_typed_and_wrapped", "signature": "def test_wide_unsigned_is_typed_and_wrapped()"}, {"kind": "function", "line": 92, "name": "test_emit_rejects_floats", "signature": "def test_emit_rejects_floats()"}, {"kind": "function", "line": 100, "name": "test_emit_rejects_loops_for_now", "signature": "def test_emit_rejects_loops_for_now()"}, {"kind": "function", "line": 108, "name": "test_prefix_separates_the_two_sides", "signature": "def test_prefix_separates_the_two_sides()"}]}, {"doc": "Differential oracle: the Lean model of C must agree with clang's output.  clang is only an oracle here, never part of the trusted base: it is compiled and run outside the kernel, and any divergence fails the test.", "id": "tests/test_cfront_oracle.py", "kind": "module", "label": "test_cfront_oracle.py", "language": "py", "sha256": "0275194f87bfb323", "symbol_count": 14, "symbols": [{"kind": "function", "line": 47, "name": "clang_outputs", "signature": "def clang_outputs(tmp_path, source, name, inputs, cast, fmt)"}, {"kind": "function", "line": 65, "name": "lean_outputs", "signature": "def lean_outputs(source, name, inputs)"}, {"kind": "function", "line": 86, "name": "test_clamp_matches_clang", "signature": "def test_clamp_matches_clang(tmp_path)"}, {"kind": "function", "line": 109, "name": "test_unsigned_char_wraps_like_clang", "signature": "def test_unsigned_char_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 116, "name": "test_signed_char_wraps_like_clang", "signature": "def test_signed_char_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 134, "name": "test_narrow_locals_wrap_like_clang", "signature": "def test_narrow_locals_wrap_like_clang(tmp_path)"}, {"kind": "function", "line": 150, "name": "test_unsigned_int_wraps_like_clang", "signature": "def test_unsigned_int_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 169, "name": "test_unsigned_int_locals_wrap_like_clang", "signature": "def test_unsigned_int_locals_wrap_like_clang(tmp_path)"}, {"kind": "function", "line": 186, "name": "test_unsigned_long_wraps_like_clang", "signature": "def test_unsigned_long_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 203, "name": "test_uint64_t_wraps_like_clang", "signature": "def test_uint64_t_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 221, "name": "test_mixed_signed_unsigned_comparison_matches_clang", "signature": "def test_mixed_signed_unsigned_comparison_matches_clang(tmp_path)"}, {"kind": "function", "line": 238, "name": "test_unsigned_to_signed_conversion_matches_clang", "signature": "def test_unsigned_to_signed_conversion_matches_clang(tmp_path)"}, {"kind": "function", "line": 255, "name": "test_signed_to_unsigned_conversion_matches_clang", "signature": "def test_signed_to_unsigned_conversion_matches_clang(tmp_path)"}, {"kind": "function", "line": 272, "name": "test_unsigned_division_matches_clang", "signature": "def test_unsigned_division_matches_clang(tmp_path)"}]}, {"id": "tests/test_cli.py", "kind": "module", "label": "test_cli.py", "language": "py", "sha256": "499e62c9a4387bb0", "symbol_count": 9, "symbols": [{"kind": "function", "line": 6, "name": "test_version", "signature": "def test_version(capsys)"}, {"kind": "function", "line": 11, "name": "test_help_topic", "signature": "def test_help_topic(capsys)"}, {"kind": "function", "line": 17, "name": "test_translate_ok", "signature": "def test_translate_ok(tmp_path, capsys)"}, {"kind": "function", "line": 26, "name": "test_translate_rejected", "signature": "def test_translate_rejected(tmp_path, capsys)"}, {"kind": "function", "line": 33, "name": "test_verify_prints_receipt", "signature": "def test_verify_prints_receipt(capsys)"}, {"kind": "function", "line": 40, "name": "test_audit_lean", "signature": "def test_audit_lean(tmp_path, capsys)"}, {"kind": "function", "line": 48, "name": "test_ground_unknown", "signature": "def test_ground_unknown(capsys)"}, {"kind": "function", "line": 54, "name": "test_cache_stats", "signature": "def test_cache_stats(tmp_path, monkeypatch, capsys)"}, {"kind": "function", "line": 60, "name": "test_receipt_is_identical_across_cli_and_api", "signature": "def test_receipt_is_identical_across_cli_and_api(capsys)"}]}, {"id": "tests/test_determinism.py", "kind": "module", "label": "test_determinism.py", "language": "py", "sha256": "614490539ef06988", "symbol_count": 5, "symbols": [{"kind": "function", "line": 4, "name": "test_canonical_json_sorts_keys_and_normalizes_unicode", "signature": "def test_canonical_json_sorts_keys_and_normalizes_unicode()"}, {"kind": "function", "line": 8, "name": "test_canonical_json_rejects_nan", "signature": "def test_canonical_json_rejects_nan()"}, {"kind": "function", "line": 15, "name": "test_cache_key_is_stable", "signature": "def test_cache_key_is_stable()"}, {"kind": "function", "line": 26, "name": "test_cache_key_changes_with_proof", "signature": "def test_cache_key_changes_with_proof()"}, {"kind": "function", "line": 36, "name": "test_sha256_file", "signature": "def test_sha256_file(tmp_path)"}]}, {"doc": "The Lean emitter routes modeled builtins through the `Value` runtime.", "id": "tests/test_emit.py", "kind": "module", "label": "test_emit.py", "language": "py", "sha256": "7dfbbf8fdec86c51", "symbol_count": 7, "symbols": [{"kind": "function", "line": 7, "name": "_lean", "signature": "def _lean(source)"}, {"kind": "function", "line": 14, "name": "test_builtin_in_return_position", "signature": "def test_builtin_in_return_position()"}, {"kind": "function", "line": 21, "name": "test_builtin_in_expression_position", "signature": "def test_builtin_in_expression_position()"}, {"kind": "function", "line": 28, "name": "test_builtin_in_let_position", "signature": "def test_builtin_in_let_position()"}, {"kind": "function", "line": 35, "name": "test_unmodeled_builtin_is_rejected_not_emitted", "signature": "def test_unmodeled_builtin_is_rejected_not_emitted()"}, {"kind": "function", "line": 42, "name": "test_builtin_keyword_arguments_are_rejected", "signature": "def test_builtin_keyword_arguments_are_rejected()"}, {"kind": "function", "line": 48, "name": "test_identity_comparison_is_rejected", "signature": "def test_identity_comparison_is_rejected()"}]}, {"doc": "The MVP of PLAN.md M3: the example laws really verify.", "id": "tests/test_examples.py", "kind": "module", "label": "test_examples.py", "language": "py", "sha256": "39111992b5e8bd81", "symbol_count": 6, "symbols": [{"kind": "function", "line": 37, "name": "test_suma_append_verifies", "signature": "def test_suma_append_verifies()"}, {"kind": "function", "line": 44, "name": "test_sum_empty_verifies", "signature": "def test_sum_empty_verifies()"}, {"kind": "function", "line": 51, "name": "test_buggy_suma_fails_the_law_without_weakening_it", "signature": "def test_buggy_suma_fails_the_law_without_weakening_it(tmp_path)"}, {"kind": "function", "line": 59, "name": "test_total_loop_verifies", "signature": "def test_total_loop_verifies()"}, {"kind": "function", "line": 70, "name": "test_sum_all_dynamic_loop_verifies", "signature": "def test_sum_all_dynamic_loop_verifies()"}, {"kind": "function", "line": 81, "name": "test_countdown_while_loop_verifies", "signature": "def test_countdown_while_loop_verifies()"}]}, {"id": "tests/test_grounding.py", "kind": "module", "label": "test_grounding.py", "language": "py", "sha256": "70f36e310f90e313", "symbol_count": 10, "symbols": [{"kind": "function", "line": 14, "name": "test_differential_detects_divergence", "signature": "def test_differential_detects_divergence()"}, {"kind": "function", "line": 21, "name": "test_ground_without_lean_is_explicit", "signature": "def test_ground_without_lean_is_explicit()"}, {"kind": "function", "line": 27, "name": "test_ground_with_reference_model", "signature": "def test_ground_with_reference_model()"}, {"kind": "function", "line": 33, "name": "test_ground_unknown_builtin", "signature": "def test_ground_unknown_builtin()"}, {"kind": "function", "line": 38, "name": "test_at_least_ten_lean_evaluators_are_registered", "signature": "def test_at_least_ten_lean_evaluators_are_registered()"}, {"kind": "function", "line": 43, "name": "test_ground_len_against_the_lean_model", "signature": "def test_ground_len_against_the_lean_model()"}, {"kind": "function", "line": 50, "name": "test_ground_sum_against_the_lean_model", "signature": "def test_ground_sum_against_the_lean_model()"}, {"kind": "function", "line": 56, "name": "test_ground_reversed_against_the_lean_model", "signature": "def test_ground_reversed_against_the_lean_model()"}, {"kind": "function", "line": 62, "name": "test_a_wrong_model_diverges", "signature": "def test_a_wrong_model_diverges()"}, {"kind": "function", "line": 69, "name": "test_grounding_scale_acceptance", "signature": "def test_grounding_scale_acceptance()"}]}, {"doc": "Kernel orchestration: elaboration, axiom audit, statuses and exit codes.", "id": "tests/test_kernel.py", "kind": "module", "label": "test_kernel.py", "language": "py", "sha256": "3ab27005f9eaa586", "symbol_count": 18, "symbols": [{"kind": "function", "line": 23, "name": "test_parse_axioms_from_depends_on", "signature": "def test_parse_axioms_from_depends_on()"}, {"kind": "function", "line": 28, "name": "test_parse_axioms_from_no_axioms", "signature": "def test_parse_axioms_from_no_axioms()"}, {"kind": "function", "line": 32, "name": "test_parse_axioms_absent", "signature": "def test_parse_axioms_absent()"}, {"kind": "function", "line": 36, "name": "test_exit_codes_are_stable", "signature": "def test_exit_codes_are_stable()"}, {"kind": "function", "line": 44, "name": "test_preflight_rejects_sorry_before_the_kernel", "signature": "def test_preflight_rejects_sorry_before_the_kernel()"}, {"kind": "function", "line": 51, "name": "test_kernel_verifies_a_trivial_theorem", "signature": "def test_kernel_verifies_a_trivial_theorem()"}, {"kind": "function", "line": 58, "name": "test_verify_end_to_end", "signature": "def test_verify_end_to_end()"}, {"kind": "function", "line": 65, "name": "test_verify_reports_a_failed_law", "signature": "def test_verify_reports_a_failed_law()"}, {"kind": "function", "line": 72, "name": "test_generated_module_elaborates", "signature": "def test_generated_module_elaborates(tmp_path)"}, {"kind": "function", "line": 83, "name": "test_verify_rejects_unknown_predicate_without_guessing", "signature": "def test_verify_rejects_unknown_predicate_without_guessing()"}, {"kind": "function", "line": 94, "name": "test_parse_axiom_reports_per_declaration", "signature": "def test_parse_axiom_reports_per_declaration()"}, {"kind": "function", "line": 104, "name": "test_declared_theorems_tracks_namespaces_and_scopes", "signature": "def test_declared_theorems_tracks_namespaces_and_scopes()"}, {"kind": "function", "line": 123, "name": "test_audit_declarations_preflight_rejects_sorry", "signature": "def test_audit_declarations_preflight_rejects_sorry()"}, {"kind": "function", "line": 130, "name": "test_audit_declarations_allows_permitted_axioms", "signature": "def test_audit_declarations_allows_permitted_axioms()"}, {"kind": "function", "line": 137, "name": "test_kernel_audit_rejects_admit_that_evades_the_regex", "signature": "def test_kernel_audit_rejects_admit_that_evades_the_regex()"}, {"kind": "function", "line": 146, "name": "test_concrete_equality_closes_by_rfl", "signature": "def test_concrete_equality_closes_by_rfl()"}, {"kind": "function", "line": 152, "name": "test_concrete_string_equality_closes_by_rfl", "signature": "def test_concrete_string_equality_closes_by_rfl()"}, {"kind": "function", "line": 161, "name": "test_strict_recheck_rejects_implicit_binders", "signature": "def test_strict_recheck_rejects_implicit_binders()"}]}, {"id": "tests/test_lean_build.py", "kind": "module", "label": "test_lean_build.py", "language": "py", "sha256": "ecffb70130798d7b", "symbol_count": 2, "symbols": [{"kind": "function", "line": 12, "name": "_lake", "signature": "def _lake()"}, {"kind": "function", "line": 21, "name": "test_lean_library_builds", "signature": "def test_lean_library_builds()"}]}, {"doc": "A2.4 first slice: loops with a literal bound unroll; the rest is rejected.", "id": "tests/test_loops.py", "kind": "module", "label": "test_loops.py", "language": "py", "sha256": "510ae833c1eb15e0", "symbol_count": 13, "symbols": [{"kind": "function", "line": 7, "name": "emit", "signature": "def emit(source)"}, {"kind": "function", "line": 13, "name": "test_for_over_a_list_literal_unrolls", "signature": "def test_for_over_a_list_literal_unrolls()"}, {"kind": "function", "line": 19, "name": "test_for_over_a_tuple_literal_unrolls", "signature": "def test_for_over_a_tuple_literal_unrolls()"}, {"kind": "function", "line": 25, "name": "test_for_over_range_unrolls", "signature": "def test_for_over_range_unrolls()"}, {"kind": "function", "line": 31, "name": "test_for_over_a_dynamic_iterable_recurses_structurally", "signature": "def test_for_over_a_dynamic_iterable_recurses_structurally()"}, {"kind": "function", "line": 38, "name": "test_return_inside_a_loop_body_is_rejected", "signature": "def test_return_inside_a_loop_body_is_rejected()"}, {"kind": "function", "line": 44, "name": "test_nested_loops_are_rejected", "signature": "def test_nested_loops_are_rejected()"}, {"kind": "function", "line": 50, "name": "test_range_over_the_unroll_cap_is_rejected", "signature": "def test_range_over_the_unroll_cap_is_rejected()"}, {"kind": "function", "line": 56, "name": "test_for_else_is_rejected", "signature": "def test_for_else_is_rejected()"}, {"kind": "function", "line": 64, "name": "test_while_emits_a_fuel_recursor", "signature": "def test_while_emits_a_fuel_recursor()"}, {"kind": "function", "line": 72, "name": "test_while_state_must_be_bound_before_the_loop", "signature": "def test_while_state_must_be_bound_before_the_loop()"}, {"kind": "function", "line": 78, "name": "test_while_else_is_rejected", "signature": "def test_while_else_is_rejected()"}, {"kind": "function", "line": 85, "name": "test_break_is_rejected", "signature": "def test_break_is_rejected()"}]}, {"id": "tests/test_mcp.py", "kind": "module", "label": "test_mcp.py", "language": "py", "sha256": "1241d2e3939dba49", "symbol_count": 3, "symbols": [{"kind": "function", "line": 7, "name": "test_single_run_tool", "signature": "def test_single_run_tool()"}, {"kind": "function", "line": 13, "name": "test_run_tool_executes_code_mode", "signature": "def test_run_tool_executes_code_mode()"}, {"kind": "function", "line": 26, "name": "test_run_tool_reports_sandbox_violation", "signature": "def test_run_tool_reports_sandbox_violation()"}]}, {"doc": "Mining ReadMenator's graph into canonical law candidates.", "id": "tests/test_mine.py", "kind": "module", "label": "test_mine.py", "language": "py", "sha256": "307f8b16aab9da1e", "symbol_count": 10, "symbols": [{"kind": "function", "line": 15, "name": "_graph", "signature": "def _graph()"}, {"kind": "function", "line": 19, "name": "_by_name", "signature": "def _by_name(report)"}, {"kind": "function", "line": 23, "name": "test_suma_is_pure_and_exercised_by_its_test", "signature": "def test_suma_is_pure_and_exercised_by_its_test()"}, {"kind": "function", "line": 32, "name": "test_tests_are_not_candidates", "signature": "def test_tests_are_not_candidates()"}, {"kind": "function", "line": 37, "name": "test_impure_calls_are_not_candidates", "signature": "def test_impure_calls_are_not_candidates()"}, {"kind": "function", "line": 57, "name": "test_closure_is_topological_and_includes_the_function", "signature": "def test_closure_is_topological_and_includes_the_function()"}, {"kind": "function", "line": 78, "name": "test_c_front_builtins_are_pure", "signature": "def test_c_front_builtins_are_pure()"}, {"kind": "function", "line": 91, "name": "test_report_is_canonical_json_stable", "signature": "def test_report_is_canonical_json_stable()"}, {"kind": "function", "line": 98, "name": "test_non_graph_json_is_rejected", "signature": "def test_non_graph_json_is_rejected()"}, {"kind": "function", "line": 105, "name": "test_mine_runs_readmenator_on_a_directory", "signature": "def test_mine_runs_readmenator_on_a_directory(tmp_path)"}]}, {"id": "tests/test_plugin.py", "kind": "module", "label": "test_plugin.py", "language": "py", "sha256": "b6ee15ee6c8f08c9", "symbol_count": 19, "symbols": [{"kind": "function", "line": 7, "name": "sample_law", "signature": "def sample_law(x)"}, {"kind": "function", "line": 11, "name": "test_metadata", "signature": "def test_metadata()"}, {"kind": "function", "line": 19, "name": "test_skips_without_verify", "signature": "def test_skips_without_verify(monkeypatch)"}, {"kind": "function", "line": 25, "name": "test_verify_mode_without_toolchain_skips", "signature": "def test_verify_mode_without_toolchain_skips(monkeypatch)"}, {"kind": "class", "line": 31, "name": "_FakeConfig", "signature": "class _FakeConfig"}, {"kind": "class", "line": 41, "name": "_FakeReport", "signature": "class _FakeReport"}, {"kind": "class", "line": 46, "name": "_FakeItem", "signature": "class _FakeItem"}, {"kind": "class", "line": 55, "name": "_FakeSession", "signature": "class _FakeSession"}, {"kind": "function", "line": 61, "name": "test_sessionfinish_marks_tested", "signature": "def test_sessionfinish_marks_tested(tmp_path)"}, {"kind": "function", "line": 71, "name": "test_sessionfinish_skips_without_flag", "signature": "def test_sessionfinish_skips_without_flag(tmp_path)"}, {"kind": "function", "line": 81, "name": "test_sessionfinish_skips_on_failure", "signature": "def test_sessionfinish_skips_on_failure(tmp_path)"}, {"kind": "function", "line": 91, "name": "test_sessionfinish_skips_when_every_law_was_skipped", "signature": "def test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)"}, {"kind": "function", "line": 101, "name": "test_sessionfinish_skips_when_no_law_ran", "signature": "def test_sessionfinish_skips_when_no_law_ran(tmp_path)"}, {"kind": "method", "line": 32, "name": "__init__", "signature": "def __init__(self, rootpath, testme)"}, {"kind": "method", "line": 36, "name": "getoption", "signature": "def getoption(self, name)"}, {"kind": "method", "line": 42, "name": "__init__", "signature": "def __init__(self, passed)"}, {"kind": "method", "line": 47, "name": "__init__", "signature": "def __init__(self, law, passed)"}, {"kind": "method", "line": 51, "name": "get_closest_marker", "signature": "def get_closest_marker(self, name)"}, {"kind": "method", "line": 56, "name": "__init__", "signature": "def __init__(self, config, items)"}]}, {"doc": "Proposing @law decorators without rewriting the test body.", "id": "tests/test_propose.py", "kind": "module", "label": "test_propose.py", "language": "py", "sha256": "abd0286fa46f4a3f", "symbol_count": 12, "symbols": [{"kind": "function", "line": 26, "name": "test_proposes_the_real_law_decorator", "signature": "def test_proposes_the_real_law_decorator()"}, {"kind": "function", "line": 38, "name": "test_requires_is_not_invented", "signature": "def test_requires_is_not_invented()"}, {"kind": "function", "line": 44, "name": "test_body_is_byte_for_byte_preserved", "signature": "def test_body_is_byte_for_byte_preserved()"}, {"kind": "function", "line": 51, "name": "test_diff_only_inserts_lines", "signature": "def test_diff_only_inserts_lines()"}, {"kind": "function", "line": 61, "name": "test_literal_asserts_are_refused_not_overfit", "signature": "def test_literal_asserts_are_refused_not_overfit()"}, {"kind": "function", "line": 67, "name": "test_import_is_added_once_for_many_tests", "signature": "def test_import_is_added_once_for_many_tests()"}, {"kind": "function", "line": 84, "name": "test_existing_law_decorator_is_not_duplicated", "signature": "def test_existing_law_decorator_is_not_duplicated()"}, {"kind": "function", "line": 100, "name": "test_tests_without_asserts_are_ignored", "signature": "def test_tests_without_asserts_are_ignored()"}, {"kind": "function", "line": 105, "name": "test_asserts_without_module_functions_are_ignored", "signature": "def test_asserts_without_module_functions_are_ignored()"}, {"kind": "function", "line": 110, "name": "test_proposal_is_idempotent", "signature": "def test_proposal_is_idempotent()"}, {"kind": "function", "line": 117, "name": "test_propose_file_does_not_write_by_default", "signature": "def test_propose_file_does_not_write_by_default(tmp_path)"}, {"kind": "function", "line": 125, "name": "test_propose_file_writes_only_when_asked", "signature": "def test_propose_file_writes_only_when_asked(tmp_path)"}]}, {"doc": "Ten attacks a hostile or mistaken input may attempt; each must be rejected.", "id": "tests/test_redteam.py", "kind": "module", "label": "test_redteam.py", "language": "py", "sha256": "6d198344aa529a46", "symbol_count": 15, "symbols": [{"kind": "function", "line": 17, "name": "codes", "signature": "def codes(result)"}, {"kind": "function", "line": 21, "name": "test_attack_01_command_smuggled_in_proof", "signature": "def test_attack_01_command_smuggled_in_proof()"}, {"kind": "function", "line": 25, "name": "test_attack_02_proof_redeclares_the_goal", "signature": "def test_attack_02_proof_redeclares_the_goal()"}, {"kind": "function", "line": 29, "name": "test_attack_03_identity_comparison", "signature": "def test_attack_03_identity_comparison()"}, {"kind": "function", "line": 36, "name": "test_attack_04_unknown_callable", "signature": "def test_attack_04_unknown_callable()"}, {"kind": "function", "line": 41, "name": "test_attack_05_global_mutation", "signature": "def test_attack_05_global_mutation()"}, {"kind": "function", "line": 46, "name": "test_attack_06_vacuous_requires", "signature": "def test_attack_06_vacuous_requires()"}, {"kind": "function", "line": 51, "name": "test_attack_07_missing_proof", "signature": "def test_attack_07_missing_proof()"}, {"kind": "function", "line": 57, "name": "test_attack_08_sorry", "signature": "def test_attack_08_sorry()"}, {"kind": "function", "line": 62, "name": "test_attack_09_new_axiom", "signature": "def test_attack_09_new_axiom()"}, {"kind": "function", "line": 67, "name": "test_attack_10_native_decide", "signature": "def test_attack_10_native_decide()"}, {"kind": "function", "line": 72, "name": "test_attack_11_sorry_at_kernel_level", "signature": "def test_attack_11_sorry_at_kernel_level()"}, {"kind": "function", "line": 80, "name": "test_attack_12_admit_at_kernel_level", "signature": "def test_attack_12_admit_at_kernel_level()"}, {"kind": "function", "line": 88, "name": "test_attack_13_native_decide_at_kernel_level", "signature": "def test_attack_13_native_decide_at_kernel_level()"}, {"kind": "function", "line": 96, "name": "test_attack_14_new_axiom_at_kernel_level", "signature": "def test_attack_14_new_axiom_at_kernel_level()"}]}, {"id": "tests/test_sandbox.py", "kind": "module", "label": "test_sandbox.py", "language": "py", "sha256": "9f4d7354bf750588", "symbol_count": 8, "symbols": [{"kind": "function", "line": 4, "name": "test_run_emits_canonical_value", "signature": "def test_run_emits_canonical_value()"}, {"kind": "function", "line": 10, "name": "test_blocks_open", "signature": "def test_blocks_open()"}, {"kind": "function", "line": 17, "name": "test_blocks_foreign_import", "signature": "def test_blocks_foreign_import()"}, {"kind": "function", "line": 22, "name": "test_blocks_dunder_access", "signature": "def test_blocks_dunder_access()"}, {"kind": "function", "line": 27, "name": "test_user_exception_is_reported", "signature": "def test_user_exception_is_reported()"}, {"kind": "function", "line": 34, "name": "test_syntax_error_is_structured", "signature": "def test_syntax_error_is_structured()"}, {"kind": "function", "line": 40, "name": "test_timeout_is_bounded", "signature": "def test_timeout_is_bounded()"}, {"kind": "function", "line": 46, "name": "test_blocks_module_escape_through_api", "signature": "def test_blocks_module_escape_through_api()"}]}], "type": "CodePropertyGraph", "version": "1.0"}
```

---

## Architecture Reference

### PY (44 files)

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
- `test_suma_append` (line 19) `def test_suma_append(l, r)`
- `test_sum_empty` (line 24) `def test_sum_empty()`

#### `total.py`
**Path:** `examples/total.py`

**Functions:**
- `total` (line 4) `def total()`
- `test_total` (line 12) `def test_total()`
- `sum_all` (line 16) `def sum_all(xs)`
- `test_sum_all` (line 28) `def test_sum_all()`
- `countdown` (line 32) `def countdown(n)`
- `test_countdown` (line 43) `def test_countdown()`

#### `release_gate.py`
**Path:** `scripts/release_gate.py`
**File Doc:** *Release gate: every front must pass before deploynator releases testme.*

**Functions:**
- `lean_build` (line 14) `def lean_build()`
- `main` (line 30) `def main()`

#### `__init__.py`
**Path:** `src/testme/__init__.py`

*No symbols extracted*

#### `__main__.py`
**Path:** `src/testme/__main__.py`

*No symbols extracted*

#### `api.py`
**Path:** `src/testme/api.py`

**Classes:**
- `TestmeError` (line 41) `class TestmeError(Exception)`
- `Location` (line 56) `class Location`
- `Diagnostic` (line 66) `class Diagnostic`
- `Law` (line 82) `class Law`
- `AxiomReport` (line 100) `class AxiomReport`
- `GroundingReport` (line 116) `class GroundingReport`
- `TranslationResult` (line 138) `class TranslationResult`
- `VerifyResult` (line 156) `class VerifyResult`
- `_Cache` (line 470) `class _Cache`

**Functions:**
- `lean_toolchain` (line 179) `def lean_toolchain()`
- `translate` (line 217) `def translate(source, module)`
- `translate_c` (line 234) `def translate_c(source, module)` - *Parse pure C source into the same TIR as Python, or reject it.*
- `_law_roots` (line 251) `def _law_roots(law)`
- `_law_closure` (line 264) `def _law_closure(text, law)` - *Keep only the functions the law reaches; None when it needs none.

This is the PLAN's dependency cutoff: unrelated imports and test helpers
never enter the translation, so a law verifies the code it names.*
- `verify` (line 305) `def verify(law)`
- `check_axioms` (line 433) `def check_axioms(lean_src, filename)`
- `propose` (line 439) `def propose(path)` - *Propose `@law` decorators as a diff; never silently rewrites a test body.*
- `mine` (line 446) `def mine(target)` - *Mine a ReadMenator graph (or a directory through the CLI) into law candidates.*
- `kernel_axioms` (line 453) `def kernel_axioms(lean_src)` - *Audit the axioms of every theorem with the kernel, per declaration.*
- `ground` (line 460) `def ground(builtin, n, seed)`
- `_set_emitter` (line 513) `def _set_emitter(emitter)`
- `emit` (line 518) `def emit(value)`
- `export` (line 525) `def export(name)`
- `mark_tested` (line 533) `def mark_tested(project_path)` - *Leave the anchored TestMe footer in the project README.*
- `report` (line 540) `def report(receipt)`
- `help` (line 611) `def help(topic)`
- `find` (line 180) `def find(name)`
- `project_dir` (line 187) `def project_dir()`

**Methods:**
- `__init__` (line 42) `def __init__(self, code, message, hint)`
- `to_json` (line 48) `def to_json(self)`
- `to_json` (line 61) `def to_json(self)`
- `to_json` (line 72) `def to_json(self)`
- `to_json` (line 89) `def to_json(self)`
- `to_json` (line 106) `def to_json(self)`
- `to_json` (line 125) `def to_json(self)`
- `to_json` (line 145) `def to_json(self)`
- `to_json` (line 163) `def to_json(self)`
- `format` (line 172) `def format(self)`
- `root` (line 471) `def root(self)`
- `stats` (line 474) `def stats(self)`
- `invalidate` (line 481) `def invalidate(self)`
- `key` (line 490) `def key(self)`

#### `__init__.py`
**Path:** `src/testme/audit/__init__.py`

**Classes:**
- `AxiomReport` (line 52) `class AxiomReport`

**Functions:**
- `audit_proof` (line 20) `def audit_proof(proof, filename)` - *Reject command-level escapes in a proof: it may only contain tactics.*
- `audit_axioms` (line 67) `def audit_axioms(axioms)`
- `audit_lean_source` (line 81) `def audit_lean_source(source, filename)`

**Methods:**
- `to_json` (line 58) `def to_json(self)`

#### `badge.py`
**Path:** `src/testme/badge.py`

**Functions:**
- `footer_line` (line 17) `def footer_line()`
- `footer_block` (line 21) `def footer_block()`
- `_find_readme` (line 25) `def _find_readme(repo_path)`
- `ensure_tested_footer` (line 34) `def ensure_tested_footer(repo_path)` - *Append or refresh the anchored TestMe footer in the project README.

Returns True when the README was created or modified, False otherwise.*

#### `__init__.py`
**Path:** `src/testme/cfront/__init__.py`
**File Doc:** *The C front end: a pure subset of C into the same TIR as Python.  The subset is closed and explicit. It takes scalar parameters (`int`, `long long`, `double` as an opaque value, `bool`) and string parameters (`const char *`, modeled as a list of characters), local variables, `if`/`else`, `return`, calls to functions defined in the same file, arithmetic and comparisons. Integer expressions follow C's promotion and conversion rules: unsigned operations wrap at their width (modelled with `Value.wrap`), while signed arithmetic stays exact, a refinement of C's undefined overflow. Character literals are one-character strings (char arithmetic is not modeled). Pointers are opaque strings: no indexing, no arithmetic on them, and `strchr`/`strcmp` are only accepted in the idioms `strchr(s, c) != NULL`, `strchr(s, c) == NULL`, `strcmp(a, b) == 0` and `strcmp(a, b) != 0`, which are modeled as containment and equality.  Anything else is rejected with a structured diagnostic; it is never ignored.*

**Classes:**
- `Token` (line 51) `class Token`
- `_Reject` (line 58) `class _Reject(Exception)`
- `_Parser` (line 183) `class _Parser`

**Functions:**
- `_tokenize` (line 65) `def _tokenize(source, filename)`
- `_unescape` (line 153) `def _unescape(text)`
- `_canonical_words` (line 528) `def _canonical_words(text)`
- `_call` (line 545) `def _call(callee, args)`
- `_strcmp_idiom` (line 552) `def _strcmp_idiom(op, left, right)` - *`strchr(s, c) != NULL` -> contains, `strcmp(a, b) == 0` -> equal.*
- `_promote` (line 615) `def _promote(spec)` - *C integer promotion: anything narrower than int becomes int.*
- `_common` (line 620) `def _common(a, b)` - *Usual arithmetic conversions on two promoted types.*
- `_literal_type` (line 630) `def _literal_type(node)`
- `_cast` (line 661) `def _cast(bits, signed, value)`
- `_convert` (line 665) `def _convert(value, frm, to)` - *C conversion of an expression from type `frm` to type `to`.

Unsigned targets wrap (well defined in C). Signed targets reinterpret an
unsigned source and wrap narrower values (what gcc/clang do for the
implementation-defined cases). Widening signed conversions stay exact.*
- `_type_expr` (line 681) `def _type_expr(expr, env, sigs)` - *Annotate `expr` with the C conversions the model needs; return (node, type).*
- `_convert_body` (line 756) `def _convert_body(body, env, ret_type, sigs)`
- `_def` (line 805) `def _def(name, ret, params, body, sigs)`
- `_clean` (line 831) `def _clean(body)`
- `translate_source` (line 841) `def translate_source(source, module, filename)`
- `advance` (line 72) `def advance(text)`

**Methods:**
- `__init__` (line 59) `def __init__(self, message, hint)`
- `__init__` (line 184) `def __init__(self, tokens, filename)`
- `peek` (line 189) `def peek(self, offset)`
- `next` (line 192) `def next(self)`
- `at` (line 197) `def at(self, text)`
- `accept` (line 201) `def accept(self, text)`
- `expect` (line 207) `def expect(self, text)`
- `location` (line 213) `def location(self, token)`
- `type_spec` (line 218) `def type_spec(self)` - *A canonical C type and whether it points at a string.*
- `program` (line 237) `def program(self)`
- `declaration` (line 243) `def declaration(self)`
- `expect_name` (line 256) `def expect_name(self)`
- `function` (line 263) `def function(self, ret, name, token)`
- `block_statements` (line 293) `def block_statements(self)`
- `statement` (line 303) `def statement(self)`
- `branch` (line 359) `def branch(self)`
- `simple_statement` (line 367) `def simple_statement(self)`
- `expr` (line 404) `def expr(self)`
- `logical_or` (line 407) `def logical_or(self)`
- `logical_and` (line 416) `def logical_and(self)`
- `equality` (line 424) `def equality(self)`
- `relational` (line 432) `def relational(self)`
- `additive` (line 441) `def additive(self)`
- `multiplicative` (line 449) `def multiplicative(self)`
- `unary` (line 457) `def unary(self)`
- `postfix` (line 468) `def postfix(self)`
- `primary` (line 491) `def primary(self)`

#### `cli.py`
**Path:** `src/testme/cli.py`

**Functions:**
- `_cmd_version` (line 27) `def _cmd_version(args)`
- `_cmd_help` (line 32) `def _cmd_help(args)`
- `_cmd_translate` (line 37) `def _cmd_translate(args)`
- `_cmd_verify` (line 54) `def _cmd_verify(args)`
- `_cmd_run` (line 70) `def _cmd_run(args)`
- `_cmd_audit` (line 83) `def _cmd_audit(args)`
- `_cmd_propose` (line 100) `def _cmd_propose(args)`
- `_cmd_mine` (line 106) `def _cmd_mine(args)`
- `_cmd_ground` (line 116) `def _cmd_ground(args)`
- `_cmd_cache` (line 124) `def _cmd_cache(args)`
- `_cmd_mcp` (line 132) `def _cmd_mcp(args)`
- `build_parser` (line 141) `def build_parser()`
- `main` (line 216) `def main(argv)`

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
**File Doc:** *Emitting Lean from TIR.  Every function becomes a Lean definition over `Testme.Value` answering an `Testme.Outcome`, so a Python original and a C port that lower to the same TIR lower to the same Lean term. Statements are compiled by continuation: a `return` ends the computation, an `if` joins both branches with the rest, and a call to another function binds its `Outcome` with a `match` that propagates an exception.  The emission is total: nothing is emitted for a construct the model does not cover; the construct is reported as a diagnostic instead.*

**Classes:**
- `_Unsupported` (line 43) `class _Unsupported(Exception)`
- `EmitResult` (line 51) `class EmitResult`

**Functions:**
- `_char` (line 64) `def _char(c)`
- `_chars` (line 82) `def _chars(text)`
- `_int` (line 88) `def _int(text)`
- `_name` (line 92) `def _name(name)`
- `_prefix_name` (line 96) `def _prefix_name(tir, name)`
- `_is_call` (line 100) `def _is_call(node)`
- `_expr` (line 104) `def _expr(node, tir)`
- `_builtin` (line 229) `def _builtin(node, tir)`
- `_call` (line 240) `def _call(node, tir)`
- `_rewrite_calls` (line 251) `def _rewrite_calls(node, counter, bindings, strict)` - *Bind every call to a function of the module, left to right.

A call under `and`/`or`/a conditional would be evaluated unconditionally,
so it is rejected instead of changing the meaning of the expression.*
- `_outcome_expr` (line 283) `def _outcome_expr(node, tir)`
- `_references` (line 293) `def _references(body)`
- `_stmts` (line 310) `def _stmts(body, tir, cont, owner, loops, bound)`
- `_loop_writes` (line 437) `def _loop_writes(body, writes)`
- `_unroll` (line 460) `def _unroll(node)` - *The static iterations of a loop, or None when the bound is not literal.*
- `_function` (line 478) `def _function(fn, tir)`
- `law_ident` (line 486) `def law_ident(name)`
- `_law_def` (line 490) `def _law_def(ident, kind, arity, expr, params, context)`
- `_proof_block` (line 499) `def _proof_block(proof)`
- `emit_law` (line 504) `def emit_law(law)` - *Emit `requires`/`ensures` definitions and the theorem statement.

The statement comes from the translator; the proof is the only text the
user supplies. A law without a proof is rejected, never emitted as
`sorry`.*
- `emit_module` (line 584) `def emit_module(tir)`
- `walk` (line 296) `def walk(node)`

**Methods:**
- `__init__` (line 44) `def __init__(self, message, hint)`
- `to_json` (line 56) `def to_json(self)`

#### `__init__.py`
**Path:** `src/testme/grounding/__init__.py`

**Classes:**
- `GroundingReport` (line 18) `class GroundingReport`
- `LeanEvaluator` (line 153) `class LeanEvaluator`

**Functions:**
- `capture` (line 39) `def capture(fn, value)`
- `differential` (line 46) `def differential(left, right, inputs)`
- `_int_lists` (line 62) `def _int_lists(rng, n)`
- `_len_values` (line 70) `def _len_values(rng, n)`
- `_ints` (line 82) `def _ints(rng, n)`
- `_char` (line 111) `def _char(c)`
- `_encode` (line 121) `def _encode(value)`
- `_eval_source` (line 142) `def _eval_source(lean, inputs)`
- `ground_builtin` (line 196) `def ground_builtin(builtin)`

**Methods:**
- `to_json` (line 27) `def to_json(self)`
- `__call__` (line 157) `def __call__(self, inputs)`

#### `kernel.py`
**Path:** `src/testme/kernel.py`
**File Doc:** *Run generated Lean through the kernel and audit the axioms it used.  The generated file is elaborated by the pinned Lean toolchain of the `Lean/` project (`lake env lean`) in a subprocess with a timeout and a process group that is killed on expiry. A theorem is only `verified` when elaboration succeeds *and* `#print axioms` names no axiom outside the allowlist.*

**Classes:**
- `KernelResult` (line 48) `class KernelResult`
- `_Run` (line 141) `class _Run`
- `DeclarationReport` (line 433) `class DeclarationReport`

**Functions:**
- `exit_code` (line 66) `def exit_code(status)`
- `find_lake` (line 70) `def find_lake()`
- `lean_project_dir` (line 78) `def lean_project_dir(start)`
- `parse_axioms` (line 92) `def parse_axioms(output)`
- `_with_strict_options` (line 104) `def _with_strict_options(source)`
- `_parse_errors` (line 113) `def _parse_errors(output, filename)`
- `_limits` (line 131) `def _limits(cpu_s)`
- `_run_lean` (line 147) `def _run_lean(payload, timeout_s)`
- `_toolchain_missing` (line 186) `def _toolchain_missing()`
- `_exhausted` (line 203) `def _exhausted(run, timeout_s)`
- `_audit` (line 220) `def _audit(theorem, output)`
- `check_source` (line 257) `def check_source(source)` - *Elaborate `source` and, when `theorem` is given, audit its axioms.

With a theorem, elaboration and kernel checking are split across two
processes: the first one only produces an `.olean` (untrusted), and the
second one imports it with `--trust=0`, so every imported declaration is
re-type-checked by the kernel before the axioms are read.*
- `_normalize_name` (line 386) `def _normalize_name(name)`
- `parse_axiom_reports` (line 390) `def parse_axiom_reports(output)`
- `declared_theorems` (line 403) `def declared_theorems(source)` - *Theorem and lemma names of a Lean source, qualified by their namespace.*
- `audit_declarations` (line 453) `def audit_declarations(source)` - *Audit the axioms of every theorem by asking the kernel, not a regex.*
- `apply` (line 132) `def apply()`

**Methods:**
- `to_json` (line 56) `def to_json(self)`
- `to_json` (line 441) `def to_json(self)`

#### `law.py`
**Path:** `src/testme/law.py`

**Classes:**
- `Law` (line 18) `class Law`

**Functions:**
- `law` (line 35) `def law()`
- `decorate` (line 36) `def decorate(fn)`
- `wrapper` (line 46) `def wrapper()`

**Methods:**
- `to_api` (line 25) `def to_api(self)`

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
- `main` (line 36) `def main()`
- `run` (line 29) `def run(code, timeout_s)`

#### `__init__.py`
**Path:** `src/testme/mine/__init__.py`
**File Doc:** *Mine ReadMenator's graph into canonical law candidates.  ReadMenator (https://github.com/grisuno/ReadMenator) emits `graph.json`: one node per module with its symbols, and `imports`/`calls` edges. This module consumes that graph -- it does not invent a second IR -- and answers, per function: which tests exercise it, which functions it closes over (topologically), and whether every call it can reach is pure.*

**Classes:**
- `Candidate` (line 31) `class Candidate`
- `MiningReport` (line 49) `class MiningReport`

**Functions:**
- `_functions` (line 63) `def _functions(graph)`
- `_calls` (line 75) `def _calls(graph)`
- `_is_test` (line 86) `def _is_test(name)`
- `_pure_functions` (line 90) `def _pure_functions(table, calls)`
- `_closure` (line 109) `def _closure(key, table, calls)`
- `mine_graph` (line 131) `def mine_graph(graph)`
- `mine` (line 163) `def mine(target)`
- `display` (line 114) `def display(node)`
- `visit` (line 118) `def visit(node)`

**Methods:**
- `to_json` (line 38) `def to_json(self)`
- `to_json` (line 54) `def to_json(self)`

#### `plugin.py`
**Path:** `src/testme/plugin.py`

**Functions:**
- `pytest_addoption` (line 10) `def pytest_addoption(parser)`
- `pytest_configure` (line 26) `def pytest_configure(config)`
- `pytest_unconfigure` (line 32) `def pytest_unconfigure(config)`
- `pytest_runtest_makereport` (line 38) `def pytest_runtest_makereport(item, call)`
- `_verified_law_this_session` (line 44) `def _verified_law_this_session(session)`
- `pytest_sessionfinish` (line 54) `def pytest_sessionfinish(session, exitstatus)`
- `pytest_collection_modifyitems` (line 66) `def pytest_collection_modifyitems(config, items)`

#### `__init__.py`
**Path:** `src/testme/propose/__init__.py`
**File Doc:** *Propose `@law` decorators for existing pytest tests without rewriting them.  The source is only ever *inserted into*: an import line and the decorator above the test. The test body, its comments and its formatting stay byte for byte. The caller gets a unified diff (and the modified text) instead of a silent overwrite, and `requires` is never invented: it starts as `True` with a `TODO(human-review)` marker next to every proposed clause.*

**Classes:**
- `ProposedLaw` (line 26) `class ProposedLaw`
- `ProposalReport` (line 44) `class ProposalReport`

**Functions:**
- `_is_law_decorator` (line 63) `def _is_law_decorator(node)`
- `_has_law_import` (line 73) `def _has_law_import(tree)`
- `_test_functions` (line 84) `def _test_functions(tree)`
- `_called_functions` (line 92) `def _called_functions(asserts, defined)`
- `_has_literal` (line 102) `def _has_literal(asserts)`
- `_ensures` (line 110) `def _ensures(asserts)`
- `_decorator_lines` (line 119) `def _decorator_lines(ensures)`
- `propose` (line 128) `def propose(source)`
- `propose_file` (line 208) `def propose_file(path)`

**Methods:**
- `to_json` (line 33) `def to_json(self)`
- `to_json` (line 52) `def to_json(self)`

#### `sandbox.py`
**Path:** `src/testme/sandbox.py`

**Classes:**
- `RunResult` (line 119) `class RunResult`

**Functions:**
- `preflight` (line 140) `def preflight(code)`
- `_environment` (line 193) `def _environment(home)`
- `_limits` (line 208) `def _limits(memory_mb, cpu_s)`
- `_decode` (line 221) `def _decode(data)`
- `run_code` (line 229) `def run_code(code)`
- `add` (line 154) `def add(node, code_name, message)`
- `apply` (line 209) `def apply()`

**Methods:**
- `to_json` (line 128) `def to_json(self)`

#### `__init__.py`
**Path:** `src/testme/tir/__init__.py`

**Functions:**
- `_location` (line 147) `def _location(filename, node)`
- `_diagnostic` (line 155) `def _diagnostic(filename, node, code, message, hint)`
- `_dedupe` (line 159) `def _dedupe(diagnostics)`
- `_is_law_decorator` (line 170) `def _is_law_decorator(node)`
- `_check_function` (line 178) `def _check_function(node, defined, filename)`
- `_check_call` (line 240) `def _check_call(node, defined, local_names, filename)`
- `_expr` (line 281) `def _expr(node)`
- `_statement` (line 363) `def _statement(node)`
- `_function` (line 415) `def _function(node)`
- `_rewrite_builtins` (line 429) `def _rewrite_builtins(node, names)`
- `translate_expression` (line 451) `def translate_expression(source)` - *Parse one Python expression into TIR, or reject it with diagnostics.

`defined` names the callables of the enclosing module and `variables` the
bound parameters, so an unknown callable is rejected instead of emitted as
a free Lean identifier.*
- `translate_source` (line 491) `def translate_source(source, module, filename)`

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
- `test_verify_accepts_source_text` (line 58) `def test_verify_accepts_source_text()`
- `test_verify_is_structured_and_deterministic` (line 65) `def test_verify_is_structured_and_deterministic()`
- `test_receipt_shape_matches_schema_contract` (line 76) `def test_receipt_shape_matches_schema_contract()`
- `test_verify_reports_missing_proof` (line 92) `def test_verify_reports_missing_proof()`
- `test_check_axioms` (line 97) `def test_check_axioms()`
- `test_cache_stats` (line 102) `def test_cache_stats(tmp_path, monkeypatch)`
- `test_help_topics` (line 111) `def test_help_topics()`
- `test_verify_rejects_vacuous_requires` (line 117) `def test_verify_rejects_vacuous_requires()`

#### `test_audit.py`
**Path:** `tests/test_audit.py`

**Functions:**
- `test_allowed_axioms` (line 4) `def test_allowed_axioms()`
- `test_forbidden_axiom` (line 10) `def test_forbidden_axiom()`
- `test_lean_source_patterns` (line 17) `def test_lean_source_patterns()`
- `test_lean_source_clean` (line 25) `def test_lean_source_clean()`
- `test_proof_may_only_contain_tactics` (line 29) `def test_proof_may_only_contain_tactics()`
- `test_proof_cannot_redeclare_the_goal` (line 33) `def test_proof_cannot_redeclare_the_goal()`
- `test_proof_cannot_smuggle_commands` (line 38) `def test_proof_cannot_smuggle_commands()`

#### `test_badge.py`
**Path:** `tests/test_badge.py`

**Functions:**
- `test_footer_line_is_english_without_emoji` (line 11) `def test_footer_line_is_english_without_emoji()`
- `test_footer_block_is_anchored` (line 18) `def test_footer_block_is_anchored()`
- `test_ensure_footer_appends_when_missing` (line 25) `def test_ensure_footer_appends_when_missing(tmp_path)`
- `test_ensure_footer_is_idempotent` (line 34) `def test_ensure_footer_is_idempotent(tmp_path)`
- `test_ensure_footer_wraps_plain_line` (line 41) `def test_ensure_footer_wraps_plain_line(tmp_path)`
- `test_ensure_footer_missing_readme` (line 53) `def test_ensure_footer_missing_readme(tmp_path)`

#### `test_cfront.py`
**Path:** `tests/test_cfront.py`
**File Doc:** *Tests for the C front end and the Lean emitter.*

**Functions:**
- `test_c_translation_accepts_the_subset` (line 37) `def test_c_translation_accepts_the_subset()`
- `test_c_translation_rejects_pointers_arithmetic` (line 44) `def test_c_translation_rejects_pointers_arithmetic()`
- `test_c_translation_rejects_structs` (line 51) `def test_c_translation_rejects_structs()`
- `test_c_divisions_are_truncating` (line 56) `def test_c_divisions_are_truncating()`
- `test_python_division_is_floor` (line 63) `def test_python_division_is_floor()`
- `test_clamp_lowers_identically` (line 70) `def test_clamp_lowers_identically()`
- `test_has_at_lowers_identically` (line 77) `def test_has_at_lowers_identically()`
- `test_wide_unsigned_is_typed_and_wrapped` (line 84) `def test_wide_unsigned_is_typed_and_wrapped()`
- `test_emit_rejects_floats` (line 92) `def test_emit_rejects_floats()`
- `test_emit_rejects_loops_for_now` (line 100) `def test_emit_rejects_loops_for_now()`
- `test_prefix_separates_the_two_sides` (line 108) `def test_prefix_separates_the_two_sides()`

#### `test_cfront_oracle.py`
**Path:** `tests/test_cfront_oracle.py`
**File Doc:** *Differential oracle: the Lean model of C must agree with clang's output.  clang is only an oracle here, never part of the trusted base: it is compiled and run outside the kernel, and any divergence fails the test.*

**Functions:**
- `clang_outputs` (line 47) `def clang_outputs(tmp_path, source, name, inputs, cast, fmt)`
- `lean_outputs` (line 65) `def lean_outputs(source, name, inputs)`
- `test_clamp_matches_clang` (line 86) `def test_clamp_matches_clang(tmp_path)`
- `test_unsigned_char_wraps_like_clang` (line 109) `def test_unsigned_char_wraps_like_clang(tmp_path)`
- `test_signed_char_wraps_like_clang` (line 116) `def test_signed_char_wraps_like_clang(tmp_path)`
- `test_narrow_locals_wrap_like_clang` (line 134) `def test_narrow_locals_wrap_like_clang(tmp_path)`
- `test_unsigned_int_wraps_like_clang` (line 150) `def test_unsigned_int_wraps_like_clang(tmp_path)`
- `test_unsigned_int_locals_wrap_like_clang` (line 169) `def test_unsigned_int_locals_wrap_like_clang(tmp_path)`
- `test_unsigned_long_wraps_like_clang` (line 186) `def test_unsigned_long_wraps_like_clang(tmp_path)`
- `test_uint64_t_wraps_like_clang` (line 203) `def test_uint64_t_wraps_like_clang(tmp_path)`
- `test_mixed_signed_unsigned_comparison_matches_clang` (line 221) `def test_mixed_signed_unsigned_comparison_matches_clang(tmp_path)`
- `test_unsigned_to_signed_conversion_matches_clang` (line 238) `def test_unsigned_to_signed_conversion_matches_clang(tmp_path)`
- `test_signed_to_unsigned_conversion_matches_clang` (line 255) `def test_signed_to_unsigned_conversion_matches_clang(tmp_path)`
- `test_unsigned_division_matches_clang` (line 272) `def test_unsigned_division_matches_clang(tmp_path)`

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
- `test_receipt_is_identical_across_cli_and_api` (line 60) `def test_receipt_is_identical_across_cli_and_api(capsys)`

#### `test_determinism.py`
**Path:** `tests/test_determinism.py`

**Functions:**
- `test_canonical_json_sorts_keys_and_normalizes_unicode` (line 4) `def test_canonical_json_sorts_keys_and_normalizes_unicode()`
- `test_canonical_json_rejects_nan` (line 8) `def test_canonical_json_rejects_nan()`
- `test_cache_key_is_stable` (line 15) `def test_cache_key_is_stable()`
- `test_cache_key_changes_with_proof` (line 26) `def test_cache_key_changes_with_proof()`
- `test_sha256_file` (line 36) `def test_sha256_file(tmp_path)`

#### `test_emit.py`
**Path:** `tests/test_emit.py`
**File Doc:** *The Lean emitter routes modeled builtins through the `Value` runtime.*

**Functions:**
- `_lean` (line 7) `def _lean(source)`
- `test_builtin_in_return_position` (line 14) `def test_builtin_in_return_position()`
- `test_builtin_in_expression_position` (line 21) `def test_builtin_in_expression_position()`
- `test_builtin_in_let_position` (line 28) `def test_builtin_in_let_position()`
- `test_unmodeled_builtin_is_rejected_not_emitted` (line 35) `def test_unmodeled_builtin_is_rejected_not_emitted()`
- `test_builtin_keyword_arguments_are_rejected` (line 42) `def test_builtin_keyword_arguments_are_rejected()`
- `test_identity_comparison_is_rejected` (line 48) `def test_identity_comparison_is_rejected()`

#### `test_examples.py`
**Path:** `tests/test_examples.py`
**File Doc:** *The MVP of PLAN.md M3: the example laws really verify.*

**Functions:**
- `test_suma_append_verifies` (line 37) `def test_suma_append_verifies()`
- `test_sum_empty_verifies` (line 44) `def test_sum_empty_verifies()`
- `test_buggy_suma_fails_the_law_without_weakening_it` (line 51) `def test_buggy_suma_fails_the_law_without_weakening_it(tmp_path)`
- `test_total_loop_verifies` (line 59) `def test_total_loop_verifies()`
- `test_sum_all_dynamic_loop_verifies` (line 70) `def test_sum_all_dynamic_loop_verifies()`
- `test_countdown_while_loop_verifies` (line 81) `def test_countdown_while_loop_verifies()`

#### `test_grounding.py`
**Path:** `tests/test_grounding.py`

**Functions:**
- `test_differential_detects_divergence` (line 14) `def test_differential_detects_divergence()`
- `test_ground_without_lean_is_explicit` (line 21) `def test_ground_without_lean_is_explicit()`
- `test_ground_with_reference_model` (line 27) `def test_ground_with_reference_model()`
- `test_ground_unknown_builtin` (line 33) `def test_ground_unknown_builtin()`
- `test_at_least_ten_lean_evaluators_are_registered` (line 38) `def test_at_least_ten_lean_evaluators_are_registered()`
- `test_ground_len_against_the_lean_model` (line 43) `def test_ground_len_against_the_lean_model()`
- `test_ground_sum_against_the_lean_model` (line 50) `def test_ground_sum_against_the_lean_model()`
- `test_ground_reversed_against_the_lean_model` (line 56) `def test_ground_reversed_against_the_lean_model()`
- `test_a_wrong_model_diverges` (line 62) `def test_a_wrong_model_diverges()`
- `test_grounding_scale_acceptance` (line 69) `def test_grounding_scale_acceptance()`

#### `test_kernel.py`
**Path:** `tests/test_kernel.py`
**File Doc:** *Kernel orchestration: elaboration, axiom audit, statuses and exit codes.*

**Functions:**
- `test_parse_axioms_from_depends_on` (line 23) `def test_parse_axioms_from_depends_on()`
- `test_parse_axioms_from_no_axioms` (line 28) `def test_parse_axioms_from_no_axioms()`
- `test_parse_axioms_absent` (line 32) `def test_parse_axioms_absent()`
- `test_exit_codes_are_stable` (line 36) `def test_exit_codes_are_stable()`
- `test_preflight_rejects_sorry_before_the_kernel` (line 44) `def test_preflight_rejects_sorry_before_the_kernel()`
- `test_kernel_verifies_a_trivial_theorem` (line 51) `def test_kernel_verifies_a_trivial_theorem()`
- `test_verify_end_to_end` (line 58) `def test_verify_end_to_end()`
- `test_verify_reports_a_failed_law` (line 65) `def test_verify_reports_a_failed_law()`
- `test_generated_module_elaborates` (line 72) `def test_generated_module_elaborates(tmp_path)`
- `test_verify_rejects_unknown_predicate_without_guessing` (line 83) `def test_verify_rejects_unknown_predicate_without_guessing()`
- `test_parse_axiom_reports_per_declaration` (line 94) `def test_parse_axiom_reports_per_declaration()`
- `test_declared_theorems_tracks_namespaces_and_scopes` (line 104) `def test_declared_theorems_tracks_namespaces_and_scopes()`
- `test_audit_declarations_preflight_rejects_sorry` (line 123) `def test_audit_declarations_preflight_rejects_sorry()`
- `test_audit_declarations_allows_permitted_axioms` (line 130) `def test_audit_declarations_allows_permitted_axioms()`
- `test_kernel_audit_rejects_admit_that_evades_the_regex` (line 137) `def test_kernel_audit_rejects_admit_that_evades_the_regex()`
- `test_concrete_equality_closes_by_rfl` (line 146) `def test_concrete_equality_closes_by_rfl()`
- `test_concrete_string_equality_closes_by_rfl` (line 152) `def test_concrete_string_equality_closes_by_rfl()`
- `test_strict_recheck_rejects_implicit_binders` (line 161) `def test_strict_recheck_rejects_implicit_binders()`

#### `test_lean_build.py`
**Path:** `tests/test_lean_build.py`

**Functions:**
- `_lake` (line 12) `def _lake()`
- `test_lean_library_builds` (line 21) `def test_lean_library_builds()`

#### `test_loops.py`
**Path:** `tests/test_loops.py`
**File Doc:** *A2.4 first slice: loops with a literal bound unroll; the rest is rejected.*

**Functions:**
- `emit` (line 7) `def emit(source)`
- `test_for_over_a_list_literal_unrolls` (line 13) `def test_for_over_a_list_literal_unrolls()`
- `test_for_over_a_tuple_literal_unrolls` (line 19) `def test_for_over_a_tuple_literal_unrolls()`
- `test_for_over_range_unrolls` (line 25) `def test_for_over_range_unrolls()`
- `test_for_over_a_dynamic_iterable_recurses_structurally` (line 31) `def test_for_over_a_dynamic_iterable_recurses_structurally()`
- `test_return_inside_a_loop_body_is_rejected` (line 38) `def test_return_inside_a_loop_body_is_rejected()`
- `test_nested_loops_are_rejected` (line 44) `def test_nested_loops_are_rejected()`
- `test_range_over_the_unroll_cap_is_rejected` (line 50) `def test_range_over_the_unroll_cap_is_rejected()`
- `test_for_else_is_rejected` (line 56) `def test_for_else_is_rejected()`
- `test_while_emits_a_fuel_recursor` (line 64) `def test_while_emits_a_fuel_recursor()`
- `test_while_state_must_be_bound_before_the_loop` (line 72) `def test_while_state_must_be_bound_before_the_loop()`
- `test_while_else_is_rejected` (line 78) `def test_while_else_is_rejected()`
- `test_break_is_rejected` (line 85) `def test_break_is_rejected()`

#### `test_mcp.py`
**Path:** `tests/test_mcp.py`

**Functions:**
- `test_single_run_tool` (line 7) `def test_single_run_tool()`
- `test_run_tool_executes_code_mode` (line 13) `def test_run_tool_executes_code_mode()`
- `test_run_tool_reports_sandbox_violation` (line 26) `def test_run_tool_reports_sandbox_violation()`

#### `test_mine.py`
**Path:** `tests/test_mine.py`
**File Doc:** *Mining ReadMenator's graph into canonical law candidates.*

**Functions:**
- `_graph` (line 15) `def _graph()`
- `_by_name` (line 19) `def _by_name(report)`
- `test_suma_is_pure_and_exercised_by_its_test` (line 23) `def test_suma_is_pure_and_exercised_by_its_test()`
- `test_tests_are_not_candidates` (line 32) `def test_tests_are_not_candidates()`
- `test_impure_calls_are_not_candidates` (line 37) `def test_impure_calls_are_not_candidates()`
- `test_closure_is_topological_and_includes_the_function` (line 57) `def test_closure_is_topological_and_includes_the_function()`
- `test_c_front_builtins_are_pure` (line 78) `def test_c_front_builtins_are_pure()`
- `test_report_is_canonical_json_stable` (line 91) `def test_report_is_canonical_json_stable()`
- `test_non_graph_json_is_rejected` (line 98) `def test_non_graph_json_is_rejected()`
- `test_mine_runs_readmenator_on_a_directory` (line 105) `def test_mine_runs_readmenator_on_a_directory(tmp_path)`

#### `test_plugin.py`
**Path:** `tests/test_plugin.py`

**Classes:**
- `_FakeConfig` (line 31) `class _FakeConfig`
- `_FakeReport` (line 41) `class _FakeReport`
- `_FakeItem` (line 46) `class _FakeItem`
- `_FakeSession` (line 55) `class _FakeSession`

**Functions:**
- `sample_law` (line 7) `def sample_law(x)`
- `test_metadata` (line 11) `def test_metadata()`
- `test_skips_without_verify` (line 19) `def test_skips_without_verify(monkeypatch)`
- `test_verify_mode_without_toolchain_skips` (line 25) `def test_verify_mode_without_toolchain_skips(monkeypatch)`
- `test_sessionfinish_marks_tested` (line 61) `def test_sessionfinish_marks_tested(tmp_path)`
- `test_sessionfinish_skips_without_flag` (line 71) `def test_sessionfinish_skips_without_flag(tmp_path)`
- `test_sessionfinish_skips_on_failure` (line 81) `def test_sessionfinish_skips_on_failure(tmp_path)`
- `test_sessionfinish_skips_when_every_law_was_skipped` (line 91) `def test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)`
- `test_sessionfinish_skips_when_no_law_ran` (line 101) `def test_sessionfinish_skips_when_no_law_ran(tmp_path)`

**Methods:**
- `__init__` (line 32) `def __init__(self, rootpath, testme)`
- `getoption` (line 36) `def getoption(self, name)`
- `__init__` (line 42) `def __init__(self, passed)`
- `__init__` (line 47) `def __init__(self, law, passed)`
- `get_closest_marker` (line 51) `def get_closest_marker(self, name)`
- `__init__` (line 56) `def __init__(self, config, items)`

#### `test_propose.py`
**Path:** `tests/test_propose.py`
**File Doc:** *Proposing @law decorators without rewriting the test body.*

**Functions:**
- `test_proposes_the_real_law_decorator` (line 26) `def test_proposes_the_real_law_decorator()`
- `test_requires_is_not_invented` (line 38) `def test_requires_is_not_invented()`
- `test_body_is_byte_for_byte_preserved` (line 44) `def test_body_is_byte_for_byte_preserved()`
- `test_diff_only_inserts_lines` (line 51) `def test_diff_only_inserts_lines()`
- `test_literal_asserts_are_refused_not_overfit` (line 61) `def test_literal_asserts_are_refused_not_overfit()`
- `test_import_is_added_once_for_many_tests` (line 67) `def test_import_is_added_once_for_many_tests()`
- `test_existing_law_decorator_is_not_duplicated` (line 84) `def test_existing_law_decorator_is_not_duplicated()`
- `test_tests_without_asserts_are_ignored` (line 100) `def test_tests_without_asserts_are_ignored()`
- `test_asserts_without_module_functions_are_ignored` (line 105) `def test_asserts_without_module_functions_are_ignored()`
- `test_proposal_is_idempotent` (line 110) `def test_proposal_is_idempotent()`
- `test_propose_file_does_not_write_by_default` (line 117) `def test_propose_file_does_not_write_by_default(tmp_path)`
- `test_propose_file_writes_only_when_asked` (line 125) `def test_propose_file_writes_only_when_asked(tmp_path)`

#### `test_redteam.py`
**Path:** `tests/test_redteam.py`
**File Doc:** *Ten attacks a hostile or mistaken input may attempt; each must be rejected.*

**Functions:**
- `codes` (line 17) `def codes(result)`
- `test_attack_01_command_smuggled_in_proof` (line 21) `def test_attack_01_command_smuggled_in_proof()`
- `test_attack_02_proof_redeclares_the_goal` (line 25) `def test_attack_02_proof_redeclares_the_goal()`
- `test_attack_03_identity_comparison` (line 29) `def test_attack_03_identity_comparison()`
- `test_attack_04_unknown_callable` (line 36) `def test_attack_04_unknown_callable()`
- `test_attack_05_global_mutation` (line 41) `def test_attack_05_global_mutation()`
- `test_attack_06_vacuous_requires` (line 46) `def test_attack_06_vacuous_requires()`
- `test_attack_07_missing_proof` (line 51) `def test_attack_07_missing_proof()`
- `test_attack_08_sorry` (line 57) `def test_attack_08_sorry()`
- `test_attack_09_new_axiom` (line 62) `def test_attack_09_new_axiom()`
- `test_attack_10_native_decide` (line 67) `def test_attack_10_native_decide()`
- `test_attack_11_sorry_at_kernel_level` (line 72) `def test_attack_11_sorry_at_kernel_level()`
- `test_attack_12_admit_at_kernel_level` (line 80) `def test_attack_12_admit_at_kernel_level()`
- `test_attack_13_native_decide_at_kernel_level` (line 88) `def test_attack_13_native_decide_at_kernel_level()`
- `test_attack_14_new_axiom_at_kernel_level` (line 96) `def test_attack_14_new_axiom_at_kernel_level()`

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
- `test_blocks_module_escape_through_api` (line 46) `def test_blocks_module_escape_through_api()`
