# Polyglot Codebase Knowledge Graph

> Generated offline by **readmenator**. 54 files, 616 symbols, 275 imports. Supports C, C++, Python, Go, Rust, JS/TS, Java, C#, Shell, PHP, Dart, GDScript, Nim, ASM, Ruby, Swift, Kotlin, Scala, Lua, Elixir.
> No LLMs. No tokens. Pure static analysis. See more [here](https://github.com/grisuno/ReadMenator)

**Start here:** Statistics Dashboard for scope, God Nodes for blast radius, Architecture Reference for per-file API. Agents: prefer `readmenator-agent/INDEX.md` + `SYMBOLS.md`.

**Wiki:** prefer `readmenator-wiki/index.md` for progressive disclosure: one synthesis page per community, `connections.json` with EXTRACTED vs INFERRED confidence, `queries.md` log, `REPORT.md` audit.

**Confidence:** EXTRACTED = parsed from source, INFERRED = heuristic bridge, AMBIGUOUS = reported, never hidden. See `readmenator-wiki/REPORT.md`.

**Total Files Parsed:** 54 | **Total Symbols Extracted:** 616 | **Total Imports:** 275
 | **Resolved Imports:** 51

<!-- ranking_model: v1.0 | weights: {ppr:0.45,auth:0.2,test:0.15,doc:0.1,fresh:0.1} | alpha:0.85 | commit:ecc7d11 | date:2026-07-18 -->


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
    - [PY (54 files)](#py-54-files)

---

## Statistics Dashboard

| Metric | Value |
|--------|-------|
| Total Files | 54 |
| Total Symbols | 616 |
| Total Imports | 275 |
| Call Edges | 3320 |
| Inheritance Edges | 7 |
| Languages | 1 |
| Avg Symbols/File | 11.4 |
| Avg Imports/File | 5.1 |
| Resolved Imports | 51 |

### Top Files by Import Count (Fan-Out)

| File | Imports | Symbols | Language |
|------|---------|---------|----------|
| `api.py` | 25 | 42 | py |
| `kernel.py` | 13 | 22 | py |
| `sandbox.py` | 13 | 9 | py |
| `law.py` | 11 | 5 | py |
| `cli.py` | 10 | 13 | py |
| `__init__.py` | 9 | 14 | py |
| `__init__.py` | 9 | 13 | py |
| `release_gate.py` | 8 | 2 | py |
| `__init__.py` | 8 | 13 | py |
| `test_redteam.py` | 8 | 15 | py |

---

## Architectural Layers

Auto-detected from path patterns, naming conventions, and imported frameworks.

| Layer | Files |
|-------|-------|
| testing | 49 |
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
- `__init__.py` (py, 43 symbols)
- `__init__.py` (py, 14 symbols)
- `kernel.py` (py, 22 symbols)
- `law.py` (py, 5 symbols)
- `__init__.py` (py, 0 symbols)
- `__main__.py` (py, 0 symbols)
- `server.py` (py, 3 symbols)
- *... and 34 more*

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
        n_c2["src/testme: cli<br/>1 files, 2 symbols<br/>Core / utility"]:::default
        n_c1["src/testme: __init__<br/>2 files, 42 symbols<br/>Presentation / entry"]:::default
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
    n_src_testme_api_py__verify["api.verify<br/>api.py:360"]:::external
    n_src_testme_api_py__Diagnostic["api.Diagnostic<br/>api.py:66"]:::external
    n_src_testme_api_py__lean_toolchain["api.lean_toolchain<br/>api.py:180"]:::external
    n_src_testme_api_py__find["api.find<br/>api.py:181"]:::external
    n_src_testme_api_py__project_dir["api.project_dir<br/>api.py:188"]:::external
    n_src_testme_api_py___law_closure["api._law_closure<br/>Keep only the functions the law reaches#59; None...<br/>api.py:265"]:::external
    n_src_testme_api_py___law_roots["api._law_roots<br/>api.py:252"]:::external
    n_src_testme_resolve_py__closure_sources["resolve.closure_sources<br/>Resolve #96;seeds#96; (names bound in #96;origin#96;) acr...<br/>resolve.py:232"]:::external
    n_src_testme_api_py__translate["api.translate<br/>api.py:218"]:::external
    n_src_testme_emit___init___py__emit_module["__init__.emit_module<br/>__init__.py:1175"]:::external
    n_src_testme_emit___init___py__EmitResult["__init__.EmitResult<br/>__init__.py:53"]:::external
    n_src_testme_emit___init___py___name["__init__._name<br/>__init__.py:100"]:::external
    n_src_testme_emit___init___py___expr["__init__._expr<br/>__init__.py:162"]:::external
    n_src_testme_emit___init___py___order_functions["__init__._order_functions<br/>Order functions so callees come first (Lean n...<br/>__init__.py:1152"]:::external
    n_src_testme_emit___init___py___function["__init__._function<br/>__init__.py:1021"]:::external
    n_src_testme_emit___init___py__emit_law["__init__.emit_law<br/>Emit #96;requires#96;/#96;ensures#96; definitions and the...<br/>__init__.py:1050"]:::external
    n_src_testme_emit___init___py__law_ident["__init__.law_ident<br/>__init__.py:1032"]:::external
    n_src_testme_tir___init___py__translate_expression["__init__.translate_expression<br/>Parse one Python expression into TIR, or reje...<br/>__init__.py:957"]:::external
    n_src_testme_audit___init___py__audit_proof["__init__.audit_proof<br/>Reject command-level escapes in a proof: it m...<br/>__init__.py:20"]:::external
    n_src_testme_emit___init___py___law_def["__init__._law_def<br/>__init__.py:1036"]:::external
    n_src_testme_emit___init___py___proof_block["__init__._proof_block<br/>__init__.py:1045"]:::external
    n_src_testme_kernel_py__check_source["kernel.check_source<br/>Elaborate #96;source#96; and, when #96;theorem#96; is giv...<br/>kernel.py:257"]:::external
    n_src_testme_audit___init___py__audit_lean_source["__init__.audit_lean_source<br/>__init__.py:81"]:::external
    n_src_testme_kernel_py__KernelResult["kernel.KernelResult<br/>kernel.py:48"]:::external
    n_src_testme_kernel_py___run_lean["kernel._run_lean<br/>kernel.py:147"]:::external
    n_src_testme_kernel_py___toolchain_missing["kernel._toolchain_missing<br/>kernel.py:186"]:::external
    n_src_testme_kernel_py___exhausted["kernel._exhausted<br/>kernel.py:203"]:::external
    n_src_testme_kernel_py___parse_errors["kernel._parse_errors<br/>kernel.py:113"]:::external
    n_src_testme_kernel_py___with_strict_options["kernel._with_strict_options<br/>kernel.py:104"]:::external
    n_src_testme_kernel_py___audit["kernel._audit<br/>kernel.py:220"]:::external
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
    n_src_testme_api_py___law_closure -->|"2"| n_src_testme_resolve_py__closure_sources
    n_src_testme_api_py__verify -->|"4"| n_src_testme_api_py__translate
    n_src_testme_api_py__verify -->|"5"| n_src_testme_emit___init___py__emit_module
    n_src_testme_emit___init___py__emit_module -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_emit___init___py__emit_module -->|"1"| n_src_testme_emit___init___py__EmitResult
    n_src_testme_emit___init___py__emit_module -->|"2"| n_src_testme_emit___init___py___name
    n_src_testme_emit___init___py__emit_module -->|"3"| n_src_testme_emit___init___py___expr
    n_src_testme_emit___init___py__emit_module -->|"4"| n_src_testme_emit___init___py___order_functions
    n_src_testme_emit___init___py__emit_module -->|"5"| n_src_testme_emit___init___py___function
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
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_scripts_release_gate_py as release_gate.py
    participant p_src_testme_mcp_server_py as server.py
    participant p_src_testme_api_py as api.py
    participant p_src_testme_resolve_py as resolve.py
    participant p_src_testme_emit___init___py as __init__.py
    participant p_src_testme_tir___init___py as __init__.py
    participant p_src_testme_audit___init___py as __init__.py
    participant p_src_testme_kernel_py as kernel.py
    p_scripts_release_gate_py->>p_src_testme_mcp_server_py: build_server()
    p_scripts_release_gate_py->>p_src_testme_api_py: verify()
    p_src_testme_api_py->>p_src_testme_resolve_py: closure_sources()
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
| 1 | `api.py` | 0.2261 | 0.3258 | 0.3258 | 0.00 | 0.14 |
| 2 | `kernel.py` | 0.2055 | 0.2882 | 0.2882 | 0.00 | 0.18 |
| 3 | `badge.py` | 0.0770 | 0.0801 | 0.0801 | 0.00 | 0.25 |
| 4 | `resolve.py` | 0.0652 | 0.0000 | 0.0000 | 0.00 | 0.65 |
| 5 | `release_gate.py` | 0.0538 | 0.0059 | 0.0059 | 0.00 | 0.50 |
| 6 | `test_floats.py` | 0.0538 | 0.0059 | 0.0059 | 0.00 | 0.50 |
| 7 | `test_nested.py` | 0.0538 | 0.0059 | 0.0059 | 0.00 | 0.50 |
| 8 | `test_comprehensions.py` | 0.0371 | 0.0059 | 0.0059 | 0.00 | 0.33 |
| 9 | `__init__.py` | 0.0336 | 0.0059 | 0.0059 | 0.00 | 0.44 |
| 10 | `__init__.py` | 0.0241 | 0.0059 | 0.0059 | 0.00 | 0.31 |

**Query anchors:** tests/test_audit.py

---

## God Nodes

Most architecturally central files ranked by combined import/export degree and symbol richness.

| File | Score | Connections | PageRank |
|------|-------|-------------|----------|
| `kernel.py` | 36.2 | | 0.2882 |
| `api.py` | 32.2 | | 0.3258 |
| `server.py` | 12.3 | | 0.0000 |
| `cli.py` | 11.3 | | 0.0000 |
| `sandbox.py` | 8.9 | | 0.0000 |
| `__init__.py` | 6.6 | | 0.0000 |
| `__init__.py` | 6.3 | | 0.0059 |
| `__init__.py` | 5.6 | | 0.0059 |
| `__init__.py` | 5.4 | | 0.0000 |
| `test_cfront_oracle.py` | 5.4 | | 0.0000 |

---

## Community Analysis

Files grouped by import-based community detection. Cohesion measures how tightly connected each community is internally.

### src/testme: kernel (Cohesion: 0.82)

**15 files** in this community:

- `kernel.py` (py, 22 symbols)
- `test_comprehensions.py` (py, 3 symbols)
- `test_examples.py` (py, 6 symbols)
- `test_exceptions.py` (py, 7 symbols)
- `test_floats.py` (py, 10 symbols)
- `test_grounding.py` (py, 10 symbols)
- `test_items.py` (py, 10 symbols)
- `test_json.py` (py, 14 symbols)
- `test_kernel.py` (py, 18 symbols)
- `test_loops.py` (py, 22 symbols)
- `test_nested.py` (py, 2 symbols)
- `test_objects.py` (py, 8 symbols)
- `test_redteam.py` (py, 15 symbols)
- `test_resolve.py` (py, 16 symbols)
- `test_strings.py` (py, 5 symbols)

### src/testme: __init__ (Cohesion: 0.76)

**14 files** in this community:

- `code_mode.py` (py, 0 symbols)
- `api.py` (py, 42 symbols)
- `__init__.py` (py, 5 symbols)
- `badge.py` (py, 4 symbols)
- `__init__.py` (py, 46 symbols)
- `__init__.py` (py, 43 symbols)
- `__init__.py` (py, 14 symbols)
- `__init__.py` (py, 13 symbols)
- `__init__.py` (py, 13 symbols)
- `__init__.py` (py, 36 symbols)
- `test_badge.py` (py, 6 symbols)
- `test_cfront.py` (py, 11 symbols)
- `test_cfront_oracle.py` (py, 14 symbols)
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

### src/testme: law (Cohesion: 1.00)

**3 files** in this community:

- `__init__.py` (py, 0 symbols)
- `law.py` (py, 5 symbols)
- `test_plugin.py` (py, 19 symbols)

---

## Surprising Connections

Files in different communities connected through 3+ indirect hops.

- `release_gate.py` <-> `test_badge.py` (5 hops, across 2 communities)
- `release_gate.py` <-> `test_comprehensions.py` (5 hops, across 3 communities)
- `release_gate.py` <-> `test_examples.py` (5 hops, across 3 communities)
- `release_gate.py` <-> `test_exceptions.py` (5 hops, across 3 communities)
- `release_gate.py` <-> `test_floats.py` (5 hops, across 3 communities)

---

## Suggested Questions

Auto-generated exploration prompts based on graph structure:

- What does kernel.py depend on, and what depends on it? (17 connections)
- What does api.py depend on, and what depends on it? (14 connections)
- What does server.py depend on, and what depends on it? (6 connections)
- How are the 15 files in 'src/testme: kernel' related to each other?
- Why are release_gate.py and test_badge.py connected through 5 hops across 2 communities?

---

## Force-Graph Explorer

Heterogeneous explorer payload (files, communities, layers, externals) rendered with force-graph physics, stable family colors, log2 node sizing, and convex-hull community overlays. Open `readmenator-maps/graph-force.html` (linked from the maps gallery) or run `explorer`.

- Nodes: 99 (community: 4, external: 38, file: 54, layer: 3)
- Edges: 371

---

## Corpus Analytics

Attribution funnel and distributions for the explorer dashboard.

- Files: 54 | With symbols: 48 | Attributed: 42 | God nodes: 10 | Symbols: 616

- Layer `testing`: 49 files
- Layer `utility`: 4 files
- Layer `presentation`: 1 files

- Language `py`: 54 files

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
- `release_gate.py` imports `subprocess` (4 hops to `badge.py`) [high]
  Path: release_gate.py -> server.py -> sandbox.py -> api.py -> badge.py
- `release_gate.py` imports `subprocess` (4 hops to `kernel.py`) [high]
  Path: release_gate.py -> server.py -> sandbox.py -> api.py -> kernel.py
- `api.py` imports `subprocess` (0 hop to `api.py`) [high]
  Path: api.py
- `api.py` imports `subprocess` (1 hop to `badge.py`) [high]
  Path: api.py -> badge.py
- `api.py` imports `subprocess` (1 hop to `kernel.py`) [high]
  Path: api.py -> kernel.py
- `api.py` imports `subprocess` (2 hops to `api.py`) [high]
  Path: api.py -> kernel.py -> api.py
- `kernel.py` imports `subprocess` (0 hop to `kernel.py`) [high]
  Path: kernel.py
- `kernel.py` imports `subprocess` (1 hop to `api.py`) [high]
  Path: kernel.py -> api.py
- `kernel.py` imports `subprocess` (2 hops to `badge.py`) [high]
  Path: kernel.py -> api.py -> badge.py
- `kernel.py` imports `subprocess` (2 hops to `kernel.py`) [high]
  Path: kernel.py -> api.py -> kernel.py
- `__init__.py` imports `subprocess` (0 hop to `__init__.py`) [high]
  Path: __init__.py
- `__init__.py` imports `subprocess` (1 hop to `api.py`) [high]
  Path: __init__.py -> api.py
- `__init__.py` imports `subprocess` (2 hops to `badge.py`) [high]
  Path: __init__.py -> api.py -> badge.py
- `__init__.py` imports `subprocess` (2 hops to `kernel.py`) [high]
  Path: __init__.py -> api.py -> kernel.py

---

## Hotspot Analysis

Files ranked by combined complexity (symbol count) and centrality (connection count). High-scoring files are architecturally critical and may need refactoring attention.

| File | Complexity | Centrality | Combined | Symbols | Connections |
|------|-----------|------------|----------|---------|-------------|
| `api.py` | 0.913 | 1.000 | 0.965 | 42 | 42 |
| `kernel.py` | 0.478 | 0.881 | 0.720 | 22 | 37 |
| `badge.py` | 0.087 | 0.095 | 0.092 | 4 | 4 |
| `resolve.py` | 0.500 | 0.143 | 0.286 | 23 | 6 |
| `release_gate.py` | 0.043 | 0.238 | 0.160 | 2 | 10 |
| `test_floats.py` | 0.217 | 0.143 | 0.173 | 10 | 6 |
| `test_nested.py` | 0.043 | 0.143 | 0.103 | 2 | 6 |
| `test_comprehensions.py` | 0.065 | 0.143 | 0.112 | 3 | 6 |
| `__init__.py` | 0.935 | 0.191 | 0.488 | 43 | 8 |
| `__init__.py` | 0.783 | 0.143 | 0.399 | 36 | 6 |
| `__init__.py` | 1.000 | 0.119 | 0.471 | 46 | 5 |
| `test_api.py` | 0.826 | 0.048 | 0.359 | 38 | 2 |
| `cli.py` | 0.283 | 0.357 | 0.327 | 13 | 15 |
| `sandbox.py` | 0.196 | 0.405 | 0.321 | 9 | 17 |
| `test_redteam.py` | 0.326 | 0.309 | 0.316 | 15 | 13 |

---

## Concept Graph

Semantic second-brain layer: nouns are concept nodes, verbs are edges. Each noun maps atomically to a file set (EXTRACTED); each verb aggregates structural imports, calls, and inherits into consumes, invokes, extends, depends_on, or bridges (INFERRED).

**50 concepts, 100 relations.**

| Concept | Files | Mentions |
|---------|-------|----------|
| `testme` | 22 | 27 |
| `law` | 15 | 40 |
| `lean` | 14 | 34 |
| `kernel` | 14 | 30 |
| `only` | 13 | 18 |
| `json` | 12 | 37 |
| `without` | 12 | 16 |
| `translate` | 11 | 25 |
| `source` | 11 | 24 |
| `not` | 11 | 22 |
| `verify` | 11 | 20 |
| `module` | 10 | 50 |
| `function` | 10 | 33 |
| `functions` | 10 | 17 |
| `verifies` | 9 | 36 |
| `file` | 9 | 23 |
| `rejected` | 9 | 20 |
| `its` | 9 | 19 |
| `when` | 9 | 15 |
| `over` | 9 | 13 |
| `body` | 9 | 11 |
| `name` | 8 | 26 |
| `call` | 8 | 20 |
| `list` | 8 | 20 |
| `every` | 8 | 13 |
| `read` | 8 | 10 |
| `report` | 8 | 10 |
| `import` | 7 | 30 |
| `reject` | 7 | 22 |
| `audit` | 7 | 18 |

### Verb Edges

| Source | Verb | Target | Strength | Evidence |
|--------|------|--------|----------|----------|
| `kernel` | `depends_on` | `testme` | 1.00 | 10 |
| `kernel` | `depends_on` | `when` | 1.00 | 10 |
| `lean` | `depends_on` | `testme` | 1.00 | 10 |
| `kernel` | `depends_on` | `audit` | 0.94 | 10 |
| `kernel` | `depends_on` | `axiom` | 0.94 | 10 |
| `kernel` | `depends_on` | `axioms` | 0.94 | 10 |
| `kernel` | `depends_on` | `every` | 0.94 | 10 |
| `kernel` | `depends_on` | `file` | 0.94 | 10 |
| `kernel` | `depends_on` | `imports` | 0.94 | 10 |
| `kernel` | `depends_on` | `json` | 0.94 | 10 |
| `kernel` | `depends_on` | `lean` | 0.94 | 10 |
| `kernel` | `depends_on` | `name` | 0.94 | 10 |
| `kernel` | `depends_on` | `names` | 0.94 | 10 |
| `kernel` | `depends_on` | `only` | 0.94 | 10 |
| `kernel` | `depends_on` | `read` | 0.94 | 10 |
| `kernel` | `depends_on` | `report` | 0.94 | 10 |
| `kernel` | `depends_on` | `source` | 0.94 | 10 |
| `lean` | `depends_on` | `audit` | 0.88 | 10 |
| `testme` | `depends_on` | `json` | 0.88 | 10 |
| `kernel` | `depends_on` | `checked` | 0.81 | 10 |
| `kernel` | `depends_on` | `its` | 0.81 | 10 |
| `kernel` | `depends_on` | `not` | 0.81 | 10 |
| `kernel` | `depends_on` | `run` | 0.81 | 10 |
| `lean` | `depends_on` | `when` | 0.81 | 10 |
| `testme` | `depends_on` | `audit` | 0.81 | 10 |
| `lean` | `depends_on` | `axiom` | 0.75 | 10 |
| `lean` | `depends_on` | `axioms` | 0.75 | 10 |
| `lean` | `depends_on` | `every` | 0.75 | 10 |
| `lean` | `depends_on` | `file` | 0.75 | 10 |
| `lean` | `depends_on` | `imports` | 0.75 | 10 |

### Dialectic Prompts

- Thesis: `audit` centralizes 7 files; Antithesis: `axiom` pulls 6 files with 5 shared (Jaccard 0.62); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `axioms` pulls 6 files with 5 shared (Jaccard 0.62); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `audit` centralizes 7 files; Antithesis: `lean` pulls 14 files with 5 shared (Jaccard 0.31); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `axiom` centralizes 6 files; Antithesis: `axioms` pulls 6 files with 5 shared (Jaccard 0.71); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `axiom` centralizes 6 files; Antithesis: `proof` pulls 6 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `axiom` centralizes 6 files; Antithesis: `source` pulls 11 files with 4 shared (Jaccard 0.31); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `axioms` centralizes 6 files; Antithesis: `names` pulls 6 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `axioms` centralizes 6 files; Antithesis: `only` pulls 13 files with 5 shared (Jaccard 0.36); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `axioms` centralizes 6 files; Antithesis: `proof` pulls 6 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `axioms` centralizes 6 files; Antithesis: `reject` pulls 7 files with 3 shared (Jaccard 0.30); Synthesis: should they merge, split by layer, or keep `bridges` explicit?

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
| `badge.py` | 2 | 35 | 37 |
| `api.py` | 13 | 22 | 35 |
| `kernel.py` | 17 | 18 | 35 |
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
| `RM001` | info | Large number of functions in py: 580 total | py | 580 |
| `RM002` | info | Print statement found (consider logging instead) | python | 23 |

---

## Orphans

Files with no documentation or low connectivity. These are candidates for documentation investment or cleanup.

- `conftest.py` (0 symbols, no doc)
- `code_mode.py` (0 symbols, no doc)
- `suma.py` (3 symbols, no doc)
- `total.py` (6 symbols, no doc)
- `__init__.py` (0 symbols, no doc)
- `__main__.py` (0 symbols, no doc)
- `cli.py` (13 symbols, no doc)
- `determinism.py` (10 symbols, no doc)
- `__init__.py` (14 symbols, no doc)
- `law.py` (5 symbols, no doc)
- `__init__.py` (0 symbols, no doc)
- `__main__.py` (0 symbols, no doc)
- `server.py` (3 symbols, no doc)
- `plugin.py` (7 symbols, no doc)
- `sandbox.py` (9 symbols, no doc)
- `test_api.py` (38 symbols, no doc)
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
    subgraph community_1 ["src/testme: __init__"]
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
    subgraph community_0 ["src/testme: kernel"]
    src_testme_kernel_py["kernel.py (py)"]
    class src_testme_kernel_py mod;
    end
    subgraph community_2 ["src/testme: cli"]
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
    src_testme_emit___init___py["__init__.py (py)"]
    class src_testme_emit___init___py mod;
    tests_test_plugin_py["test_plugin.py (py)"]
    class tests_test_plugin_py mod;
    tests_test_cfront_oracle_py["test_cfront_oracle.py (py)"]
    class tests_test_cfront_oracle_py mod;
    src_testme_mcp_server_py["server.py (py)"]
    class src_testme_mcp_server_py mod;
    tests_test_loops_py["test_loops.py (py)"]
    class tests_test_loops_py mod;
    tests_test_resolve_py["test_resolve.py (py)"]
    class tests_test_resolve_py mod;
    tests_test_json_py["test_json.py (py)"]
    class tests_test_json_py mod;
    src_testme_determinism_py["determinism.py (py)"]
    class src_testme_determinism_py mod;
    tests_test_objects_py["test_objects.py (py)"]
    class tests_test_objects_py mod;
    src_testme_tir___init___py["__init__.py (py)"]
    class src_testme_tir___init___py mod;
    src_testme_resolve_py["resolve.py (py)"]
    class src_testme_resolve_py mod;
    tests_test_floats_py["test_floats.py (py)"]
    class tests_test_floats_py mod;
    tests_test_items_py["test_items.py (py)"]
    class tests_test_items_py mod;
    tests_test_mine_py["test_mine.py (py)"]
    class tests_test_mine_py mod;
    tests_test_exceptions_py["test_exceptions.py (py)"]
    class tests_test_exceptions_py mod;
    src_testme_audit___init___py["__init__.py (py)"]
    class src_testme_audit___init___py mod;
    tests_test_comprehensions_py["test_comprehensions.py (py)"]
    class tests_test_comprehensions_py mod;
    tests_test_nested_py["test_nested.py (py)"]
    class tests_test_nested_py mod;
    src_testme_cfront___init___py["__init__.py (py)"]
    class src_testme_cfront___init___py mod;
    tests_test_examples_py["test_examples.py (py)"]
    class tests_test_examples_py mod;
    tests_test_strings_py["test_strings.py (py)"]
    class tests_test_strings_py mod;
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
    src_testme_grounding___init___py ~~~ src_testme_audit___init___py
    src_testme_mine___init___py ~~~ src_testme_cfront___init___py
    src_testme_propose___init___py ~~~ tests_test_cfront_py
    src_testme_emit___init___py ~~~ tests_test_emit_py
    tests_test_cfront_oracle_py ~~~ tests_test_badge_py
    src_testme_tir___init___py ~~~ src_testme_badge_py
    src_testme_audit___init___py ~~~ examples_code_mode_py
    src_testme_kernel_py ~~~ tests_test_floats_py
    tests_test_redteam_py ~~~ tests_test_items_py
    tests_test_loops_py ~~~ tests_test_exceptions_py
    tests_test_resolve_py ~~~ tests_test_comprehensions_py
    tests_test_json_py ~~~ tests_test_nested_py
    tests_test_objects_py ~~~ tests_test_examples_py
    tests_test_floats_py ~~~ tests_test_strings_py
    tests_test_items_py ~~~ tests_test_kernel_py
    tests_test_exceptions_py ~~~ tests_test_grounding_py
    src_testme_sandbox_py ~~~ tests_test_mcp_py
    src_testme_cli_py ~~~ tests_test_sandbox_py
    scripts_release_gate_py ~~~ src_testme___main___py
    src_testme_mcp_server_py ~~~ src_testme_mcp___main___py
    src_testme_resolve_py ~~~ conftest_py
    tests_test_mine_py ~~~ tests_test_propose_py
    src_testme_plugin_py ~~~ tests_test_audit_py
    tests_test_lean_build_py ~~~ examples_total_py
    tests_test_api_py ~~~ examples_suma_py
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
    tests_test_comprehensions_py -- resolved_imports --> src_testme_kernel_py
    tests_test_emit_py -- resolved_imports --> src_testme_api_py
    tests_test_examples_py -- resolved_imports --> src_testme_kernel_py
    tests_test_exceptions_py -- resolved_imports --> src_testme_kernel_py
    tests_test_floats_py -- resolved_imports --> src_testme_kernel_py
    tests_test_grounding_py -- resolved_imports --> src_testme_kernel_py
    tests_test_items_py -- resolved_imports --> src_testme_kernel_py
    tests_test_json_py -- resolved_imports --> src_testme_kernel_py
    tests_test_kernel_py -- resolved_imports --> src_testme_kernel_py
    tests_test_loops_py -- resolved_imports --> src_testme_kernel_py
    tests_test_mcp_py -- resolved_imports --> src_testme_mcp_server_py
    tests_test_nested_py -- resolved_imports --> src_testme_kernel_py
    tests_test_objects_py -- resolved_imports --> src_testme_kernel_py
    tests_test_plugin_py -- resolved_imports --> src_testme_law_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_redteam_py -- resolved_imports --> src_testme_kernel_py
    tests_test_resolve_py -- resolved_imports --> src_testme_kernel_py
    tests_test_sandbox_py -- resolved_imports --> src_testme_sandbox_py
    tests_test_strings_py -- resolved_imports --> src_testme_kernel_py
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
    ext_testme_emit["testme.emit"]
    class ext_testme_emit ext;
    src_testme_api_py -.->|imports| ext_testme_emit
    ext_testme_audit["testme.audit"]
    class ext_testme_audit ext;
    src_testme_api_py -.->|imports| ext_testme_audit
    ext_testme_propose["testme.propose"]
    class ext_testme_propose ext;
    src_testme_api_py -.->|imports| ext_testme_propose
    ext_testme_mine["testme.mine"]
    class ext_testme_mine ext;
    src_testme_api_py -.->|imports| ext_testme_mine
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_law_closure(text, law, origin)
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
    +_float(value)
    +_name(name)
    +_prefix_name(tir, name)
    +_method_dispatch(tir, target, name, args)
    +_is_call(node)
    +_expr(node, tir)
    +_comprehension(node, tir)
  }
  class __init___py_EmitResult {
    <<class>>
    +_char(c)
    +_chars(text)
    +_int(text)
    +_float(value)
    +_name(name)
    +_prefix_name(tir, name)
    +_method_dispatch(tir, target, name, args)
    +_is_call(node)
    +_expr(node, tir)
    +_comprehension(node, tir)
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
    +_scalars(rng, n)
    +_char(c)
    +_encode(value)
    +_eval_source(lean, inputs)
    +ground_builtin(builtin)
  }
  class __init___py_LeanEvaluator {
    <<class>>
    +capture(fn, value)
    +differential(left, right, inputs)
    +_int_lists(rng, n)
    +_len_values(rng, n)
    +_ints(rng, n)
    +_scalars(rng, n)
    +_char(c)
    +_encode(value)
    +_eval_source(lean, inputs)
    +ground_builtin(builtin)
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

#### `src/testme/mine/__init__.py`, `src/testme/propose/__init__.py`, `src/testme/resolve.py`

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
  class resolve_py_ImportedName {
    <<class>>
    +_package_parts(origin)
    +absolute_module(module, level, origin)
    +import_table(tree, origin)
    +search_roots(origin)
    +_external_roots()
    +is_project_module(path)
    +find_module(dotted, origin)
    +_definitions(tree)
    +_closure_order(name, table)
    +_module_state(path)
  }
  class resolve_py__ModuleState {
    <<class>>
    +_package_parts(origin)
    +absolute_module(module, level, origin)
    +import_table(tree, origin)
    +search_roots(origin)
    +_external_roots()
    +is_project_module(path)
    +find_module(dotted, origin)
    +_definitions(tree)
    +_closure_order(name, table)
    +_module_state(path)
  }
```

#### `src/testme/sandbox.py`, `src/testme/tir/__init__.py`

```mermaid
classDiagram
  direction LR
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
  class __init___py__Unsupported {
    <<class>>
    +_location(filename, node)
    +_diagnostic(filename, node, code, message, hint)
    +_dedupe(diagnostics)
    +_is_law_decorator(node)
    +_check_function(node, defined, filename, methods)
    +_check_local_imports(node, filename, defined)
    +_check_local_mutation(node, filename)
    +_check_call(node, defined, local_names, filename, methods)
    +_expr(node)
    +_statement(node)
  }
  class __init___py__HoistFirstListComp {
    <<class>>
    +_location(filename, node)
    +_diagnostic(filename, node, code, message, hint)
    +_dedupe(diagnostics)
    +_is_law_decorator(node)
    +_check_function(node, defined, filename, methods)
    +_check_local_imports(node, filename, defined)
    +_check_local_mutation(node, filename)
    +_check_call(node, defined, local_names, filename, methods)
    +_expr(node)
    +_statement(node)
  }
  class __init___py__InjectDefaults {
    <<class>>
    +_location(filename, node)
    +_diagnostic(filename, node, code, message, hint)
    +_dedupe(diagnostics)
    +_is_law_decorator(node)
    +_check_function(node, defined, filename, methods)
    +_check_local_imports(node, filename, defined)
    +_check_local_mutation(node, filename)
    +_check_call(node, defined, local_names, filename, methods)
    +_expr(node)
    +_statement(node)
  }
  class __init___py__Rename {
    <<class>>
    +_location(filename, node)
    +_diagnostic(filename, node, code, message, hint)
    +_dedupe(diagnostics)
    +_is_law_decorator(node)
    +_check_function(node, defined, filename, methods)
    +_check_local_imports(node, filename, defined)
    +_check_local_mutation(node, filename)
    +_check_call(node, defined, local_names, filename, methods)
    +_expr(node)
    +_statement(node)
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
{"@context": "https://schema.org", "analysis": {"communities": [{"cohesion": 0.824, "id": 0, "label": "src/testme: kernel", "size": 15}, {"cohesion": 0.765, "id": 1, "label": "src/testme: __init__", "size": 14}, {"cohesion": 0.917, "id": 2, "label": "src/testme: cli", "size": 10}, {"cohesion": 1.0, "id": 3, "label": "src/testme: law", "size": 3}], "god_nodes": [{"node_id": "src/testme/kernel.py", "score": 36.2}, {"node_id": "src/testme/api.py", "score": 32.2}, {"node_id": "src/testme/mcp/server.py", "score": 12.3}, {"node_id": "src/testme/cli.py", "score": 11.3}, {"node_id": "src/testme/sandbox.py", "score": 8.9}, {"node_id": "src/testme/cfront/__init__.py", "score": 6.6}, {"node_id": "src/testme/emit/__init__.py", "score": 6.3}, {"node_id": "src/testme/tir/__init__.py", "score": 5.6}, {"node_id": "src/testme/grounding/__init__.py", "score": 5.4}, {"node_id": "tests/test_cfront_oracle.py", "score": 5.4}], "surprising_connections": [{"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_badge.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_comprehensions.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_examples.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_exceptions.py"}, {"hops": 5, "source": "scripts/release_gate.py", "target": "tests/test_floats.py"}]}, "edges": [{"confidence": "EXTRACTED", "relation": "imports", "source": "conftest.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "conftest.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/code_mode.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/suma.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "examples/total.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "asyncio"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scripts/release_gate.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "importlib.metadata"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__init__.py", "target": "testme.law"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/__main__.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "functools"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "platform"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.cfront"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.propose"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.mine"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.grounding"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.badge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/api.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/audit/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/badge.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/badge.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cfront/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/cli.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "platform"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "unicodedata"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/determinism.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/emit/__init__.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "builtins"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "operator"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/grounding/__init__.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "signal"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/kernel.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "inspect"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/law.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/__main__.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme.determinism"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mcp/server.py", "target": "mcp.server.mcpserver"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/mine/__init__.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "difflib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/propose/__init__.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/resolve.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/resolve.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/resolve.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/resolve.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/resolve.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/resolve.py", "target": "sysconfig"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "resource"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/sandbox.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "copy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "src/testme/tir/__init__.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_api.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_audit.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_badge.py", "target": "testme.badge"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cfront_oracle.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "testme.cli"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_cli.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_comprehensions.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_comprehensions.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_comprehensions.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_comprehensions.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_comprehensions.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_determinism.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_determinism.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_emit.py", "target": "testme.api"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_emit.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_examples.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_exceptions.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_exceptions.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_exceptions.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_exceptions.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_exceptions.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_floats.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_floats.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_floats.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_floats.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_floats.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_grounding.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_grounding.py", "target": "testme.grounding"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_grounding.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_items.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_items.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_items.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_items.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_items.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_json.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_json.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_json.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_json.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_json.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_json.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_kernel.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_kernel.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_kernel.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lean_build.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_loops.py", "target": "testme.tir"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "asyncio"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mcp.py", "target": "testme.mcp.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_mine.py", "target": "testme.mine"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_nested.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_nested.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_nested.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_nested.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_nested.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_objects.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_objects.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_objects.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_objects.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_objects.py", "target": "testme.emit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_objects.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme.law"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_plugin.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_propose.py", "target": "testme.propose"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.audit"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_redteam.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_resolve.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_resolve.py", "target": "ast"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_resolve.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_resolve.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_resolve.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_resolve.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_sandbox.py", "target": "testme.sandbox"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_strings.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_strings.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_strings.py", "target": "testme"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_strings.py", "target": "testme.kernel"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "examples/code_mode.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "scripts/release_gate.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "scripts/release_gate.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/__init__.py", "target": "src/testme/law.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/__main__.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/badge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/api.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/audit/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cfront/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cli.py", "target": "src/testme/sandbox.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/cli.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/emit/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/grounding/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/grounding/__init__.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/kernel.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/__main__.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/server.py", "target": "src/testme/determinism.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mcp/server.py", "target": "src/testme/sandbox.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/mine/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/propose/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/sandbox.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "src/testme/tir/__init__.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_badge.py", "target": "src/testme/badge.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cfront.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cfront_oracle.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cfront_oracle.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_cli.py", "target": "src/testme/cli.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_comprehensions.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_emit.py", "target": "src/testme/api.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_examples.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_exceptions.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_floats.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_grounding.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_items.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_json.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_kernel.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_loops.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_mcp.py", "target": "src/testme/mcp/server.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_nested.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_objects.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_plugin.py", "target": "src/testme/law.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_redteam.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_resolve.py", "target": "src/testme/kernel.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_sandbox.py", "target": "src/testme/sandbox.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_strings.py", "target": "src/testme/kernel.py"}], "generator": "readmenator", "metadata": {"edge_count": 3653, "file_count": 54, "language_count": 1, "symbol_count": 616}, "nodes": [{"id": "conftest.py", "kind": "module", "label": "conftest.py", "language": "py", "sha256": "739676dae6ce8904", "symbol_count": 0, "symbols": []}, {"id": "examples/code_mode.py", "kind": "module", "label": "code_mode.py", "language": "py", "sha256": "c574f203811d7487", "symbol_count": 0, "symbols": []}, {"id": "examples/suma.py", "kind": "module", "label": "suma.py", "language": "py", "sha256": "f255737a7180e985", "symbol_count": 3, "symbols": [{"kind": "function", "line": 4, "name": "suma", "signature": "def suma(xs)"}, {"kind": "function", "line": 19, "name": "test_suma_append", "signature": "def test_suma_append(l, r)"}, {"kind": "function", "line": 24, "name": "test_sum_empty", "signature": "def test_sum_empty()"}]}, {"id": "examples/total.py", "kind": "module", "label": "total.py", "language": "py", "sha256": "69f4ae8e6b275122", "symbol_count": 6, "symbols": [{"kind": "function", "line": 4, "name": "total", "signature": "def total()"}, {"kind": "function", "line": 12, "name": "test_total", "signature": "def test_total()"}, {"kind": "function", "line": 16, "name": "sum_all", "signature": "def sum_all(xs)"}, {"kind": "function", "line": 28, "name": "test_sum_all", "signature": "def test_sum_all()"}, {"kind": "function", "line": 32, "name": "countdown", "signature": "def countdown(n)"}, {"kind": "function", "line": 43, "name": "test_countdown", "signature": "def test_countdown()"}]}, {"doc": "Release gate: every front must pass before deploynator releases testme.", "id": "scripts/release_gate.py", "kind": "module", "label": "release_gate.py", "language": "py", "sha256": "a001b666262c551a", "symbol_count": 2, "symbols": [{"kind": "function", "line": 14, "name": "lean_build", "signature": "def lean_build()"}, {"kind": "function", "line": 30, "name": "main", "signature": "def main()"}]}, {"id": "src/testme/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "a48cd56e3b981e98", "symbol_count": 0, "symbols": []}, {"id": "src/testme/__main__.py", "kind": "module", "label": "__main__.py", "language": "py", "sha256": "eb9e0acd47368bcf", "symbol_count": 0, "symbols": []}, {"id": "src/testme/api.py", "kind": "module", "label": "api.py", "language": "py", "sha256": "c8db3ad4d5b4941c", "symbol_count": 42, "symbols": [{"kind": "class", "line": 41, "name": "TestmeError", "signature": "class TestmeError(Exception)"}, {"kind": "class", "line": 56, "name": "Location", "signature": "class Location"}, {"kind": "class", "line": 66, "name": "Diagnostic", "signature": "class Diagnostic"}, {"kind": "class", "line": 82, "name": "Law", "signature": "class Law"}, {"kind": "class", "line": 101, "name": "AxiomReport", "signature": "class AxiomReport"}, {"kind": "class", "line": 117, "name": "GroundingReport", "signature": "class GroundingReport"}, {"kind": "class", "line": 139, "name": "TranslationResult", "signature": "class TranslationResult"}, {"kind": "class", "line": 157, "name": "VerifyResult", "signature": "class VerifyResult"}, {"kind": "function", "line": 180, "name": "lean_toolchain", "signature": "def lean_toolchain()"}, {"kind": "function", "line": 218, "name": "translate", "signature": "def translate(source, module)"}, {"doc": "Parse pure C source into the same TIR as Python, or reject it.", "kind": "function", "line": 235, "name": "translate_c", "signature": "def translate_c(source, module)"}, {"kind": "function", "line": 252, "name": "_law_roots", "signature": "def _law_roots(law)"}, {"doc": "Keep only the functions the law reaches; None when it needs none.\n\nThis is the PLAN's dependency cutoff: unrelated imports and test helpers\nnever enter the translation, so a law verifies the code it names. A name\nthe law calls but the file imports is resolved to the imported module's\nsource (see :mod:`testme.resolve`), so a law can pin a function that\nlives outside the test file without duplicating it.", "kind": "function", "line": 265, "name": "_law_closure", "signature": "def _law_closure(text, law, origin)"}, {"kind": "function", "line": 360, "name": "verify", "signature": "def verify(law)"}, {"kind": "function", "line": 488, "name": "check_axioms", "signature": "def check_axioms(lean_src, filename)"}, {"doc": "Propose `@law` decorators as a diff; never silently rewrites a test body.", "kind": "function", "line": 494, "name": "propose", "signature": "def propose(path)"}, {"doc": "Mine a ReadMenator graph (or a directory through the CLI) into law candidates.", "kind": "function", "line": 501, "name": "mine", "signature": "def mine(target)"}, {"doc": "Audit the axioms of every theorem with the kernel, per declaration.", "kind": "function", "line": 508, "name": "kernel_axioms", "signature": "def kernel_axioms(lean_src)"}, {"kind": "function", "line": 515, "name": "ground", "signature": "def ground(builtin, n, seed)"}, {"kind": "class", "line": 525, "name": "_Cache", "signature": "class _Cache"}, {"kind": "function", "line": 568, "name": "_set_emitter", "signature": "def _set_emitter(emitter)"}, {"kind": "function", "line": 573, "name": "emit", "signature": "def emit(value)"}, {"kind": "function", "line": 580, "name": "export", "signature": "def export(name)"}, {"doc": "Leave the anchored TestMe footer in the project README.", "kind": "function", "line": 588, "name": "mark_tested", "signature": "def mark_tested(project_path)"}, {"kind": "function", "line": 595, "name": "report", "signature": "def report(receipt)"}, {"kind": "function", "line": 666, "name": "help", "signature": "def help(topic)"}, {"kind": "method", "line": 42, "name": "__init__", "signature": "def __init__(self, code, message, hint)"}, {"kind": "method", "line": 48, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 61, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 72, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 90, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 107, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 126, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 146, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 164, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 173, "name": "format", "signature": "def format(self)"}, {"kind": "function", "line": 181, "name": "find", "signature": "def find(name)"}, {"kind": "function", "line": 188, "name": "project_dir", "signature": "def project_dir()"}, {"kind": "method", "line": 526, "name": "root", "signature": "def root(self)"}, {"kind": "method", "line": 529, "name": "stats", "signature": "def stats(self)"}, {"kind": "method", "line": 536, "name": "invalidate", "signature": "def invalidate(self)"}, {"kind": "method", "line": 545, "name": "key", "signature": "def key(self)"}]}, {"id": "src/testme/audit/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "ad2f11a87a0ebf3f", "symbol_count": 5, "symbols": [{"doc": "Reject command-level escapes in a proof: it may only contain tactics.", "kind": "function", "line": 20, "name": "audit_proof", "signature": "def audit_proof(proof, filename)"}, {"kind": "class", "line": 52, "name": "AxiomReport", "signature": "class AxiomReport"}, {"kind": "function", "line": 67, "name": "audit_axioms", "signature": "def audit_axioms(axioms)"}, {"kind": "function", "line": 81, "name": "audit_lean_source", "signature": "def audit_lean_source(source, filename)"}, {"kind": "method", "line": 58, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/badge.py", "kind": "module", "label": "badge.py", "language": "py", "sha256": "87a55a2c1d0d1a01", "symbol_count": 4, "symbols": [{"kind": "function", "line": 17, "name": "footer_line", "signature": "def footer_line()"}, {"kind": "function", "line": 21, "name": "footer_block", "signature": "def footer_block()"}, {"kind": "function", "line": 25, "name": "_find_readme", "signature": "def _find_readme(repo_path)"}, {"doc": "Append or refresh the anchored TestMe footer in the project README.\n\nReturns True when the README was created or modified, False otherwise.", "kind": "function", "line": 34, "name": "ensure_tested_footer", "signature": "def ensure_tested_footer(repo_path)"}]}, {"doc": "The C front end: a pure subset of C into the same TIR as Python.  The subset is closed and explicit. It takes scalar parameters (`int`, `long long`, `double` as an opaque value, `bool`) and string parameters (`const char *`, modeled as a list of characters), local variables, `if`/`else`, `return`, calls to functions defined in the same file, arithmetic and comparisons. Integer expressions follow C's promotion and conversion rules: unsigned operations wrap at their width (modelled with `Value.wrap`), while signed arithmetic stays exact, a refinement of C's undefined overflow. Character literals are one-character strings (char arithmetic is not modeled). Pointers are opaque strings: no indexing, no arithmetic on them, and `strchr`/`strcmp` are only accepted in the idioms `strchr(s, c) != NULL`, `strchr(s, c) == NULL`, `strcmp(a, b) == 0` and `strcmp(a, b) != 0`, which are modeled as containment and equality.  Anything else is rejected with a structured diagnostic; it is never ignored.", "id": "src/testme/cfront/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "e8499a7ec488f916", "symbol_count": 46, "symbols": [{"kind": "class", "line": 51, "name": "Token", "signature": "class Token"}, {"kind": "class", "line": 58, "name": "_Reject", "signature": "class _Reject(Exception)"}, {"kind": "function", "line": 65, "name": "_tokenize", "signature": "def _tokenize(source, filename)"}, {"kind": "function", "line": 153, "name": "_unescape", "signature": "def _unescape(text)"}, {"kind": "class", "line": 183, "name": "_Parser", "signature": "class _Parser"}, {"kind": "function", "line": 528, "name": "_canonical_words", "signature": "def _canonical_words(text)"}, {"kind": "function", "line": 545, "name": "_call", "signature": "def _call(callee, args)"}, {"doc": "`strchr(s, c) != NULL` -> contains, `strcmp(a, b) == 0` -> equal.", "kind": "function", "line": 552, "name": "_strcmp_idiom", "signature": "def _strcmp_idiom(op, left, right)"}, {"doc": "C integer promotion: anything narrower than int becomes int.", "kind": "function", "line": 615, "name": "_promote", "signature": "def _promote(spec)"}, {"doc": "Usual arithmetic conversions on two promoted types.", "kind": "function", "line": 620, "name": "_common", "signature": "def _common(a, b)"}, {"kind": "function", "line": 630, "name": "_literal_type", "signature": "def _literal_type(node)"}, {"kind": "function", "line": 661, "name": "_cast", "signature": "def _cast(bits, signed, value)"}, {"doc": "C conversion of an expression from type `frm` to type `to`.\n\nUnsigned targets wrap (well defined in C). Signed targets reinterpret an\nunsigned source and wrap narrower values (what gcc/clang do for the\nimplementation-defined cases). Widening signed conversions stay exact.", "kind": "function", "line": 665, "name": "_convert", "signature": "def _convert(value, frm, to)"}, {"doc": "Annotate `expr` with the C conversions the model needs; return (node, type).", "kind": "function", "line": 681, "name": "_type_expr", "signature": "def _type_expr(expr, env, sigs)"}, {"kind": "function", "line": 756, "name": "_convert_body", "signature": "def _convert_body(body, env, ret_type, sigs)"}, {"kind": "function", "line": 805, "name": "_def", "signature": "def _def(name, ret, params, body, sigs)"}, {"kind": "function", "line": 831, "name": "_clean", "signature": "def _clean(body)"}, {"kind": "function", "line": 841, "name": "translate_source", "signature": "def translate_source(source, module, filename)"}, {"kind": "method", "line": 59, "name": "__init__", "signature": "def __init__(self, message, hint)"}, {"kind": "function", "line": 72, "name": "advance", "signature": "def advance(text)"}, {"kind": "method", "line": 184, "name": "__init__", "signature": "def __init__(self, tokens, filename)"}, {"kind": "method", "line": 189, "name": "peek", "signature": "def peek(self, offset)"}, {"kind": "method", "line": 192, "name": "next", "signature": "def next(self)"}, {"kind": "method", "line": 197, "name": "at", "signature": "def at(self, text)"}, {"kind": "method", "line": 201, "name": "accept", "signature": "def accept(self, text)"}, {"kind": "method", "line": 207, "name": "expect", "signature": "def expect(self, text)"}, {"kind": "method", "line": 213, "name": "location", "signature": "def location(self, token)"}, {"doc": "A canonical C type and whether it points at a string.", "kind": "method", "line": 218, "name": "type_spec", "signature": "def type_spec(self)"}, {"kind": "method", "line": 237, "name": "program", "signature": "def program(self)"}, {"kind": "method", "line": 243, "name": "declaration", "signature": "def declaration(self)"}, {"kind": "method", "line": 256, "name": "expect_name", "signature": "def expect_name(self)"}, {"kind": "method", "line": 263, "name": "function", "signature": "def function(self, ret, name, token)"}, {"kind": "method", "line": 293, "name": "block_statements", "signature": "def block_statements(self)"}, {"kind": "method", "line": 303, "name": "statement", "signature": "def statement(self)"}, {"kind": "method", "line": 359, "name": "branch", "signature": "def branch(self)"}, {"kind": "method", "line": 367, "name": "simple_statement", "signature": "def simple_statement(self)"}, {"kind": "method", "line": 404, "name": "expr", "signature": "def expr(self)"}, {"kind": "method", "line": 407, "name": "logical_or", "signature": "def logical_or(self)"}, {"kind": "method", "line": 416, "name": "logical_and", "signature": "def logical_and(self)"}, {"kind": "method", "line": 424, "name": "equality", "signature": "def equality(self)"}, {"kind": "method", "line": 432, "name": "relational", "signature": "def relational(self)"}, {"kind": "method", "line": 441, "name": "additive", "signature": "def additive(self)"}, {"kind": "method", "line": 449, "name": "multiplicative", "signature": "def multiplicative(self)"}, {"kind": "method", "line": 457, "name": "unary", "signature": "def unary(self)"}, {"kind": "method", "line": 468, "name": "postfix", "signature": "def postfix(self)"}, {"kind": "method", "line": 491, "name": "primary", "signature": "def primary(self)"}]}, {"id": "src/testme/cli.py", "kind": "module", "label": "cli.py", "language": "py", "sha256": "fc4f7393e5511a7d", "symbol_count": 13, "symbols": [{"kind": "function", "line": 27, "name": "_cmd_version", "signature": "def _cmd_version(args)"}, {"kind": "function", "line": 32, "name": "_cmd_help", "signature": "def _cmd_help(args)"}, {"kind": "function", "line": 37, "name": "_cmd_translate", "signature": "def _cmd_translate(args)"}, {"kind": "function", "line": 54, "name": "_cmd_verify", "signature": "def _cmd_verify(args)"}, {"kind": "function", "line": 70, "name": "_cmd_run", "signature": "def _cmd_run(args)"}, {"kind": "function", "line": 83, "name": "_cmd_audit", "signature": "def _cmd_audit(args)"}, {"kind": "function", "line": 100, "name": "_cmd_propose", "signature": "def _cmd_propose(args)"}, {"kind": "function", "line": 106, "name": "_cmd_mine", "signature": "def _cmd_mine(args)"}, {"kind": "function", "line": 116, "name": "_cmd_ground", "signature": "def _cmd_ground(args)"}, {"kind": "function", "line": 124, "name": "_cmd_cache", "signature": "def _cmd_cache(args)"}, {"kind": "function", "line": 132, "name": "_cmd_mcp", "signature": "def _cmd_mcp(args)"}, {"kind": "function", "line": 141, "name": "build_parser", "signature": "def build_parser()"}, {"kind": "function", "line": 216, "name": "main", "signature": "def main(argv)"}]}, {"id": "src/testme/determinism.py", "kind": "module", "label": "determinism.py", "language": "py", "sha256": "2ad11db334fd3d6f", "symbol_count": 10, "symbols": [{"kind": "function", "line": 13, "name": "nfc", "signature": "def nfc(text)"}, {"kind": "function", "line": 17, "name": "_normalize", "signature": "def _normalize(value)"}, {"kind": "function", "line": 27, "name": "canonical_json", "signature": "def canonical_json(value)"}, {"kind": "function", "line": 37, "name": "canonical_bytes", "signature": "def canonical_bytes(value)"}, {"kind": "function", "line": 41, "name": "sha256_text", "signature": "def sha256_text(text)"}, {"kind": "function", "line": 45, "name": "sha256_file", "signature": "def sha256_file(path)"}, {"kind": "function", "line": 53, "name": "hash_map", "signature": "def hash_map(items)"}, {"kind": "function", "line": 57, "name": "cache_key", "signature": "def cache_key()"}, {"kind": "function", "line": 79, "name": "relative_path", "signature": "def relative_path(path, root)"}, {"kind": "function", "line": 88, "name": "platform_fingerprint", "signature": "def platform_fingerprint()"}]}, {"doc": "Emitting Lean from TIR.  Every function becomes a Lean definition over `Testme.Value` answering an `Testme.Outcome`, so a Python original and a C port that lower to the same TIR lower to the same Lean term. Statements are compiled by continuation: a `return` ends the computation, an `if` joins both branches with the rest, and a call to another function binds its `Outcome` with a `match` that propagates an exception.  The emission is total: nothing is emitted for a construct the model does not cover; the construct is reported as a diagnostic instead.", "id": "src/testme/emit/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "6f8f983d49d23f2b", "symbol_count": 43, "symbols": [{"kind": "class", "line": 45, "name": "_Unsupported", "signature": "class _Unsupported(Exception)"}, {"kind": "class", "line": 53, "name": "EmitResult", "signature": "class EmitResult"}, {"kind": "function", "line": 66, "name": "_char", "signature": "def _char(c)"}, {"kind": "function", "line": 84, "name": "_chars", "signature": "def _chars(text)"}, {"kind": "function", "line": 90, "name": "_int", "signature": "def _int(text)"}, {"doc": "A binary64 literal as its exact dyadic: `m * 2^e` with `m` an integer.", "kind": "function", "line": 94, "name": "_float", "signature": "def _float(value)"}, {"kind": "function", "line": 100, "name": "_name", "signature": "def _name(name)"}, {"kind": "function", "line": 104, "name": "_prefix_name", "signature": "def _prefix_name(tir, name)"}, {"doc": "The runtime dispatch of a method call by the receiver's class.", "kind": "function", "line": 122, "name": "_method_dispatch", "signature": "def _method_dispatch(tir, target, name, args)"}, {"kind": "function", "line": 158, "name": "_is_call", "signature": "def _is_call(node)"}, {"kind": "function", "line": 162, "name": "_expr", "signature": "def _expr(node, tir)"}, {"doc": "Emit a comprehension as nested compFlatMap/compFilter folds.", "kind": "function", "line": 303, "name": "_comprehension", "signature": "def _comprehension(node, tir)"}, {"doc": "Tag check against the class names: classes are not values in the model.", "kind": "function", "line": 360, "name": "_isinstance", "signature": "def _isinstance(target, classes, tir)"}, {"kind": "function", "line": 392, "name": "_builtin", "signature": "def _builtin(node, tir)"}, {"doc": "Whether an expression contains a call anywhere inside it.", "kind": "function", "line": 410, "name": "_has_call", "signature": "def _has_call(node)"}, {"doc": "Emit a call statement, hoisting calls nested in its arguments.", "kind": "function", "line": 421, "name": "_call", "signature": "def _call(node, tir)"}, {"kind": "function", "line": 435, "name": "_call_plain", "signature": "def _call_plain(node, tir)"}, {"doc": "Bind every call to a function of the module, left to right.\n\nA call under `and`/`or`/a conditional would be evaluated unconditionally,\nso it is rejected instead of changing the meaning of the expression.", "kind": "function", "line": 503, "name": "_rewrite_calls", "signature": "def _rewrite_calls(node, counter, bindings, strict)"}, {"kind": "function", "line": 535, "name": "_outcome_expr", "signature": "def _outcome_expr(node, tir)"}, {"kind": "function", "line": 545, "name": "_references", "signature": "def _references(body)"}, {"kind": "function", "line": 562, "name": "_stmts", "signature": "def _stmts(body, tir, cont, owner, loops, bound, brk, cont_loop)"}, {"doc": "Escape a Python string for a Lean string literal.", "kind": "function", "line": 854, "name": "_lean_string", "signature": "def _lean_string(text)"}, {"doc": "Render the raised message: only a literal string survives the model.", "kind": "function", "line": 865, "name": "_exception_message", "signature": "def _exception_message(node)"}, {"doc": "Return whether a statement list can leave its enclosing block.", "kind": "function", "line": 872, "name": "_has_early_exit", "signature": "def _has_early_exit(body)"}, {"doc": "Emit the ordered `except` arms of a try statement.", "kind": "function", "line": 890, "name": "_handlers", "signature": "def _handlers(handlers, tir, rest)"}, {"doc": "Every `return` value expression reachable in a statement list.", "kind": "function", "line": 916, "name": "_returns", "signature": "def _returns(body)"}, {"doc": "Whether a return expression is a literal Python-falsy constant.", "kind": "function", "line": 937, "name": "_literal_falsy", "signature": "def _literal_falsy(expr)"}, {"doc": "Whether `__exit__` may return a truthy verdict.\n\nConservative: an unknown manager class, or any non-literal return,\ncounts as suppressing. Literal `False`/`None` returns never suppress.", "kind": "function", "line": 945, "name": "_exit_may_suppress", "signature": "def _exit_may_suppress(tir, context)"}, {"doc": "Collect every name a try body may rebind, so the marker carries state.", "kind": "function", "line": 962, "name": "_try_writes", "signature": "def _try_writes(body, writes)"}, {"kind": "function", "line": 977, "name": "_loop_writes", "signature": "def _loop_writes(body, writes)"}, {"doc": "The static iterations of a loop, or None when the bound is not literal.", "kind": "function", "line": 1003, "name": "_unroll", "signature": "def _unroll(node)"}, {"kind": "function", "line": 1021, "name": "_function", "signature": "def _function(fn, tir)"}, {"kind": "function", "line": 1032, "name": "law_ident", "signature": "def law_ident(name)"}, {"kind": "function", "line": 1036, "name": "_law_def", "signature": "def _law_def(ident, kind, arity, expr, params, context)"}, {"kind": "function", "line": 1045, "name": "_proof_block", "signature": "def _proof_block(proof)"}, {"doc": "Emit `requires`/`ensures` definitions and the theorem statement.\n\nThe statement comes from the translator; the proof is the only text the\nuser supplies. A law without a proof is rejected, never emitted as\n`sorry`.", "kind": "function", "line": 1050, "name": "emit_law", "signature": "def emit_law(law)"}, {"kind": "function", "line": 1136, "name": "_call_dependencies", "signature": "def _call_dependencies(function)"}, {"doc": "Order functions so callees come first (Lean needs them declared).", "kind": "function", "line": 1152, "name": "_order_functions", "signature": "def _order_functions(functions)"}, {"kind": "function", "line": 1175, "name": "emit_module", "signature": "def emit_module(tir)"}, {"kind": "method", "line": 46, "name": "__init__", "signature": "def __init__(self, message, hint)"}, {"kind": "method", "line": 58, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 311, "name": "build", "signature": "def build(index)"}, {"kind": "function", "line": 548, "name": "walk", "signature": "def walk(node)"}]}, {"id": "src/testme/grounding/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "07b11dc5b2796f3c", "symbol_count": 14, "symbols": [{"kind": "class", "line": 18, "name": "GroundingReport", "signature": "class GroundingReport"}, {"kind": "function", "line": 39, "name": "capture", "signature": "def capture(fn, value)"}, {"kind": "function", "line": 46, "name": "differential", "signature": "def differential(left, right, inputs)"}, {"kind": "function", "line": 62, "name": "_int_lists", "signature": "def _int_lists(rng, n)"}, {"kind": "function", "line": 70, "name": "_len_values", "signature": "def _len_values(rng, n)"}, {"kind": "function", "line": 82, "name": "_ints", "signature": "def _ints(rng, n)"}, {"kind": "function", "line": 89, "name": "_scalars", "signature": "def _scalars(rng, n)"}, {"kind": "function", "line": 128, "name": "_char", "signature": "def _char(c)"}, {"kind": "function", "line": 138, "name": "_encode", "signature": "def _encode(value)"}, {"kind": "function", "line": 159, "name": "_eval_source", "signature": "def _eval_source(lean, inputs)"}, {"kind": "class", "line": 170, "name": "LeanEvaluator", "signature": "class LeanEvaluator"}, {"kind": "function", "line": 214, "name": "ground_builtin", "signature": "def ground_builtin(builtin)"}, {"kind": "method", "line": 27, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 174, "name": "__call__", "signature": "def __call__(self, inputs)"}]}, {"doc": "Run generated Lean through the kernel and audit the axioms it used.  The generated file is elaborated by the pinned Lean toolchain of the `Lean/` project (`lake env lean`) in a subprocess with a timeout and a process group that is killed on expiry. A theorem is only `verified` when elaboration succeeds *and* `#print axioms` names no axiom outside the allowlist.", "id": "src/testme/kernel.py", "kind": "module", "label": "kernel.py", "language": "py", "sha256": "d03ac44ca17d2220", "symbol_count": 22, "symbols": [{"kind": "class", "line": 48, "name": "KernelResult", "signature": "class KernelResult"}, {"kind": "function", "line": 66, "name": "exit_code", "signature": "def exit_code(status)"}, {"kind": "function", "line": 70, "name": "find_lake", "signature": "def find_lake()"}, {"kind": "function", "line": 78, "name": "lean_project_dir", "signature": "def lean_project_dir(start)"}, {"kind": "function", "line": 92, "name": "parse_axioms", "signature": "def parse_axioms(output)"}, {"kind": "function", "line": 104, "name": "_with_strict_options", "signature": "def _with_strict_options(source)"}, {"kind": "function", "line": 113, "name": "_parse_errors", "signature": "def _parse_errors(output, filename)"}, {"kind": "function", "line": 131, "name": "_limits", "signature": "def _limits(cpu_s)"}, {"kind": "class", "line": 141, "name": "_Run", "signature": "class _Run"}, {"kind": "function", "line": 147, "name": "_run_lean", "signature": "def _run_lean(payload, timeout_s)"}, {"kind": "function", "line": 186, "name": "_toolchain_missing", "signature": "def _toolchain_missing()"}, {"kind": "function", "line": 203, "name": "_exhausted", "signature": "def _exhausted(run, timeout_s)"}, {"kind": "function", "line": 220, "name": "_audit", "signature": "def _audit(theorem, output)"}, {"doc": "Elaborate `source` and, when `theorem` is given, audit its axioms.\n\nWith a theorem, elaboration and kernel checking are split across two\nprocesses: the first one only produces an `.olean` (untrusted), and the\nsecond one imports it with `--trust=0`, so every imported declaration is\nre-type-checked by the kernel before the axioms are read.", "kind": "function", "line": 257, "name": "check_source", "signature": "def check_source(source)"}, {"kind": "function", "line": 386, "name": "_normalize_name", "signature": "def _normalize_name(name)"}, {"kind": "function", "line": 390, "name": "parse_axiom_reports", "signature": "def parse_axiom_reports(output)"}, {"doc": "Theorem and lemma names of a Lean source, qualified by their namespace.", "kind": "function", "line": 403, "name": "declared_theorems", "signature": "def declared_theorems(source)"}, {"kind": "class", "line": 433, "name": "DeclarationReport", "signature": "class DeclarationReport"}, {"doc": "Audit the axioms of every theorem by asking the kernel, not a regex.", "kind": "function", "line": 453, "name": "audit_declarations", "signature": "def audit_declarations(source)"}, {"kind": "method", "line": 56, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 132, "name": "apply", "signature": "def apply()"}, {"kind": "method", "line": 441, "name": "to_json", "signature": "def to_json(self)"}]}, {"id": "src/testme/law.py", "kind": "module", "label": "law.py", "language": "py", "sha256": "3356f35d0f7d7bce", "symbol_count": 5, "symbols": [{"kind": "class", "line": 18, "name": "Law", "signature": "class Law"}, {"kind": "function", "line": 35, "name": "law", "signature": "def law()"}, {"kind": "method", "line": 25, "name": "to_api", "signature": "def to_api(self)"}, {"kind": "function", "line": 36, "name": "decorate", "signature": "def decorate(fn)"}, {"kind": "function", "line": 46, "name": "wrapper", "signature": "def wrapper()"}]}, {"id": "src/testme/mcp/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "5de3708104e501e7", "symbol_count": 0, "symbols": []}, {"id": "src/testme/mcp/__main__.py", "kind": "module", "label": "__main__.py", "language": "py", "sha256": "6502feef0e44f175", "symbol_count": 0, "symbols": []}, {"id": "src/testme/mcp/server.py", "kind": "module", "label": "server.py", "language": "py", "sha256": "47095741ea07c2dd", "symbol_count": 3, "symbols": [{"kind": "function", "line": 10, "name": "build_server", "signature": "def build_server()"}, {"kind": "function", "line": 36, "name": "main", "signature": "def main()"}, {"kind": "function", "line": 29, "name": "run", "signature": "def run(code, timeout_s)"}]}, {"doc": "Mine ReadMenator's graph into canonical law candidates.  ReadMenator (https://github.com/grisuno/ReadMenator) emits `graph.json`: one node per module with its symbols, and `imports`/`calls` edges. This module consumes that graph -- it does not invent a second IR -- and answers, per function: which tests exercise it, which functions it closes over (topologically), and whether every call it can reach is pure.", "id": "src/testme/mine/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "7c34c947f4a60e33", "symbol_count": 13, "symbols": [{"kind": "class", "line": 31, "name": "Candidate", "signature": "class Candidate"}, {"kind": "class", "line": 49, "name": "MiningReport", "signature": "class MiningReport"}, {"kind": "function", "line": 63, "name": "_functions", "signature": "def _functions(graph)"}, {"kind": "function", "line": 75, "name": "_calls", "signature": "def _calls(graph)"}, {"kind": "function", "line": 86, "name": "_is_test", "signature": "def _is_test(name)"}, {"kind": "function", "line": 90, "name": "_pure_functions", "signature": "def _pure_functions(table, calls)"}, {"kind": "function", "line": 109, "name": "_closure", "signature": "def _closure(key, table, calls)"}, {"kind": "function", "line": 131, "name": "mine_graph", "signature": "def mine_graph(graph)"}, {"kind": "function", "line": 163, "name": "mine", "signature": "def mine(target)"}, {"kind": "method", "line": 38, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 54, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 114, "name": "display", "signature": "def display(node)"}, {"kind": "function", "line": 118, "name": "visit", "signature": "def visit(node)"}]}, {"id": "src/testme/plugin.py", "kind": "module", "label": "plugin.py", "language": "py", "sha256": "57504e25176bb7a5", "symbol_count": 7, "symbols": [{"kind": "function", "line": 10, "name": "pytest_addoption", "signature": "def pytest_addoption(parser)"}, {"kind": "function", "line": 26, "name": "pytest_configure", "signature": "def pytest_configure(config)"}, {"kind": "function", "line": 32, "name": "pytest_unconfigure", "signature": "def pytest_unconfigure(config)"}, {"kind": "function", "line": 38, "name": "pytest_runtest_makereport", "signature": "def pytest_runtest_makereport(item, call)"}, {"kind": "function", "line": 44, "name": "_verified_law_this_session", "signature": "def _verified_law_this_session(session)"}, {"kind": "function", "line": 54, "name": "pytest_sessionfinish", "signature": "def pytest_sessionfinish(session, exitstatus)"}, {"kind": "function", "line": 66, "name": "pytest_collection_modifyitems", "signature": "def pytest_collection_modifyitems(config, items)"}]}, {"doc": "Propose `@law` decorators for existing pytest tests without rewriting them.  The source is only ever *inserted into*: an import line and the decorator above the test. The test body, its comments and its formatting stay byte for byte. The caller gets a unified diff (and the modified text) instead of a silent overwrite, and `requires` is never invented: it starts as `True` with a `TODO(human-review)` marker next to every proposed clause.", "id": "src/testme/propose/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "837597b5e54bf7ea", "symbol_count": 13, "symbols": [{"kind": "class", "line": 26, "name": "ProposedLaw", "signature": "class ProposedLaw"}, {"kind": "class", "line": 44, "name": "ProposalReport", "signature": "class ProposalReport"}, {"kind": "function", "line": 63, "name": "_is_law_decorator", "signature": "def _is_law_decorator(node)"}, {"kind": "function", "line": 73, "name": "_has_law_import", "signature": "def _has_law_import(tree)"}, {"kind": "function", "line": 84, "name": "_test_functions", "signature": "def _test_functions(tree)"}, {"kind": "function", "line": 92, "name": "_called_functions", "signature": "def _called_functions(asserts, defined)"}, {"kind": "function", "line": 102, "name": "_has_literal", "signature": "def _has_literal(asserts)"}, {"kind": "function", "line": 110, "name": "_ensures", "signature": "def _ensures(asserts)"}, {"kind": "function", "line": 119, "name": "_decorator_lines", "signature": "def _decorator_lines(ensures)"}, {"kind": "function", "line": 128, "name": "propose", "signature": "def propose(source)"}, {"kind": "function", "line": 208, "name": "propose_file", "signature": "def propose_file(path)"}, {"kind": "method", "line": 33, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "method", "line": 52, "name": "to_json", "signature": "def to_json(self)"}]}, {"doc": "Resolve imported names in a law's closure to their module source.  A law lives in a test file but names the function under test through an import. The translator rejects every module-level import except testme, so the closure must carry the imported function's source instead of the import statement. Resolution is a pure path search (the module is never imported), which keeps it deterministic and free of side effects.", "id": "src/testme/resolve.py", "kind": "module", "label": "resolve.py", "language": "py", "sha256": "7311c767b77b86a8", "symbol_count": 23, "symbols": [{"doc": "One name bound by a module-level import.\n\nAttributes:\n    local: Name bound in the importing module.\n    module: Absolute dotted module the name comes from.\n    attribute: Original name inside that module (empty for module imports).", "kind": "class", "line": 22, "name": "ImportedName", "signature": "class ImportedName"}, {"doc": "Return the dotted package parts of `origin`'s directory, outermost first.", "kind": "function", "line": 36, "name": "_package_parts", "signature": "def _package_parts(origin)"}, {"doc": "Resolve a possibly relative import to an absolute dotted module.\n\nArgs:\n    module: The `module` part of the import statement, if any.\n    level: Relative level (0 for absolute imports).\n    origin: File containing the import.\n\nReturns:\n    The absolute dotted module, or None when a relative import climbs\n    above the package root.", "kind": "function", "line": 46, "name": "absolute_module", "signature": "def absolute_module(module, level, origin)"}, {"doc": "Map every module-level import binding to where it comes from.\n\nArgs:\n    tree: Parsed importing module.\n    origin: File the tree was parsed from.\n\nReturns:\n    Binding name to :class:`ImportedName`; star imports are ignored.", "kind": "function", "line": 69, "name": "import_table", "signature": "def import_table(tree, origin)"}, {"doc": "Return the directories searched for modules, in deterministic order.\n\nArgs:\n    origin: File containing the import.\n\nReturns:\n    The file's directory, its ancestors, then `sys.path` entries.", "kind": "function", "line": 97, "name": "search_roots", "signature": "def search_roots(origin)"}, {"doc": "Directories holding the interpreter's own modules (stdlib, site).", "kind": "function", "line": 118, "name": "_external_roots", "signature": "def _external_roots()"}, {"doc": "Whether `path` belongs to the project instead of the interpreter.\n\nThe closure only follows project modules: pulling stdlib internals\n(pathlib, dataclasses) would translate the whole standard library.\n\nArgs:\n    path: Candidate module file.\n\nReturns:\n    True when the file is outside the interpreter's own directories.", "kind": "function", "line": 130, "name": "is_project_module", "signature": "def is_project_module(path)"}, {"doc": "Locate the file of a dotted module without importing it.\n\nArgs:\n    dotted: Absolute dotted module name.\n    origin: File containing the import.\n\nReturns:\n    The module file, or None when no search root holds it.", "kind": "function", "line": 148, "name": "find_module", "signature": "def find_module(dotted, origin)"}, {"kind": "function", "line": 169, "name": "_definitions", "signature": "def _definitions(tree)"}, {"doc": "Return `name` and its same-module callees, callees before callers.", "kind": "function", "line": 173, "name": "_closure_order", "signature": "def _closure_order(name, table)"}, {"doc": "Parsed view of one module used by the cross-module closure.", "kind": "class", "line": 193, "name": "_ModuleState", "signature": "class _ModuleState"}, {"kind": "function", "line": 203, "name": "_module_state", "signature": "def _module_state(path)"}, {"doc": "Resolve `seeds` (names bound in `origin`) across modules, verbatim.\n\nFollows the import graph: a name imported from another project module\npulls in that module's function (with its own same-module callees,\nconstants and imports, recursively), so a law can pin a function whose\nlogic is spread over several files. Modules are parsed, never imported,\nso resolution stays deterministic and side-effect free.\n\nArgs:\n    origin: File that binds the seed names (usually a test file).\n    seeds: Names to resolve, e.g. the functions a law calls.\n\nReturns:\n    Source chunks in dependency order (definitions before uses), or\n    None when a seed resolves to nothing.", "kind": "function", "line": 232, "name": "closure_sources", "signature": "def closure_sources(origin, seeds)"}, {"doc": "Return the verbatim source of `name` and its same-module closure.\n\nArgs:\n    path: Module file to read.\n    name: Top-level function to extract.\n\nReturns:\n    Source chunks in callee-first order, or None when the module does\n    not define the function.", "kind": "function", "line": 365, "name": "function_source", "signature": "def function_source(path, name)"}, {"kind": "function", "line": 178, "name": "visit", "signature": "def visit(current)"}, {"kind": "function", "line": 253, "name": "state", "signature": "def state(path)"}, {"kind": "function", "line": 258, "name": "chunk", "signature": "def chunk(path, node, current)"}, {"doc": "Loaded names with annotation subtrees skipped: a type annotation\nhas no runtime effect, so it must not drag a class into the closure.", "kind": "function", "line": 261, "name": "loaded", "signature": "def loaded(node)"}, {"kind": "function", "line": 295, "name": "visit_import", "signature": "def visit_import(module_path, local)"}, {"doc": "Imports declared inside a function body, resolved absolute.", "kind": "function", "line": 307, "name": "local_imports", "signature": "def local_imports(node, module_path)"}, {"kind": "function", "line": 323, "name": "visit_dependency", "signature": "def visit_dependency(module_path, dependency, locals_table)"}, {"kind": "function", "line": 337, "name": "visit", "signature": "def visit(module_path, name)"}, {"kind": "function", "line": 266, "name": "walk", "signature": "def walk(current)"}]}, {"id": "src/testme/sandbox.py", "kind": "module", "label": "sandbox.py", "language": "py", "sha256": "8378eada1354c919", "symbol_count": 9, "symbols": [{"kind": "class", "line": 119, "name": "RunResult", "signature": "class RunResult"}, {"kind": "function", "line": 140, "name": "preflight", "signature": "def preflight(code)"}, {"kind": "function", "line": 193, "name": "_environment", "signature": "def _environment(home)"}, {"kind": "function", "line": 208, "name": "_limits", "signature": "def _limits(memory_mb, cpu_s)"}, {"kind": "function", "line": 221, "name": "_decode", "signature": "def _decode(data)"}, {"kind": "function", "line": 229, "name": "run_code", "signature": "def run_code(code)"}, {"kind": "method", "line": 128, "name": "to_json", "signature": "def to_json(self)"}, {"kind": "function", "line": 154, "name": "add", "signature": "def add(node, code_name, message)"}, {"kind": "function", "line": 209, "name": "apply", "signature": "def apply()"}]}, {"id": "src/testme/tir/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "1a94dd71555f531a", "symbol_count": 36, "symbols": [{"doc": "A construct outside the modeled subset; reported as a TM1004 diagnostic.", "kind": "class", "line": 28, "name": "_Unsupported", "signature": "class _Unsupported(Exception)"}, {"kind": "function", "line": 172, "name": "_location", "signature": "def _location(filename, node)"}, {"kind": "function", "line": 180, "name": "_diagnostic", "signature": "def _diagnostic(filename, node, code, message, hint)"}, {"kind": "function", "line": 184, "name": "_dedupe", "signature": "def _dedupe(diagnostics)"}, {"kind": "function", "line": 195, "name": "_is_law_decorator", "signature": "def _is_law_decorator(node)"}, {"kind": "function", "line": 203, "name": "_check_function", "signature": "def _check_function(node, defined, filename, methods)"}, {"doc": "Reject a local import whose names are used and not defined here.\n\nAn unused local import has no effect on the pure semantics, so it is\ndropped. So is an import of a name the translation already defines (the\nclosure carries that function's source under the same name): the alias\nis the identity. Anything else would need the imported module in the\nmodel and is rejected.", "kind": "function", "line": 303, "name": "_check_local_imports", "signature": "def _check_local_imports(node, filename, defined)"}, {"doc": "Reject mutation that would escape the local rebinding rewrite.\n\n`xs.append(v)` compiles to `xs = xs + [v]` and `xs[i] = v` to\n`xs = setItem xs i v`, which are only sound while no other name aliases\nthe container and it is not being iterated at the time.", "kind": "function", "line": 349, "name": "_check_local_mutation", "signature": "def _check_local_mutation(node, filename)"}, {"kind": "function", "line": 409, "name": "_check_call", "signature": "def _check_call(node, defined, local_names, filename, methods)"}, {"kind": "function", "line": 459, "name": "_expr", "signature": "def _expr(node)"}, {"kind": "function", "line": 610, "name": "_statement", "signature": "def _statement(node)"}, {"doc": "Lower one `except` clause to its matched exception types and body.", "kind": "function", "line": 760, "name": "_handler", "signature": "def _handler(node)"}, {"doc": "Rename `old` loads to `new`, without entering nested comprehensions.", "kind": "function", "line": 789, "name": "_rename_loads", "signature": "def _rename_loads(node, old, new)"}, {"doc": "Hoist the first list comprehension of one statement into statements.\n\nDescends into expressions only: nested statement bodies are handled by\nthe caller so generated loops land in the right block.", "kind": "class", "line": 804, "name": "_HoistFirstListComp", "signature": "class _HoistFirstListComp(NodeTransformer)"}, {"doc": "Rewrite list comprehensions into prelude loops plus an accumulator.", "kind": "function", "line": 862, "name": "_hoist_comprehensions", "signature": "def _hoist_comprehensions(statements, counter)"}, {"doc": "Return whether a default value is a pure literal expression.", "kind": "function", "line": 882, "name": "_is_static_default", "signature": "def _is_static_default(node)"}, {"doc": "Complete calls that omit trailing positional arguments.", "kind": "class", "line": 893, "name": "_InjectDefaults", "signature": "class _InjectDefaults(NodeTransformer)"}, {"kind": "function", "line": 920, "name": "_function", "signature": "def _function(node)"}, {"kind": "function", "line": 935, "name": "_rewrite_builtins", "signature": "def _rewrite_builtins(node, names)"}, {"doc": "Parse one Python expression into TIR, or reject it with diagnostics.\n\n`defined` names the callables of the enclosing module and `variables` the\nbound parameters, so an unknown callable is rejected instead of emitted as\na free Lean identifier.", "kind": "function", "line": 957, "name": "translate_expression", "signature": "def translate_expression(source)"}, {"kind": "function", "line": 1000, "name": "_pairs", "signature": "def _pairs(node)"}, {"kind": "function", "line": 1006, "name": "_argument_names", "signature": "def _argument_names(function)"}, {"kind": "function", "line": 1011, "name": "_stored_names", "signature": "def _stored_names(node)"}, {"doc": "Hoist nested `def`s to top-level functions when they capture nothing.\n\nA nested function declared directly in a body is renamed to\n`<parent>__<name>` and translated as its own function. It may call itself,\nits siblings and module functions, but it may not read a local of an\nenclosing function: the model has no closures.\n\nArgs:\n    root: Top-level function to process (mutated in place).\n    filename: File name reported in diagnostics.\n    taken: Names already defined at module level.\n\nReturns:\n    The hoisted functions and the diagnostics that reject the shape.", "kind": "function", "line": 1019, "name": "_hoist_nested_functions", "signature": "def _hoist_nested_functions(root, filename, taken)"}, {"kind": "function", "line": 1179, "name": "translate_source", "signature": "def translate_source(source, module, filename)"}, {"kind": "class", "line": 792, "name": "_Rename", "signature": "class _Rename(NodeTransformer)"}, {"kind": "method", "line": 811, "name": "__init__", "signature": "def __init__(self, counter)"}, {"kind": "method", "line": 815, "name": "visit_If", "signature": "def visit_If(self, node)"}, {"kind": "method", "line": 818, "name": "visit_For", "signature": "def visit_For(self, node)"}, {"kind": "method", "line": 821, "name": "visit_While", "signature": "def visit_While(self, node)"}, {"kind": "method", "line": 824, "name": "visit_ListComp", "signature": "def visit_ListComp(self, node)"}, {"kind": "method", "line": 896, "name": "__init__", "signature": "def __init__(self, defaults, arity)"}, {"kind": "method", "line": 900, "name": "visit_Call", "signature": "def visit_Call(self, node)"}, {"kind": "function", "line": 1041, "name": "visit", "signature": "def visit(parent, prefix, ancestors)"}, {"kind": "method", "line": 793, "name": "visit_Name", "signature": "def visit_Name(self, name)"}, {"kind": "method", "line": 798, "name": "visit_ListComp", "signature": "def visit_ListComp(self, comp)"}]}, {"id": "tests/test_api.py", "kind": "module", "label": "test_api.py", "language": "py", "sha256": "0e0d36083cef6ef6", "symbol_count": 38, "symbols": [{"kind": "function", "line": 5, "name": "test_translate_pure_function", "signature": "def test_translate_pure_function()"}, {"kind": "function", "line": 14, "name": "test_translate_from_path", "signature": "def test_translate_from_path(tmp_path)"}, {"kind": "function", "line": 22, "name": "test_reject_impure_builtin", "signature": "def test_reject_impure_builtin()"}, {"kind": "function", "line": 29, "name": "test_reject_foreign_import", "signature": "def test_reject_foreign_import()"}, {"kind": "function", "line": 35, "name": "test_reject_nested_item_mutation", "signature": "def test_reject_nested_item_mutation()"}, {"kind": "function", "line": 41, "name": "test_class_with_only_pass_translates", "signature": "def test_class_with_only_pass_translates()"}, {"kind": "function", "line": 47, "name": "test_class_level_names_translate", "signature": "def test_class_level_names_translate()"}, {"kind": "function", "line": 55, "name": "test_reject_syntax_error", "signature": "def test_reject_syntax_error()"}, {"kind": "function", "line": 61, "name": "test_reject_unknown_callable", "signature": "def test_reject_unknown_callable()"}, {"kind": "function", "line": 67, "name": "test_verify_accepts_source_text", "signature": "def test_verify_accepts_source_text()"}, {"kind": "function", "line": 74, "name": "test_verify_is_structured_and_deterministic", "signature": "def test_verify_is_structured_and_deterministic()"}, {"kind": "function", "line": 85, "name": "test_receipt_shape_matches_schema_contract", "signature": "def test_receipt_shape_matches_schema_contract()"}, {"kind": "function", "line": 101, "name": "test_verify_reports_missing_proof", "signature": "def test_verify_reports_missing_proof()"}, {"kind": "function", "line": 106, "name": "test_check_axioms", "signature": "def test_check_axioms()"}, {"kind": "function", "line": 111, "name": "test_cache_stats", "signature": "def test_cache_stats(tmp_path, monkeypatch)"}, {"kind": "function", "line": 120, "name": "test_help_topics", "signature": "def test_help_topics()"}, {"kind": "function", "line": 126, "name": "test_verify_rejects_vacuous_requires", "signature": "def test_verify_rejects_vacuous_requires()"}, {"kind": "function", "line": 131, "name": "test_translate_list_comprehension_hoists_to_a_loop", "signature": "def test_translate_list_comprehension_hoists_to_a_loop()"}, {"kind": "function", "line": 139, "name": "test_translate_list_comprehension_with_a_filter", "signature": "def test_translate_list_comprehension_with_a_filter()"}, {"kind": "function", "line": 144, "name": "test_comprehension_target_does_not_leak", "signature": "def test_comprehension_target_does_not_leak()"}, {"kind": "function", "line": 151, "name": "test_multi_generator_comprehension_translates", "signature": "def test_multi_generator_comprehension_translates()"}, {"kind": "function", "line": 159, "name": "test_translate_fills_default_arguments", "signature": "def test_translate_fills_default_arguments()"}, {"kind": "function", "line": 169, "name": "test_explicit_argument_wins_over_the_default", "signature": "def test_explicit_argument_wins_over_the_default()"}, {"kind": "function", "line": 175, "name": "test_reject_non_literal_default", "signature": "def test_reject_non_literal_default()"}, {"kind": "function", "line": 181, "name": "test_reject_keyword_only_default", "signature": "def test_reject_keyword_only_default()"}, {"kind": "function", "line": 187, "name": "test_translate_fstring_concatenates_parts", "signature": "def test_translate_fstring_concatenates_parts()"}, {"kind": "function", "line": 201, "name": "test_reject_fstring_format_spec", "signature": "def test_reject_fstring_format_spec()"}, {"kind": "function", "line": 207, "name": "test_reject_fstring_conversion", "signature": "def test_reject_fstring_conversion()"}, {"kind": "function", "line": 213, "name": "test_local_import_unused_is_dropped", "signature": "def test_local_import_unused_is_dropped()"}, {"kind": "function", "line": 218, "name": "test_local_import_used_is_rejected", "signature": "def test_local_import_used_is_rejected()"}, {"kind": "function", "line": 224, "name": "test_translate_generator_expression_materializes", "signature": "def test_translate_generator_expression_materializes()"}, {"kind": "function", "line": 231, "name": "test_translate_item_assignment", "signature": "def test_translate_item_assignment()"}, {"kind": "function", "line": 242, "name": "test_attribute_assignment_translates", "signature": "def test_attribute_assignment_translates()"}, {"kind": "function", "line": 253, "name": "test_reject_item_mutation_of_an_aliased_container", "signature": "def test_reject_item_mutation_of_an_aliased_container()"}, {"kind": "function", "line": 259, "name": "test_hoist_nested_function", "signature": "def test_hoist_nested_function()"}, {"kind": "function", "line": 273, "name": "test_nested_function_capture_is_lifted", "signature": "def test_nested_function_capture_is_lifted()"}, {"kind": "function", "line": 282, "name": "test_nested_function_capture_of_reassigned_local_translates", "signature": "def test_nested_function_capture_of_reassigned_local_translates()"}, {"kind": "function", "line": 289, "name": "test_reject_conditional_nested_function", "signature": "def test_reject_conditional_nested_function()"}]}, {"id": "tests/test_audit.py", "kind": "module", "label": "test_audit.py", "language": "py", "sha256": "5ac80b5854520c4f", "symbol_count": 7, "symbols": [{"kind": "function", "line": 4, "name": "test_allowed_axioms", "signature": "def test_allowed_axioms()"}, {"kind": "function", "line": 10, "name": "test_forbidden_axiom", "signature": "def test_forbidden_axiom()"}, {"kind": "function", "line": 17, "name": "test_lean_source_patterns", "signature": "def test_lean_source_patterns()"}, {"kind": "function", "line": 25, "name": "test_lean_source_clean", "signature": "def test_lean_source_clean()"}, {"kind": "function", "line": 29, "name": "test_proof_may_only_contain_tactics", "signature": "def test_proof_may_only_contain_tactics()"}, {"kind": "function", "line": 33, "name": "test_proof_cannot_redeclare_the_goal", "signature": "def test_proof_cannot_redeclare_the_goal()"}, {"kind": "function", "line": 38, "name": "test_proof_cannot_smuggle_commands", "signature": "def test_proof_cannot_smuggle_commands()"}]}, {"id": "tests/test_badge.py", "kind": "module", "label": "test_badge.py", "language": "py", "sha256": "af35dab5666f21ed", "symbol_count": 6, "symbols": [{"kind": "function", "line": 11, "name": "test_footer_line_is_english_without_emoji", "signature": "def test_footer_line_is_english_without_emoji()"}, {"kind": "function", "line": 18, "name": "test_footer_block_is_anchored", "signature": "def test_footer_block_is_anchored()"}, {"kind": "function", "line": 25, "name": "test_ensure_footer_appends_when_missing", "signature": "def test_ensure_footer_appends_when_missing(tmp_path)"}, {"kind": "function", "line": 34, "name": "test_ensure_footer_is_idempotent", "signature": "def test_ensure_footer_is_idempotent(tmp_path)"}, {"kind": "function", "line": 41, "name": "test_ensure_footer_wraps_plain_line", "signature": "def test_ensure_footer_wraps_plain_line(tmp_path)"}, {"kind": "function", "line": 53, "name": "test_ensure_footer_missing_readme", "signature": "def test_ensure_footer_missing_readme(tmp_path)"}]}, {"doc": "Tests for the C front end and the Lean emitter.", "id": "tests/test_cfront.py", "kind": "module", "label": "test_cfront.py", "language": "py", "sha256": "bf7d6df99139d71c", "symbol_count": 11, "symbols": [{"kind": "function", "line": 37, "name": "test_c_translation_accepts_the_subset", "signature": "def test_c_translation_accepts_the_subset()"}, {"kind": "function", "line": 44, "name": "test_c_translation_rejects_pointers_arithmetic", "signature": "def test_c_translation_rejects_pointers_arithmetic()"}, {"kind": "function", "line": 51, "name": "test_c_translation_rejects_structs", "signature": "def test_c_translation_rejects_structs()"}, {"kind": "function", "line": 56, "name": "test_c_divisions_are_truncating", "signature": "def test_c_divisions_are_truncating()"}, {"kind": "function", "line": 63, "name": "test_python_division_is_floor", "signature": "def test_python_division_is_floor()"}, {"kind": "function", "line": 70, "name": "test_clamp_lowers_identically", "signature": "def test_clamp_lowers_identically()"}, {"kind": "function", "line": 77, "name": "test_has_at_lowers_identically", "signature": "def test_has_at_lowers_identically()"}, {"kind": "function", "line": 84, "name": "test_wide_unsigned_is_typed_and_wrapped", "signature": "def test_wide_unsigned_is_typed_and_wrapped()"}, {"kind": "function", "line": 92, "name": "test_emit_floats", "signature": "def test_emit_floats()"}, {"kind": "function", "line": 99, "name": "test_emit_accepts_loops_with_returns", "signature": "def test_emit_accepts_loops_with_returns()"}, {"kind": "function", "line": 106, "name": "test_prefix_separates_the_two_sides", "signature": "def test_prefix_separates_the_two_sides()"}]}, {"doc": "Differential oracle: the Lean model of C must agree with clang's output.  clang is only an oracle here, never part of the trusted base: it is compiled and run outside the kernel, and any divergence fails the test.", "id": "tests/test_cfront_oracle.py", "kind": "module", "label": "test_cfront_oracle.py", "language": "py", "sha256": "0275194f87bfb323", "symbol_count": 14, "symbols": [{"kind": "function", "line": 47, "name": "clang_outputs", "signature": "def clang_outputs(tmp_path, source, name, inputs, cast, fmt)"}, {"kind": "function", "line": 65, "name": "lean_outputs", "signature": "def lean_outputs(source, name, inputs)"}, {"kind": "function", "line": 86, "name": "test_clamp_matches_clang", "signature": "def test_clamp_matches_clang(tmp_path)"}, {"kind": "function", "line": 109, "name": "test_unsigned_char_wraps_like_clang", "signature": "def test_unsigned_char_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 116, "name": "test_signed_char_wraps_like_clang", "signature": "def test_signed_char_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 134, "name": "test_narrow_locals_wrap_like_clang", "signature": "def test_narrow_locals_wrap_like_clang(tmp_path)"}, {"kind": "function", "line": 150, "name": "test_unsigned_int_wraps_like_clang", "signature": "def test_unsigned_int_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 169, "name": "test_unsigned_int_locals_wrap_like_clang", "signature": "def test_unsigned_int_locals_wrap_like_clang(tmp_path)"}, {"kind": "function", "line": 186, "name": "test_unsigned_long_wraps_like_clang", "signature": "def test_unsigned_long_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 203, "name": "test_uint64_t_wraps_like_clang", "signature": "def test_uint64_t_wraps_like_clang(tmp_path)"}, {"kind": "function", "line": 221, "name": "test_mixed_signed_unsigned_comparison_matches_clang", "signature": "def test_mixed_signed_unsigned_comparison_matches_clang(tmp_path)"}, {"kind": "function", "line": 238, "name": "test_unsigned_to_signed_conversion_matches_clang", "signature": "def test_unsigned_to_signed_conversion_matches_clang(tmp_path)"}, {"kind": "function", "line": 255, "name": "test_signed_to_unsigned_conversion_matches_clang", "signature": "def test_signed_to_unsigned_conversion_matches_clang(tmp_path)"}, {"kind": "function", "line": 272, "name": "test_unsigned_division_matches_clang", "signature": "def test_unsigned_division_matches_clang(tmp_path)"}]}, {"id": "tests/test_cli.py", "kind": "module", "label": "test_cli.py", "language": "py", "sha256": "499e62c9a4387bb0", "symbol_count": 9, "symbols": [{"kind": "function", "line": 6, "name": "test_version", "signature": "def test_version(capsys)"}, {"kind": "function", "line": 11, "name": "test_help_topic", "signature": "def test_help_topic(capsys)"}, {"kind": "function", "line": 17, "name": "test_translate_ok", "signature": "def test_translate_ok(tmp_path, capsys)"}, {"kind": "function", "line": 26, "name": "test_translate_rejected", "signature": "def test_translate_rejected(tmp_path, capsys)"}, {"kind": "function", "line": 33, "name": "test_verify_prints_receipt", "signature": "def test_verify_prints_receipt(capsys)"}, {"kind": "function", "line": 40, "name": "test_audit_lean", "signature": "def test_audit_lean(tmp_path, capsys)"}, {"kind": "function", "line": 48, "name": "test_ground_unknown", "signature": "def test_ground_unknown(capsys)"}, {"kind": "function", "line": 54, "name": "test_cache_stats", "signature": "def test_cache_stats(tmp_path, monkeypatch, capsys)"}, {"kind": "function", "line": 60, "name": "test_receipt_is_identical_across_cli_and_api", "signature": "def test_receipt_is_identical_across_cli_and_api(capsys)"}]}, {"doc": "Comprehension expressions over the modeled values, checked by the kernel.", "id": "tests/test_comprehensions.py", "kind": "module", "label": "test_comprehensions.py", "language": "py", "sha256": "ced892ee870c2a15", "symbol_count": 3, "symbols": [{"kind": "function", "line": 20, "name": "test_multi_generator_list_comp_verifies", "signature": "def test_multi_generator_list_comp_verifies()"}, {"kind": "function", "line": 28, "name": "test_dict_comp_verifies", "signature": "def test_dict_comp_verifies()"}, {"kind": "function", "line": 36, "name": "test_set_comp_verifies", "signature": "def test_set_comp_verifies()"}]}, {"id": "tests/test_determinism.py", "kind": "module", "label": "test_determinism.py", "language": "py", "sha256": "614490539ef06988", "symbol_count": 5, "symbols": [{"kind": "function", "line": 4, "name": "test_canonical_json_sorts_keys_and_normalizes_unicode", "signature": "def test_canonical_json_sorts_keys_and_normalizes_unicode()"}, {"kind": "function", "line": 8, "name": "test_canonical_json_rejects_nan", "signature": "def test_canonical_json_rejects_nan()"}, {"kind": "function", "line": 15, "name": "test_cache_key_is_stable", "signature": "def test_cache_key_is_stable()"}, {"kind": "function", "line": 26, "name": "test_cache_key_changes_with_proof", "signature": "def test_cache_key_changes_with_proof()"}, {"kind": "function", "line": 36, "name": "test_sha256_file", "signature": "def test_sha256_file(tmp_path)"}]}, {"doc": "The Lean emitter routes modeled builtins through the `Value` runtime.", "id": "tests/test_emit.py", "kind": "module", "label": "test_emit.py", "language": "py", "sha256": "7dfbbf8fdec86c51", "symbol_count": 7, "symbols": [{"kind": "function", "line": 7, "name": "_lean", "signature": "def _lean(source)"}, {"kind": "function", "line": 14, "name": "test_builtin_in_return_position", "signature": "def test_builtin_in_return_position()"}, {"kind": "function", "line": 21, "name": "test_builtin_in_expression_position", "signature": "def test_builtin_in_expression_position()"}, {"kind": "function", "line": 28, "name": "test_builtin_in_let_position", "signature": "def test_builtin_in_let_position()"}, {"kind": "function", "line": 35, "name": "test_unmodeled_builtin_is_rejected_not_emitted", "signature": "def test_unmodeled_builtin_is_rejected_not_emitted()"}, {"kind": "function", "line": 42, "name": "test_builtin_keyword_arguments_are_rejected", "signature": "def test_builtin_keyword_arguments_are_rejected()"}, {"kind": "function", "line": 48, "name": "test_identity_comparison_is_rejected", "signature": "def test_identity_comparison_is_rejected()"}]}, {"doc": "The MVP of PLAN.md M3: the example laws really verify.", "id": "tests/test_examples.py", "kind": "module", "label": "test_examples.py", "language": "py", "sha256": "39111992b5e8bd81", "symbol_count": 6, "symbols": [{"kind": "function", "line": 37, "name": "test_suma_append_verifies", "signature": "def test_suma_append_verifies()"}, {"kind": "function", "line": 44, "name": "test_sum_empty_verifies", "signature": "def test_sum_empty_verifies()"}, {"kind": "function", "line": 51, "name": "test_buggy_suma_fails_the_law_without_weakening_it", "signature": "def test_buggy_suma_fails_the_law_without_weakening_it(tmp_path)"}, {"kind": "function", "line": 59, "name": "test_total_loop_verifies", "signature": "def test_total_loop_verifies()"}, {"kind": "function", "line": 70, "name": "test_sum_all_dynamic_loop_verifies", "signature": "def test_sum_all_dynamic_loop_verifies()"}, {"kind": "function", "line": 81, "name": "test_countdown_while_loop_verifies", "signature": "def test_countdown_while_loop_verifies()"}]}, {"doc": "try/except/raise lowering and its kernel semantics.", "id": "tests/test_exceptions.py", "kind": "module", "label": "test_exceptions.py", "language": "py", "sha256": "f4f179eac63c6e80", "symbol_count": 7, "symbols": [{"kind": "function", "line": 31, "name": "test_translate_try_except_records_handlers", "signature": "def test_translate_try_except_records_handlers()"}, {"kind": "function", "line": 41, "name": "test_translate_bare_except_is_a_catch_all", "signature": "def test_translate_bare_except_is_a_catch_all()"}, {"kind": "function", "line": 49, "name": "test_translate_except_tuple_and_binding", "signature": "def test_translate_except_tuple_and_binding()"}, {"kind": "function", "line": 59, "name": "test_reject_try_finally", "signature": "def test_reject_try_finally()"}, {"kind": "function", "line": 65, "name": "test_reject_unmodeled_exception_type", "signature": "def test_reject_unmodeled_exception_type()"}, {"kind": "function", "line": 73, "name": "test_raised_exception_is_caught_with_state", "signature": "def test_raised_exception_is_caught_with_state()"}, {"kind": "function", "line": 85, "name": "test_normal_path_keeps_body_rebindings", "signature": "def test_normal_path_keeps_body_rebindings()"}]}, {"doc": "binary64 floats as canonical dyadics with explicit rounding, kernel checked.", "id": "tests/test_floats.py", "kind": "module", "label": "test_floats.py", "language": "py", "sha256": "db6bcf1f37a14ac3", "symbol_count": 10, "symbols": [{"kind": "function", "line": 19, "name": "_verify", "signature": "def _verify(name, ensures, proof)"}, {"kind": "function", "line": 25, "name": "test_translate_float_constant", "signature": "def test_translate_float_constant()"}, {"kind": "function", "line": 36, "name": "test_exact_sum", "signature": "def test_exact_sum()"}, {"doc": "`0.1 + 0.2` is the rounded sum, not the decimal 0.3.", "kind": "function", "line": 41, "name": "test_classic_rounding", "signature": "def test_classic_rounding()"}, {"doc": "Witness: `(2^53 + 1) - 2^53` rounds to 0.", "kind": "function", "line": 47, "name": "test_addition_is_not_associative_left", "signature": "def test_addition_is_not_associative_left()"}, {"doc": "The other grouping of the same witness gives 1.", "kind": "function", "line": 53, "name": "test_addition_is_not_associative_right", "signature": "def test_addition_is_not_associative_right()"}, {"doc": "Halfway between 1.0 and the next float rounds to the even significand.", "kind": "function", "line": 59, "name": "test_ties_to_even", "signature": "def test_ties_to_even()"}, {"kind": "function", "line": 65, "name": "test_mixed_int_float", "signature": "def test_mixed_int_float()"}, {"kind": "function", "line": 70, "name": "test_overflow_saturates_to_infinity", "signature": "def test_overflow_saturates_to_infinity()"}, {"kind": "function", "line": 75, "name": "test_subnormal_product_is_exact", "signature": "def test_subnormal_product_is_exact()"}]}, {"id": "tests/test_grounding.py", "kind": "module", "label": "test_grounding.py", "language": "py", "sha256": "70f36e310f90e313", "symbol_count": 10, "symbols": [{"kind": "function", "line": 14, "name": "test_differential_detects_divergence", "signature": "def test_differential_detects_divergence()"}, {"kind": "function", "line": 21, "name": "test_ground_without_lean_is_explicit", "signature": "def test_ground_without_lean_is_explicit()"}, {"kind": "function", "line": 27, "name": "test_ground_with_reference_model", "signature": "def test_ground_with_reference_model()"}, {"kind": "function", "line": 33, "name": "test_ground_unknown_builtin", "signature": "def test_ground_unknown_builtin()"}, {"kind": "function", "line": 38, "name": "test_at_least_ten_lean_evaluators_are_registered", "signature": "def test_at_least_ten_lean_evaluators_are_registered()"}, {"kind": "function", "line": 43, "name": "test_ground_len_against_the_lean_model", "signature": "def test_ground_len_against_the_lean_model()"}, {"kind": "function", "line": 50, "name": "test_ground_sum_against_the_lean_model", "signature": "def test_ground_sum_against_the_lean_model()"}, {"kind": "function", "line": 56, "name": "test_ground_reversed_against_the_lean_model", "signature": "def test_ground_reversed_against_the_lean_model()"}, {"kind": "function", "line": 62, "name": "test_a_wrong_model_diverges", "signature": "def test_a_wrong_model_diverges()"}, {"kind": "function", "line": 69, "name": "test_grounding_scale_acceptance", "signature": "def test_grounding_scale_acceptance()"}]}, {"doc": "Item read/assignment over the modeled values, checked by the kernel.", "id": "tests/test_items.py", "kind": "module", "label": "test_items.py", "language": "py", "sha256": "f2630edccd928496", "symbol_count": 10, "symbols": [{"kind": "function", "line": 20, "name": "test_list_item_update_verifies", "signature": "def test_list_item_update_verifies()"}, {"kind": "function", "line": 28, "name": "test_dict_item_update_verifies", "signature": "def test_dict_item_update_verifies()"}, {"kind": "function", "line": 37, "name": "test_tuple_membership_verifies", "signature": "def test_tuple_membership_verifies()"}, {"kind": "function", "line": 46, "name": "test_dict_membership_verifies", "signature": "def test_dict_membership_verifies()"}, {"kind": "function", "line": 55, "name": "test_module_constant_verifies", "signature": "def test_module_constant_verifies()"}, {"kind": "function", "line": 63, "name": "test_dict_get_with_default_verifies", "signature": "def test_dict_get_with_default_verifies()"}, {"kind": "function", "line": 72, "name": "test_dict_get_without_default_verifies", "signature": "def test_dict_get_without_default_verifies()"}, {"kind": "function", "line": 80, "name": "test_tuple_unpacking_from_call_verifies", "signature": "def test_tuple_unpacking_from_call_verifies()"}, {"kind": "function", "line": 88, "name": "test_tuple_unpacking_from_list_verifies", "signature": "def test_tuple_unpacking_from_list_verifies()"}, {"kind": "function", "line": 96, "name": "test_tuple_swap_verifies", "signature": "def test_tuple_swap_verifies()"}]}, {"doc": "json.dumps over modeled values and print discarding, kernel checked.", "id": "tests/test_json.py", "kind": "module", "label": "test_json.py", "language": "py", "sha256": "152222bd5f19f028", "symbol_count": 14, "symbols": [{"kind": "function", "line": 36, "name": "test_print_is_discarded", "signature": "def test_print_is_discarded()"}, {"kind": "function", "line": 48, "name": "test_reject_print_keywords", "signature": "def test_reject_print_keywords()"}, {"kind": "function", "line": 55, "name": "test_json_list_verifies", "signature": "def test_json_list_verifies()"}, {"kind": "function", "line": 64, "name": "test_json_dict_verifies", "signature": "def test_json_dict_verifies()"}, {"kind": "function", "line": 78, "name": "test_print_verifies", "signature": "def test_print_verifies()"}, {"kind": "function", "line": 86, "name": "test_json_loads_translates", "signature": "def test_json_loads_translates()"}, {"kind": "function", "line": 93, "name": "test_json_loads_emits", "signature": "def test_json_loads_emits()"}, {"kind": "function", "line": 101, "name": "test_reject_loads_kwargs", "signature": "def test_reject_loads_kwargs()"}, {"kind": "function", "line": 109, "name": "test_json_loads_list_verifies", "signature": "def test_json_loads_list_verifies()"}, {"kind": "function", "line": 118, "name": "test_json_loads_dict_duplicate_keys_verifies", "signature": "def test_json_loads_dict_duplicate_keys_verifies()"}, {"kind": "function", "line": 132, "name": "test_json_dumps_float_verifies", "signature": "def test_json_dumps_float_verifies()"}, {"kind": "function", "line": 141, "name": "test_json_loads_float_roundtrip_verifies", "signature": "def test_json_loads_float_roundtrip_verifies()"}, {"kind": "function", "line": 155, "name": "test_json_roundtrip_list_verifies", "signature": "def test_json_roundtrip_list_verifies()"}, {"kind": "function", "line": 169, "name": "test_json_roundtrip_str_verifies", "signature": "def test_json_roundtrip_str_verifies()"}]}, {"doc": "Kernel orchestration: elaboration, axiom audit, statuses and exit codes.", "id": "tests/test_kernel.py", "kind": "module", "label": "test_kernel.py", "language": "py", "sha256": "3ab27005f9eaa586", "symbol_count": 18, "symbols": [{"kind": "function", "line": 23, "name": "test_parse_axioms_from_depends_on", "signature": "def test_parse_axioms_from_depends_on()"}, {"kind": "function", "line": 28, "name": "test_parse_axioms_from_no_axioms", "signature": "def test_parse_axioms_from_no_axioms()"}, {"kind": "function", "line": 32, "name": "test_parse_axioms_absent", "signature": "def test_parse_axioms_absent()"}, {"kind": "function", "line": 36, "name": "test_exit_codes_are_stable", "signature": "def test_exit_codes_are_stable()"}, {"kind": "function", "line": 44, "name": "test_preflight_rejects_sorry_before_the_kernel", "signature": "def test_preflight_rejects_sorry_before_the_kernel()"}, {"kind": "function", "line": 51, "name": "test_kernel_verifies_a_trivial_theorem", "signature": "def test_kernel_verifies_a_trivial_theorem()"}, {"kind": "function", "line": 58, "name": "test_verify_end_to_end", "signature": "def test_verify_end_to_end()"}, {"kind": "function", "line": 65, "name": "test_verify_reports_a_failed_law", "signature": "def test_verify_reports_a_failed_law()"}, {"kind": "function", "line": 72, "name": "test_generated_module_elaborates", "signature": "def test_generated_module_elaborates(tmp_path)"}, {"kind": "function", "line": 83, "name": "test_verify_rejects_unknown_predicate_without_guessing", "signature": "def test_verify_rejects_unknown_predicate_without_guessing()"}, {"kind": "function", "line": 94, "name": "test_parse_axiom_reports_per_declaration", "signature": "def test_parse_axiom_reports_per_declaration()"}, {"kind": "function", "line": 104, "name": "test_declared_theorems_tracks_namespaces_and_scopes", "signature": "def test_declared_theorems_tracks_namespaces_and_scopes()"}, {"kind": "function", "line": 123, "name": "test_audit_declarations_preflight_rejects_sorry", "signature": "def test_audit_declarations_preflight_rejects_sorry()"}, {"kind": "function", "line": 130, "name": "test_audit_declarations_allows_permitted_axioms", "signature": "def test_audit_declarations_allows_permitted_axioms()"}, {"kind": "function", "line": 137, "name": "test_kernel_audit_rejects_admit_that_evades_the_regex", "signature": "def test_kernel_audit_rejects_admit_that_evades_the_regex()"}, {"kind": "function", "line": 146, "name": "test_concrete_equality_closes_by_rfl", "signature": "def test_concrete_equality_closes_by_rfl()"}, {"kind": "function", "line": 152, "name": "test_concrete_string_equality_closes_by_rfl", "signature": "def test_concrete_string_equality_closes_by_rfl()"}, {"kind": "function", "line": 161, "name": "test_strict_recheck_rejects_implicit_binders", "signature": "def test_strict_recheck_rejects_implicit_binders()"}]}, {"id": "tests/test_lean_build.py", "kind": "module", "label": "test_lean_build.py", "language": "py", "sha256": "ecffb70130798d7b", "symbol_count": 2, "symbols": [{"kind": "function", "line": 12, "name": "_lake", "signature": "def _lake()"}, {"kind": "function", "line": 21, "name": "test_lean_library_builds", "signature": "def test_lean_library_builds()"}]}, {"doc": "A2.4 first slice: loops with a literal bound unroll; the rest is rejected.", "id": "tests/test_loops.py", "kind": "module", "label": "test_loops.py", "language": "py", "sha256": "810db991577488e1", "symbol_count": 22, "symbols": [{"kind": "function", "line": 19, "name": "emit", "signature": "def emit(source)"}, {"kind": "function", "line": 25, "name": "test_for_over_a_list_literal_unrolls", "signature": "def test_for_over_a_list_literal_unrolls()"}, {"kind": "function", "line": 31, "name": "test_for_over_a_tuple_literal_unrolls", "signature": "def test_for_over_a_tuple_literal_unrolls()"}, {"kind": "function", "line": 37, "name": "test_for_over_range_unrolls", "signature": "def test_for_over_range_unrolls()"}, {"kind": "function", "line": 43, "name": "test_for_over_a_dynamic_iterable_recurses_structurally", "signature": "def test_for_over_a_dynamic_iterable_recurses_structurally()"}, {"kind": "function", "line": 50, "name": "test_return_inside_a_loop_body_emits", "signature": "def test_return_inside_a_loop_body_emits()"}, {"kind": "function", "line": 55, "name": "test_nested_loops_are_rejected", "signature": "def test_nested_loops_are_rejected()"}, {"kind": "function", "line": 61, "name": "test_range_over_the_unroll_cap_is_rejected", "signature": "def test_range_over_the_unroll_cap_is_rejected()"}, {"kind": "function", "line": 67, "name": "test_for_else_is_rejected", "signature": "def test_for_else_is_rejected()"}, {"kind": "function", "line": 75, "name": "test_while_emits_a_fuel_recursor", "signature": "def test_while_emits_a_fuel_recursor()"}, {"kind": "function", "line": 83, "name": "test_while_state_must_be_bound_before_the_loop", "signature": "def test_while_state_must_be_bound_before_the_loop()"}, {"kind": "function", "line": 89, "name": "test_while_else_is_rejected", "signature": "def test_while_else_is_rejected()"}, {"kind": "function", "line": 96, "name": "test_break_exits_the_while_with_its_state", "signature": "def test_break_exits_the_while_with_its_state()"}, {"kind": "function", "line": 102, "name": "test_continue_reenters_the_while_test", "signature": "def test_continue_reenters_the_while_test()"}, {"kind": "function", "line": 108, "name": "test_break_exits_the_for_with_its_state", "signature": "def test_break_exits_the_for_with_its_state()"}, {"kind": "function", "line": 114, "name": "test_break_in_an_unrolled_loop_skips_later_iterations", "signature": "def test_break_in_an_unrolled_loop_skips_later_iterations()"}, {"kind": "function", "line": 119, "name": "test_append_is_a_local_rebinding", "signature": "def test_append_is_a_local_rebinding()"}, {"kind": "function", "line": 131, "name": "test_append_on_an_aliased_list_is_rejected", "signature": "def test_append_on_an_aliased_list_is_rejected()"}, {"kind": "function", "line": 137, "name": "test_append_while_iterating_the_same_list_is_rejected", "signature": "def test_append_while_iterating_the_same_list_is_rejected()"}, {"kind": "function", "line": 143, "name": "test_append_in_an_expression_is_rejected", "signature": "def test_append_in_an_expression_is_rejected()"}, {"kind": "function", "line": 150, "name": "test_append_break_and_continue_verify_with_the_kernel", "signature": "def test_append_break_and_continue_verify_with_the_kernel()"}, {"kind": "function", "line": 172, "name": "test_list_comprehension_verifies_with_the_kernel", "signature": "def test_list_comprehension_verifies_with_the_kernel()"}]}, {"id": "tests/test_mcp.py", "kind": "module", "label": "test_mcp.py", "language": "py", "sha256": "1241d2e3939dba49", "symbol_count": 3, "symbols": [{"kind": "function", "line": 7, "name": "test_single_run_tool", "signature": "def test_single_run_tool()"}, {"kind": "function", "line": 13, "name": "test_run_tool_executes_code_mode", "signature": "def test_run_tool_executes_code_mode()"}, {"kind": "function", "line": 26, "name": "test_run_tool_reports_sandbox_violation", "signature": "def test_run_tool_reports_sandbox_violation()"}]}, {"doc": "Mining ReadMenator's graph into canonical law candidates.", "id": "tests/test_mine.py", "kind": "module", "label": "test_mine.py", "language": "py", "sha256": "307f8b16aab9da1e", "symbol_count": 10, "symbols": [{"kind": "function", "line": 15, "name": "_graph", "signature": "def _graph()"}, {"kind": "function", "line": 19, "name": "_by_name", "signature": "def _by_name(report)"}, {"kind": "function", "line": 23, "name": "test_suma_is_pure_and_exercised_by_its_test", "signature": "def test_suma_is_pure_and_exercised_by_its_test()"}, {"kind": "function", "line": 32, "name": "test_tests_are_not_candidates", "signature": "def test_tests_are_not_candidates()"}, {"kind": "function", "line": 37, "name": "test_impure_calls_are_not_candidates", "signature": "def test_impure_calls_are_not_candidates()"}, {"kind": "function", "line": 57, "name": "test_closure_is_topological_and_includes_the_function", "signature": "def test_closure_is_topological_and_includes_the_function()"}, {"kind": "function", "line": 78, "name": "test_c_front_builtins_are_pure", "signature": "def test_c_front_builtins_are_pure()"}, {"kind": "function", "line": 91, "name": "test_report_is_canonical_json_stable", "signature": "def test_report_is_canonical_json_stable()"}, {"kind": "function", "line": 98, "name": "test_non_graph_json_is_rejected", "signature": "def test_non_graph_json_is_rejected()"}, {"kind": "function", "line": 105, "name": "test_mine_runs_readmenator_on_a_directory", "signature": "def test_mine_runs_readmenator_on_a_directory(tmp_path)"}]}, {"doc": "Nested functions (hoisted, no capture), checked by the kernel.", "id": "tests/test_nested.py", "kind": "module", "label": "test_nested.py", "language": "py", "sha256": "e15ad0e0d1ffa406", "symbol_count": 2, "symbols": [{"kind": "function", "line": 31, "name": "test_nested_function_verifies", "signature": "def test_nested_function_verifies()"}, {"kind": "function", "line": 38, "name": "test_forward_call_orders_definitions", "signature": "def test_forward_call_orders_definitions()"}]}, {"doc": "Classes, attributes, Path and with over the modeled values, kernel checked.", "id": "tests/test_objects.py", "kind": "module", "label": "test_objects.py", "language": "py", "sha256": "1eaaa24417d38890", "symbol_count": 8, "symbols": [{"kind": "function", "line": 98, "name": "test_class_translates_to_method_functions", "signature": "def test_class_translates_to_method_functions()"}, {"kind": "function", "line": 123, "name": "test_constructor_and_method_dispatch_emit", "signature": "def test_constructor_and_method_dispatch_emit()"}, {"kind": "function", "line": 146, "name": "test_attribute_mutation_in_method_rebinds_locally", "signature": "def test_attribute_mutation_in_method_rebinds_locally()"}, {"kind": "function", "line": 162, "name": "test_attribute_read_translates", "signature": "def test_attribute_read_translates()"}, {"kind": "function", "line": 170, "name": "test_path_call_and_division_translate", "signature": "def test_path_call_and_division_translate()"}, {"kind": "function", "line": 177, "name": "test_with_translates", "signature": "def test_with_translates()"}, {"kind": "function", "line": 199, "name": "test_object_laws_verify", "signature": "def test_object_laws_verify()"}, {"kind": "function", "line": 218, "name": "test_property_static_and_class_methods_verify", "signature": "def test_property_static_and_class_methods_verify()"}]}, {"id": "tests/test_plugin.py", "kind": "module", "label": "test_plugin.py", "language": "py", "sha256": "b6ee15ee6c8f08c9", "symbol_count": 19, "symbols": [{"kind": "function", "line": 7, "name": "sample_law", "signature": "def sample_law(x)"}, {"kind": "function", "line": 11, "name": "test_metadata", "signature": "def test_metadata()"}, {"kind": "function", "line": 19, "name": "test_skips_without_verify", "signature": "def test_skips_without_verify(monkeypatch)"}, {"kind": "function", "line": 25, "name": "test_verify_mode_without_toolchain_skips", "signature": "def test_verify_mode_without_toolchain_skips(monkeypatch)"}, {"kind": "class", "line": 31, "name": "_FakeConfig", "signature": "class _FakeConfig"}, {"kind": "class", "line": 41, "name": "_FakeReport", "signature": "class _FakeReport"}, {"kind": "class", "line": 46, "name": "_FakeItem", "signature": "class _FakeItem"}, {"kind": "class", "line": 55, "name": "_FakeSession", "signature": "class _FakeSession"}, {"kind": "function", "line": 61, "name": "test_sessionfinish_marks_tested", "signature": "def test_sessionfinish_marks_tested(tmp_path)"}, {"kind": "function", "line": 71, "name": "test_sessionfinish_skips_without_flag", "signature": "def test_sessionfinish_skips_without_flag(tmp_path)"}, {"kind": "function", "line": 81, "name": "test_sessionfinish_skips_on_failure", "signature": "def test_sessionfinish_skips_on_failure(tmp_path)"}, {"kind": "function", "line": 91, "name": "test_sessionfinish_skips_when_every_law_was_skipped", "signature": "def test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)"}, {"kind": "function", "line": 101, "name": "test_sessionfinish_skips_when_no_law_ran", "signature": "def test_sessionfinish_skips_when_no_law_ran(tmp_path)"}, {"kind": "method", "line": 32, "name": "__init__", "signature": "def __init__(self, rootpath, testme)"}, {"kind": "method", "line": 36, "name": "getoption", "signature": "def getoption(self, name)"}, {"kind": "method", "line": 42, "name": "__init__", "signature": "def __init__(self, passed)"}, {"kind": "method", "line": 47, "name": "__init__", "signature": "def __init__(self, law, passed)"}, {"kind": "method", "line": 51, "name": "get_closest_marker", "signature": "def get_closest_marker(self, name)"}, {"kind": "method", "line": 56, "name": "__init__", "signature": "def __init__(self, config, items)"}]}, {"doc": "Proposing @law decorators without rewriting the test body.", "id": "tests/test_propose.py", "kind": "module", "label": "test_propose.py", "language": "py", "sha256": "abd0286fa46f4a3f", "symbol_count": 12, "symbols": [{"kind": "function", "line": 26, "name": "test_proposes_the_real_law_decorator", "signature": "def test_proposes_the_real_law_decorator()"}, {"kind": "function", "line": 38, "name": "test_requires_is_not_invented", "signature": "def test_requires_is_not_invented()"}, {"kind": "function", "line": 44, "name": "test_body_is_byte_for_byte_preserved", "signature": "def test_body_is_byte_for_byte_preserved()"}, {"kind": "function", "line": 51, "name": "test_diff_only_inserts_lines", "signature": "def test_diff_only_inserts_lines()"}, {"kind": "function", "line": 61, "name": "test_literal_asserts_are_refused_not_overfit", "signature": "def test_literal_asserts_are_refused_not_overfit()"}, {"kind": "function", "line": 67, "name": "test_import_is_added_once_for_many_tests", "signature": "def test_import_is_added_once_for_many_tests()"}, {"kind": "function", "line": 84, "name": "test_existing_law_decorator_is_not_duplicated", "signature": "def test_existing_law_decorator_is_not_duplicated()"}, {"kind": "function", "line": 100, "name": "test_tests_without_asserts_are_ignored", "signature": "def test_tests_without_asserts_are_ignored()"}, {"kind": "function", "line": 105, "name": "test_asserts_without_module_functions_are_ignored", "signature": "def test_asserts_without_module_functions_are_ignored()"}, {"kind": "function", "line": 110, "name": "test_proposal_is_idempotent", "signature": "def test_proposal_is_idempotent()"}, {"kind": "function", "line": 117, "name": "test_propose_file_does_not_write_by_default", "signature": "def test_propose_file_does_not_write_by_default(tmp_path)"}, {"kind": "function", "line": 125, "name": "test_propose_file_writes_only_when_asked", "signature": "def test_propose_file_writes_only_when_asked(tmp_path)"}]}, {"doc": "Ten attacks a hostile or mistaken input may attempt; each must be rejected.", "id": "tests/test_redteam.py", "kind": "module", "label": "test_redteam.py", "language": "py", "sha256": "6d198344aa529a46", "symbol_count": 15, "symbols": [{"kind": "function", "line": 17, "name": "codes", "signature": "def codes(result)"}, {"kind": "function", "line": 21, "name": "test_attack_01_command_smuggled_in_proof", "signature": "def test_attack_01_command_smuggled_in_proof()"}, {"kind": "function", "line": 25, "name": "test_attack_02_proof_redeclares_the_goal", "signature": "def test_attack_02_proof_redeclares_the_goal()"}, {"kind": "function", "line": 29, "name": "test_attack_03_identity_comparison", "signature": "def test_attack_03_identity_comparison()"}, {"kind": "function", "line": 36, "name": "test_attack_04_unknown_callable", "signature": "def test_attack_04_unknown_callable()"}, {"kind": "function", "line": 41, "name": "test_attack_05_global_mutation", "signature": "def test_attack_05_global_mutation()"}, {"kind": "function", "line": 46, "name": "test_attack_06_vacuous_requires", "signature": "def test_attack_06_vacuous_requires()"}, {"kind": "function", "line": 51, "name": "test_attack_07_missing_proof", "signature": "def test_attack_07_missing_proof()"}, {"kind": "function", "line": 57, "name": "test_attack_08_sorry", "signature": "def test_attack_08_sorry()"}, {"kind": "function", "line": 62, "name": "test_attack_09_new_axiom", "signature": "def test_attack_09_new_axiom()"}, {"kind": "function", "line": 67, "name": "test_attack_10_native_decide", "signature": "def test_attack_10_native_decide()"}, {"kind": "function", "line": 72, "name": "test_attack_11_sorry_at_kernel_level", "signature": "def test_attack_11_sorry_at_kernel_level()"}, {"kind": "function", "line": 80, "name": "test_attack_12_admit_at_kernel_level", "signature": "def test_attack_12_admit_at_kernel_level()"}, {"kind": "function", "line": 88, "name": "test_attack_13_native_decide_at_kernel_level", "signature": "def test_attack_13_native_decide_at_kernel_level()"}, {"kind": "function", "line": 96, "name": "test_attack_14_new_axiom_at_kernel_level", "signature": "def test_attack_14_new_axiom_at_kernel_level()"}]}, {"doc": "Import resolution and diagnostic robustness of the law closure.", "id": "tests/test_resolve.py", "kind": "module", "label": "test_resolve.py", "language": "py", "sha256": "465b7a9fe6964645", "symbol_count": 16, "symbols": [{"kind": "function", "line": 20, "name": "_write", "signature": "def _write(path, text)"}, {"kind": "function", "line": 26, "name": "test_import_table_maps_from_import", "signature": "def test_import_table_maps_from_import(tmp_path)"}, {"kind": "function", "line": 34, "name": "test_import_table_resolves_relative_imports", "signature": "def test_import_table_resolves_relative_imports(tmp_path)"}, {"kind": "function", "line": 44, "name": "test_relative_import_above_root_is_ignored", "signature": "def test_relative_import_above_root_is_ignored(tmp_path)"}, {"kind": "function", "line": 50, "name": "test_find_module_prefers_origin_tree", "signature": "def test_find_module_prefers_origin_tree(tmp_path)"}, {"kind": "function", "line": 56, "name": "test_find_module_supports_packages", "signature": "def test_find_module_supports_packages(tmp_path)"}, {"kind": "function", "line": 62, "name": "test_find_module_missing", "signature": "def test_find_module_missing(tmp_path)"}, {"kind": "function", "line": 67, "name": "test_function_source_includes_closure_callees_first", "signature": "def test_function_source_includes_closure_callees_first(tmp_path)"}, {"kind": "function", "line": 78, "name": "test_function_source_missing_name", "signature": "def test_function_source_missing_name(tmp_path)"}, {"kind": "function", "line": 83, "name": "test_function_source_unparsable_module", "signature": "def test_function_source_unparsable_module(tmp_path)"}, {"kind": "function", "line": 88, "name": "test_translate_unsupported_operator_is_a_diagnostic", "signature": "def test_translate_unsupported_operator_is_a_diagnostic()"}, {"kind": "function", "line": 95, "name": "test_translate_unsupported_loop_target_is_a_diagnostic", "signature": "def test_translate_unsupported_loop_target_is_a_diagnostic()"}, {"kind": "function", "line": 103, "name": "test_verify_resolves_an_imported_function", "signature": "def test_verify_resolves_an_imported_function(tmp_path)"}, {"kind": "function", "line": 119, "name": "test_verify_reports_an_unresolved_import", "signature": "def test_verify_reports_an_unresolved_import(tmp_path)"}, {"kind": "function", "line": 130, "name": "test_closure_skips_annotation_only_references", "signature": "def test_closure_skips_annotation_only_references(tmp_path)"}, {"kind": "function", "line": 142, "name": "test_closure_skips_isinstance_class_argument", "signature": "def test_closure_skips_isinstance_class_argument(tmp_path)"}]}, {"id": "tests/test_sandbox.py", "kind": "module", "label": "test_sandbox.py", "language": "py", "sha256": "9f4d7354bf750588", "symbol_count": 8, "symbols": [{"kind": "function", "line": 4, "name": "test_run_emits_canonical_value", "signature": "def test_run_emits_canonical_value()"}, {"kind": "function", "line": 10, "name": "test_blocks_open", "signature": "def test_blocks_open()"}, {"kind": "function", "line": 17, "name": "test_blocks_foreign_import", "signature": "def test_blocks_foreign_import()"}, {"kind": "function", "line": 22, "name": "test_blocks_dunder_access", "signature": "def test_blocks_dunder_access()"}, {"kind": "function", "line": 27, "name": "test_user_exception_is_reported", "signature": "def test_user_exception_is_reported()"}, {"kind": "function", "line": 34, "name": "test_syntax_error_is_structured", "signature": "def test_syntax_error_is_structured()"}, {"kind": "function", "line": 40, "name": "test_timeout_is_bounded", "signature": "def test_timeout_is_bounded()"}, {"kind": "function", "line": 46, "name": "test_blocks_module_escape_through_api", "signature": "def test_blocks_module_escape_through_api()"}]}, {"doc": "String builtins: `str()` grounding and f-string laws through the kernel.", "id": "tests/test_strings.py", "kind": "module", "label": "test_strings.py", "language": "py", "sha256": "4ee3d5fad84c4430", "symbol_count": 5, "symbols": [{"kind": "function", "line": 18, "name": "test_fstring_law_verifies_for_an_int", "signature": "def test_fstring_law_verifies_for_an_int()"}, {"kind": "function", "line": 26, "name": "test_fstring_law_verifies_for_a_string", "signature": "def test_fstring_law_verifies_for_a_string()"}, {"kind": "function", "line": 34, "name": "test_str_strip_lower_chain_verifies", "signature": "def test_str_strip_lower_chain_verifies()"}, {"kind": "function", "line": 42, "name": "test_str_startswith_verifies", "signature": "def test_str_startswith_verifies()"}, {"kind": "function", "line": 51, "name": "test_str_upper_endswith_verifies", "signature": "def test_str_upper_endswith_verifies()"}]}], "type": "CodePropertyGraph", "version": "1.0"}
```

---

## Architecture Reference

### PY (54 files)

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
- `AxiomReport` (line 101) `class AxiomReport`
- `GroundingReport` (line 117) `class GroundingReport`
- `TranslationResult` (line 139) `class TranslationResult`
- `VerifyResult` (line 157) `class VerifyResult`
- `_Cache` (line 525) `class _Cache`

**Functions:**
- `lean_toolchain` (line 180) `def lean_toolchain()`
- `translate` (line 218) `def translate(source, module)`
- `translate_c` (line 235) `def translate_c(source, module)` - *Parse pure C source into the same TIR as Python, or reject it.*
- `_law_roots` (line 252) `def _law_roots(law)`
- `_law_closure` (line 265) `def _law_closure(text, law, origin)` - *Keep only the functions the law reaches; None when it needs none.

This is the PLAN's dependency cutoff: unrelated imports and test helpers
never enter the translation, so a law verifies the code it names. A name
the law calls but the file imports is resolved to the imported module's
source (see :mod:`testme.resolve`), so a law can pin a function that
lives outside the test file without duplicating it.*
- `verify` (line 360) `def verify(law)`
- `check_axioms` (line 488) `def check_axioms(lean_src, filename)`
- `propose` (line 494) `def propose(path)` - *Propose `@law` decorators as a diff; never silently rewrites a test body.*
- `mine` (line 501) `def mine(target)` - *Mine a ReadMenator graph (or a directory through the CLI) into law candidates.*
- `kernel_axioms` (line 508) `def kernel_axioms(lean_src)` - *Audit the axioms of every theorem with the kernel, per declaration.*
- `ground` (line 515) `def ground(builtin, n, seed)`
- `_set_emitter` (line 568) `def _set_emitter(emitter)`
- `emit` (line 573) `def emit(value)`
- `export` (line 580) `def export(name)`
- `mark_tested` (line 588) `def mark_tested(project_path)` - *Leave the anchored TestMe footer in the project README.*
- `report` (line 595) `def report(receipt)`
- `help` (line 666) `def help(topic)`
- `find` (line 181) `def find(name)`
- `project_dir` (line 188) `def project_dir()`

**Methods:**
- `__init__` (line 42) `def __init__(self, code, message, hint)`
- `to_json` (line 48) `def to_json(self)`
- `to_json` (line 61) `def to_json(self)`
- `to_json` (line 72) `def to_json(self)`
- `to_json` (line 90) `def to_json(self)`
- `to_json` (line 107) `def to_json(self)`
- `to_json` (line 126) `def to_json(self)`
- `to_json` (line 146) `def to_json(self)`
- `to_json` (line 164) `def to_json(self)`
- `format` (line 173) `def format(self)`
- `root` (line 526) `def root(self)`
- `stats` (line 529) `def stats(self)`
- `invalidate` (line 536) `def invalidate(self)`
- `key` (line 545) `def key(self)`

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
- `_Unsupported` (line 45) `class _Unsupported(Exception)`
- `EmitResult` (line 53) `class EmitResult`

**Functions:**
- `_char` (line 66) `def _char(c)`
- `_chars` (line 84) `def _chars(text)`
- `_int` (line 90) `def _int(text)`
- `_float` (line 94) `def _float(value)` - *A binary64 literal as its exact dyadic: `m * 2^e` with `m` an integer.*
- `_name` (line 100) `def _name(name)`
- `_prefix_name` (line 104) `def _prefix_name(tir, name)`
- `_method_dispatch` (line 122) `def _method_dispatch(tir, target, name, args)` - *The runtime dispatch of a method call by the receiver's class.*
- `_is_call` (line 158) `def _is_call(node)`
- `_expr` (line 162) `def _expr(node, tir)`
- `_comprehension` (line 303) `def _comprehension(node, tir)` - *Emit a comprehension as nested compFlatMap/compFilter folds.*
- `_isinstance` (line 360) `def _isinstance(target, classes, tir)` - *Tag check against the class names: classes are not values in the model.*
- `_builtin` (line 392) `def _builtin(node, tir)`
- `_has_call` (line 410) `def _has_call(node)` - *Whether an expression contains a call anywhere inside it.*
- `_call` (line 421) `def _call(node, tir)` - *Emit a call statement, hoisting calls nested in its arguments.*
- `_call_plain` (line 435) `def _call_plain(node, tir)`
- `_rewrite_calls` (line 503) `def _rewrite_calls(node, counter, bindings, strict)` - *Bind every call to a function of the module, left to right.

A call under `and`/`or`/a conditional would be evaluated unconditionally,
so it is rejected instead of changing the meaning of the expression.*
- `_outcome_expr` (line 535) `def _outcome_expr(node, tir)`
- `_references` (line 545) `def _references(body)`
- `_stmts` (line 562) `def _stmts(body, tir, cont, owner, loops, bound, brk, cont_loop)`
- `_lean_string` (line 854) `def _lean_string(text)` - *Escape a Python string for a Lean string literal.*
- `_exception_message` (line 865) `def _exception_message(node)` - *Render the raised message: only a literal string survives the model.*
- `_has_early_exit` (line 872) `def _has_early_exit(body)` - *Return whether a statement list can leave its enclosing block.*
- `_handlers` (line 890) `def _handlers(handlers, tir, rest)` - *Emit the ordered `except` arms of a try statement.*
- `_returns` (line 916) `def _returns(body)` - *Every `return` value expression reachable in a statement list.*
- `_literal_falsy` (line 937) `def _literal_falsy(expr)` - *Whether a return expression is a literal Python-falsy constant.*
- `_exit_may_suppress` (line 945) `def _exit_may_suppress(tir, context)` - *Whether `__exit__` may return a truthy verdict.

Conservative: an unknown manager class, or any non-literal return,
counts as suppressing. Literal `False`/`None` returns never suppress.*
- `_try_writes` (line 962) `def _try_writes(body, writes)` - *Collect every name a try body may rebind, so the marker carries state.*
- `_loop_writes` (line 977) `def _loop_writes(body, writes)`
- `_unroll` (line 1003) `def _unroll(node)` - *The static iterations of a loop, or None when the bound is not literal.*
- `_function` (line 1021) `def _function(fn, tir)`
- `law_ident` (line 1032) `def law_ident(name)`
- `_law_def` (line 1036) `def _law_def(ident, kind, arity, expr, params, context)`
- `_proof_block` (line 1045) `def _proof_block(proof)`
- `emit_law` (line 1050) `def emit_law(law)` - *Emit `requires`/`ensures` definitions and the theorem statement.

The statement comes from the translator; the proof is the only text the
user supplies. A law without a proof is rejected, never emitted as
`sorry`.*
- `_call_dependencies` (line 1136) `def _call_dependencies(function)`
- `_order_functions` (line 1152) `def _order_functions(functions)` - *Order functions so callees come first (Lean needs them declared).*
- `emit_module` (line 1175) `def emit_module(tir)`
- `build` (line 311) `def build(index)`
- `walk` (line 548) `def walk(node)`

**Methods:**
- `__init__` (line 46) `def __init__(self, message, hint)`
- `to_json` (line 58) `def to_json(self)`

#### `__init__.py`
**Path:** `src/testme/grounding/__init__.py`

**Classes:**
- `GroundingReport` (line 18) `class GroundingReport`
- `LeanEvaluator` (line 170) `class LeanEvaluator`

**Functions:**
- `capture` (line 39) `def capture(fn, value)`
- `differential` (line 46) `def differential(left, right, inputs)`
- `_int_lists` (line 62) `def _int_lists(rng, n)`
- `_len_values` (line 70) `def _len_values(rng, n)`
- `_ints` (line 82) `def _ints(rng, n)`
- `_scalars` (line 89) `def _scalars(rng, n)`
- `_char` (line 128) `def _char(c)`
- `_encode` (line 138) `def _encode(value)`
- `_eval_source` (line 159) `def _eval_source(lean, inputs)`
- `ground_builtin` (line 214) `def ground_builtin(builtin)`

**Methods:**
- `to_json` (line 27) `def to_json(self)`
- `__call__` (line 174) `def __call__(self, inputs)`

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

#### `resolve.py`
**Path:** `src/testme/resolve.py`
**File Doc:** *Resolve imported names in a law's closure to their module source.  A law lives in a test file but names the function under test through an import. The translator rejects every module-level import except testme, so the closure must carry the imported function's source instead of the import statement. Resolution is a pure path search (the module is never imported), which keeps it deterministic and free of side effects.*

**Classes:**
- `ImportedName` (line 22) `class ImportedName` - *One name bound by a module-level import.

Attributes:
    local: Name bound in the importing module.
    module: Absolute dotted module the name comes from.
    attribute: Original name inside that module (empty for module imports).*
- `_ModuleState` (line 193) `class _ModuleState` - *Parsed view of one module used by the cross-module closure.*

**Functions:**
- `_package_parts` (line 36) `def _package_parts(origin)` - *Return the dotted package parts of `origin`'s directory, outermost first.*
- `absolute_module` (line 46) `def absolute_module(module, level, origin)` - *Resolve a possibly relative import to an absolute dotted module.

Args:
    module: The `module` part of the import statement, if any.
    level: Relative level (0 for absolute imports).
    origin: File containing the import.

Returns:
    The absolute dotted module, or None when a relative import climbs
    above the package root.*
- `import_table` (line 69) `def import_table(tree, origin)` - *Map every module-level import binding to where it comes from.

Args:
    tree: Parsed importing module.
    origin: File the tree was parsed from.

Returns:
    Binding name to :class:`ImportedName`; star imports are ignored.*
- `search_roots` (line 97) `def search_roots(origin)` - *Return the directories searched for modules, in deterministic order.

Args:
    origin: File containing the import.

Returns:
    The file's directory, its ancestors, then `sys.path` entries.*
- `_external_roots` (line 118) `def _external_roots()` - *Directories holding the interpreter's own modules (stdlib, site).*
- `is_project_module` (line 130) `def is_project_module(path)` - *Whether `path` belongs to the project instead of the interpreter.

The closure only follows project modules: pulling stdlib internals
(pathlib, dataclasses) would translate the whole standard library.

Args:
    path: Candidate module file.

Returns:
    True when the file is outside the interpreter's own directories.*
- `find_module` (line 148) `def find_module(dotted, origin)` - *Locate the file of a dotted module without importing it.

Args:
    dotted: Absolute dotted module name.
    origin: File containing the import.

Returns:
    The module file, or None when no search root holds it.*
- `_definitions` (line 169) `def _definitions(tree)`
- `_closure_order` (line 173) `def _closure_order(name, table)` - *Return `name` and its same-module callees, callees before callers.*
- `_module_state` (line 203) `def _module_state(path)`
- `closure_sources` (line 232) `def closure_sources(origin, seeds)` - *Resolve `seeds` (names bound in `origin`) across modules, verbatim.

Follows the import graph: a name imported from another project module
pulls in that module's function (with its own same-module callees,
constants and imports, recursively), so a law can pin a function whose
logic is spread over several files. Modules are parsed, never imported,
so resolution stays deterministic and side-effect free.

Args:
    origin: File that binds the seed names (usually a test file).
    seeds: Names to resolve, e.g. the functions a law calls.

Returns:
    Source chunks in dependency order (definitions before uses), or
    None when a seed resolves to nothing.*
- `function_source` (line 365) `def function_source(path, name)` - *Return the verbatim source of `name` and its same-module closure.

Args:
    path: Module file to read.
    name: Top-level function to extract.

Returns:
    Source chunks in callee-first order, or None when the module does
    not define the function.*
- `visit` (line 178) `def visit(current)`
- `state` (line 253) `def state(path)`
- `chunk` (line 258) `def chunk(path, node, current)`
- `loaded` (line 261) `def loaded(node)` - *Loaded names with annotation subtrees skipped: a type annotation
has no runtime effect, so it must not drag a class into the closure.*
- `visit_import` (line 295) `def visit_import(module_path, local)`
- `local_imports` (line 307) `def local_imports(node, module_path)` - *Imports declared inside a function body, resolved absolute.*
- `visit_dependency` (line 323) `def visit_dependency(module_path, dependency, locals_table)`
- `visit` (line 337) `def visit(module_path, name)`
- `walk` (line 266) `def walk(current)`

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

**Classes:**
- `_Unsupported` (line 28) `class _Unsupported(Exception)` - *A construct outside the modeled subset; reported as a TM1004 diagnostic.*
- `_HoistFirstListComp` (line 804) `class _HoistFirstListComp(NodeTransformer)` - *Hoist the first list comprehension of one statement into statements.

Descends into expressions only: nested statement bodies are handled by
the caller so generated loops land in the right block.*
- `_InjectDefaults` (line 893) `class _InjectDefaults(NodeTransformer)` - *Complete calls that omit trailing positional arguments.*
- `_Rename` (line 792) `class _Rename(NodeTransformer)`

**Functions:**
- `_location` (line 172) `def _location(filename, node)`
- `_diagnostic` (line 180) `def _diagnostic(filename, node, code, message, hint)`
- `_dedupe` (line 184) `def _dedupe(diagnostics)`
- `_is_law_decorator` (line 195) `def _is_law_decorator(node)`
- `_check_function` (line 203) `def _check_function(node, defined, filename, methods)`
- `_check_local_imports` (line 303) `def _check_local_imports(node, filename, defined)` - *Reject a local import whose names are used and not defined here.

An unused local import has no effect on the pure semantics, so it is
dropped. So is an import of a name the translation already defines (the
closure carries that function's source under the same name): the alias
is the identity. Anything else would need the imported module in the
model and is rejected.*
- `_check_local_mutation` (line 349) `def _check_local_mutation(node, filename)` - *Reject mutation that would escape the local rebinding rewrite.

`xs.append(v)` compiles to `xs = xs + [v]` and `xs[i] = v` to
`xs = setItem xs i v`, which are only sound while no other name aliases
the container and it is not being iterated at the time.*
- `_check_call` (line 409) `def _check_call(node, defined, local_names, filename, methods)`
- `_expr` (line 459) `def _expr(node)`
- `_statement` (line 610) `def _statement(node)`
- `_handler` (line 760) `def _handler(node)` - *Lower one `except` clause to its matched exception types and body.*
- `_rename_loads` (line 789) `def _rename_loads(node, old, new)` - *Rename `old` loads to `new`, without entering nested comprehensions.*
- `_hoist_comprehensions` (line 862) `def _hoist_comprehensions(statements, counter)` - *Rewrite list comprehensions into prelude loops plus an accumulator.*
- `_is_static_default` (line 882) `def _is_static_default(node)` - *Return whether a default value is a pure literal expression.*
- `_function` (line 920) `def _function(node)`
- `_rewrite_builtins` (line 935) `def _rewrite_builtins(node, names)`
- `translate_expression` (line 957) `def translate_expression(source)` - *Parse one Python expression into TIR, or reject it with diagnostics.

`defined` names the callables of the enclosing module and `variables` the
bound parameters, so an unknown callable is rejected instead of emitted as
a free Lean identifier.*
- `_pairs` (line 1000) `def _pairs(node)`
- `_argument_names` (line 1006) `def _argument_names(function)`
- `_stored_names` (line 1011) `def _stored_names(node)`
- `_hoist_nested_functions` (line 1019) `def _hoist_nested_functions(root, filename, taken)` - *Hoist nested `def`s to top-level functions when they capture nothing.

A nested function declared directly in a body is renamed to
`<parent>__<name>` and translated as its own function. It may call itself,
its siblings and module functions, but it may not read a local of an
enclosing function: the model has no closures.

Args:
    root: Top-level function to process (mutated in place).
    filename: File name reported in diagnostics.
    taken: Names already defined at module level.

Returns:
    The hoisted functions and the diagnostics that reject the shape.*
- `translate_source` (line 1179) `def translate_source(source, module, filename)`
- `visit` (line 1041) `def visit(parent, prefix, ancestors)`

**Methods:**
- `__init__` (line 811) `def __init__(self, counter)`
- `visit_If` (line 815) `def visit_If(self, node)`
- `visit_For` (line 818) `def visit_For(self, node)`
- `visit_While` (line 821) `def visit_While(self, node)`
- `visit_ListComp` (line 824) `def visit_ListComp(self, node)`
- `__init__` (line 896) `def __init__(self, defaults, arity)`
- `visit_Call` (line 900) `def visit_Call(self, node)`
- `visit_Name` (line 793) `def visit_Name(self, name)`
- `visit_ListComp` (line 798) `def visit_ListComp(self, comp)`

#### `test_api.py`
**Path:** `tests/test_api.py`

**Functions:**
- `test_translate_pure_function` (line 5) `def test_translate_pure_function()`
- `test_translate_from_path` (line 14) `def test_translate_from_path(tmp_path)`
- `test_reject_impure_builtin` (line 22) `def test_reject_impure_builtin()`
- `test_reject_foreign_import` (line 29) `def test_reject_foreign_import()`
- `test_reject_nested_item_mutation` (line 35) `def test_reject_nested_item_mutation()`
- `test_class_with_only_pass_translates` (line 41) `def test_class_with_only_pass_translates()`
- `test_class_level_names_translate` (line 47) `def test_class_level_names_translate()`
- `test_reject_syntax_error` (line 55) `def test_reject_syntax_error()`
- `test_reject_unknown_callable` (line 61) `def test_reject_unknown_callable()`
- `test_verify_accepts_source_text` (line 67) `def test_verify_accepts_source_text()`
- `test_verify_is_structured_and_deterministic` (line 74) `def test_verify_is_structured_and_deterministic()`
- `test_receipt_shape_matches_schema_contract` (line 85) `def test_receipt_shape_matches_schema_contract()`
- `test_verify_reports_missing_proof` (line 101) `def test_verify_reports_missing_proof()`
- `test_check_axioms` (line 106) `def test_check_axioms()`
- `test_cache_stats` (line 111) `def test_cache_stats(tmp_path, monkeypatch)`
- `test_help_topics` (line 120) `def test_help_topics()`
- `test_verify_rejects_vacuous_requires` (line 126) `def test_verify_rejects_vacuous_requires()`
- `test_translate_list_comprehension_hoists_to_a_loop` (line 131) `def test_translate_list_comprehension_hoists_to_a_loop()`
- `test_translate_list_comprehension_with_a_filter` (line 139) `def test_translate_list_comprehension_with_a_filter()`
- `test_comprehension_target_does_not_leak` (line 144) `def test_comprehension_target_does_not_leak()`
- `test_multi_generator_comprehension_translates` (line 151) `def test_multi_generator_comprehension_translates()`
- `test_translate_fills_default_arguments` (line 159) `def test_translate_fills_default_arguments()`
- `test_explicit_argument_wins_over_the_default` (line 169) `def test_explicit_argument_wins_over_the_default()`
- `test_reject_non_literal_default` (line 175) `def test_reject_non_literal_default()`
- `test_reject_keyword_only_default` (line 181) `def test_reject_keyword_only_default()`
- `test_translate_fstring_concatenates_parts` (line 187) `def test_translate_fstring_concatenates_parts()`
- `test_reject_fstring_format_spec` (line 201) `def test_reject_fstring_format_spec()`
- `test_reject_fstring_conversion` (line 207) `def test_reject_fstring_conversion()`
- `test_local_import_unused_is_dropped` (line 213) `def test_local_import_unused_is_dropped()`
- `test_local_import_used_is_rejected` (line 218) `def test_local_import_used_is_rejected()`
- `test_translate_generator_expression_materializes` (line 224) `def test_translate_generator_expression_materializes()`
- `test_translate_item_assignment` (line 231) `def test_translate_item_assignment()`
- `test_attribute_assignment_translates` (line 242) `def test_attribute_assignment_translates()`
- `test_reject_item_mutation_of_an_aliased_container` (line 253) `def test_reject_item_mutation_of_an_aliased_container()`
- `test_hoist_nested_function` (line 259) `def test_hoist_nested_function()`
- `test_nested_function_capture_is_lifted` (line 273) `def test_nested_function_capture_is_lifted()`
- `test_nested_function_capture_of_reassigned_local_translates` (line 282) `def test_nested_function_capture_of_reassigned_local_translates()`
- `test_reject_conditional_nested_function` (line 289) `def test_reject_conditional_nested_function()`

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
- `test_emit_floats` (line 92) `def test_emit_floats()`
- `test_emit_accepts_loops_with_returns` (line 99) `def test_emit_accepts_loops_with_returns()`
- `test_prefix_separates_the_two_sides` (line 106) `def test_prefix_separates_the_two_sides()`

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

#### `test_comprehensions.py`
**Path:** `tests/test_comprehensions.py`
**File Doc:** *Comprehension expressions over the modeled values, checked by the kernel.*

**Functions:**
- `test_multi_generator_list_comp_verifies` (line 20) `def test_multi_generator_list_comp_verifies()`
- `test_dict_comp_verifies` (line 28) `def test_dict_comp_verifies()`
- `test_set_comp_verifies` (line 36) `def test_set_comp_verifies()`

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

#### `test_exceptions.py`
**Path:** `tests/test_exceptions.py`
**File Doc:** *try/except/raise lowering and its kernel semantics.*

**Functions:**
- `test_translate_try_except_records_handlers` (line 31) `def test_translate_try_except_records_handlers()`
- `test_translate_bare_except_is_a_catch_all` (line 41) `def test_translate_bare_except_is_a_catch_all()`
- `test_translate_except_tuple_and_binding` (line 49) `def test_translate_except_tuple_and_binding()`
- `test_reject_try_finally` (line 59) `def test_reject_try_finally()`
- `test_reject_unmodeled_exception_type` (line 65) `def test_reject_unmodeled_exception_type()`
- `test_raised_exception_is_caught_with_state` (line 73) `def test_raised_exception_is_caught_with_state()`
- `test_normal_path_keeps_body_rebindings` (line 85) `def test_normal_path_keeps_body_rebindings()`

#### `test_floats.py`
**Path:** `tests/test_floats.py`
**File Doc:** *binary64 floats as canonical dyadics with explicit rounding, kernel checked.*

**Functions:**
- `_verify` (line 19) `def _verify(name, ensures, proof)`
- `test_translate_float_constant` (line 25) `def test_translate_float_constant()`
- `test_exact_sum` (line 36) `def test_exact_sum()`
- `test_classic_rounding` (line 41) `def test_classic_rounding()` - *`0.1 + 0.2` is the rounded sum, not the decimal 0.3.*
- `test_addition_is_not_associative_left` (line 47) `def test_addition_is_not_associative_left()` - *Witness: `(2^53 + 1) - 2^53` rounds to 0.*
- `test_addition_is_not_associative_right` (line 53) `def test_addition_is_not_associative_right()` - *The other grouping of the same witness gives 1.*
- `test_ties_to_even` (line 59) `def test_ties_to_even()` - *Halfway between 1.0 and the next float rounds to the even significand.*
- `test_mixed_int_float` (line 65) `def test_mixed_int_float()`
- `test_overflow_saturates_to_infinity` (line 70) `def test_overflow_saturates_to_infinity()`
- `test_subnormal_product_is_exact` (line 75) `def test_subnormal_product_is_exact()`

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

#### `test_items.py`
**Path:** `tests/test_items.py`
**File Doc:** *Item read/assignment over the modeled values, checked by the kernel.*

**Functions:**
- `test_list_item_update_verifies` (line 20) `def test_list_item_update_verifies()`
- `test_dict_item_update_verifies` (line 28) `def test_dict_item_update_verifies()`
- `test_tuple_membership_verifies` (line 37) `def test_tuple_membership_verifies()`
- `test_dict_membership_verifies` (line 46) `def test_dict_membership_verifies()`
- `test_module_constant_verifies` (line 55) `def test_module_constant_verifies()`
- `test_dict_get_with_default_verifies` (line 63) `def test_dict_get_with_default_verifies()`
- `test_dict_get_without_default_verifies` (line 72) `def test_dict_get_without_default_verifies()`
- `test_tuple_unpacking_from_call_verifies` (line 80) `def test_tuple_unpacking_from_call_verifies()`
- `test_tuple_unpacking_from_list_verifies` (line 88) `def test_tuple_unpacking_from_list_verifies()`
- `test_tuple_swap_verifies` (line 96) `def test_tuple_swap_verifies()`

#### `test_json.py`
**Path:** `tests/test_json.py`
**File Doc:** *json.dumps over modeled values and print discarding, kernel checked.*

**Functions:**
- `test_print_is_discarded` (line 36) `def test_print_is_discarded()`
- `test_reject_print_keywords` (line 48) `def test_reject_print_keywords()`
- `test_json_list_verifies` (line 55) `def test_json_list_verifies()`
- `test_json_dict_verifies` (line 64) `def test_json_dict_verifies()`
- `test_print_verifies` (line 78) `def test_print_verifies()`
- `test_json_loads_translates` (line 86) `def test_json_loads_translates()`
- `test_json_loads_emits` (line 93) `def test_json_loads_emits()`
- `test_reject_loads_kwargs` (line 101) `def test_reject_loads_kwargs()`
- `test_json_loads_list_verifies` (line 109) `def test_json_loads_list_verifies()`
- `test_json_loads_dict_duplicate_keys_verifies` (line 118) `def test_json_loads_dict_duplicate_keys_verifies()`
- `test_json_dumps_float_verifies` (line 132) `def test_json_dumps_float_verifies()`
- `test_json_loads_float_roundtrip_verifies` (line 141) `def test_json_loads_float_roundtrip_verifies()`
- `test_json_roundtrip_list_verifies` (line 155) `def test_json_roundtrip_list_verifies()`
- `test_json_roundtrip_str_verifies` (line 169) `def test_json_roundtrip_str_verifies()`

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
- `emit` (line 19) `def emit(source)`
- `test_for_over_a_list_literal_unrolls` (line 25) `def test_for_over_a_list_literal_unrolls()`
- `test_for_over_a_tuple_literal_unrolls` (line 31) `def test_for_over_a_tuple_literal_unrolls()`
- `test_for_over_range_unrolls` (line 37) `def test_for_over_range_unrolls()`
- `test_for_over_a_dynamic_iterable_recurses_structurally` (line 43) `def test_for_over_a_dynamic_iterable_recurses_structurally()`
- `test_return_inside_a_loop_body_emits` (line 50) `def test_return_inside_a_loop_body_emits()`
- `test_nested_loops_are_rejected` (line 55) `def test_nested_loops_are_rejected()`
- `test_range_over_the_unroll_cap_is_rejected` (line 61) `def test_range_over_the_unroll_cap_is_rejected()`
- `test_for_else_is_rejected` (line 67) `def test_for_else_is_rejected()`
- `test_while_emits_a_fuel_recursor` (line 75) `def test_while_emits_a_fuel_recursor()`
- `test_while_state_must_be_bound_before_the_loop` (line 83) `def test_while_state_must_be_bound_before_the_loop()`
- `test_while_else_is_rejected` (line 89) `def test_while_else_is_rejected()`
- `test_break_exits_the_while_with_its_state` (line 96) `def test_break_exits_the_while_with_its_state()`
- `test_continue_reenters_the_while_test` (line 102) `def test_continue_reenters_the_while_test()`
- `test_break_exits_the_for_with_its_state` (line 108) `def test_break_exits_the_for_with_its_state()`
- `test_break_in_an_unrolled_loop_skips_later_iterations` (line 114) `def test_break_in_an_unrolled_loop_skips_later_iterations()`
- `test_append_is_a_local_rebinding` (line 119) `def test_append_is_a_local_rebinding()`
- `test_append_on_an_aliased_list_is_rejected` (line 131) `def test_append_on_an_aliased_list_is_rejected()`
- `test_append_while_iterating_the_same_list_is_rejected` (line 137) `def test_append_while_iterating_the_same_list_is_rejected()`
- `test_append_in_an_expression_is_rejected` (line 143) `def test_append_in_an_expression_is_rejected()`
- `test_append_break_and_continue_verify_with_the_kernel` (line 150) `def test_append_break_and_continue_verify_with_the_kernel()`
- `test_list_comprehension_verifies_with_the_kernel` (line 172) `def test_list_comprehension_verifies_with_the_kernel()`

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

#### `test_nested.py`
**Path:** `tests/test_nested.py`
**File Doc:** *Nested functions (hoisted, no capture), checked by the kernel.*

**Functions:**
- `test_nested_function_verifies` (line 31) `def test_nested_function_verifies()`
- `test_forward_call_orders_definitions` (line 38) `def test_forward_call_orders_definitions()`

#### `test_objects.py`
**Path:** `tests/test_objects.py`
**File Doc:** *Classes, attributes, Path and with over the modeled values, kernel checked.*

**Functions:**
- `test_class_translates_to_method_functions` (line 98) `def test_class_translates_to_method_functions()`
- `test_constructor_and_method_dispatch_emit` (line 123) `def test_constructor_and_method_dispatch_emit()`
- `test_attribute_mutation_in_method_rebinds_locally` (line 146) `def test_attribute_mutation_in_method_rebinds_locally()`
- `test_attribute_read_translates` (line 162) `def test_attribute_read_translates()`
- `test_path_call_and_division_translate` (line 170) `def test_path_call_and_division_translate()`
- `test_with_translates` (line 177) `def test_with_translates()`
- `test_object_laws_verify` (line 199) `def test_object_laws_verify()`
- `test_property_static_and_class_methods_verify` (line 218) `def test_property_static_and_class_methods_verify()`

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

#### `test_resolve.py`
**Path:** `tests/test_resolve.py`
**File Doc:** *Import resolution and diagnostic robustness of the law closure.*

**Functions:**
- `_write` (line 20) `def _write(path, text)`
- `test_import_table_maps_from_import` (line 26) `def test_import_table_maps_from_import(tmp_path)`
- `test_import_table_resolves_relative_imports` (line 34) `def test_import_table_resolves_relative_imports(tmp_path)`
- `test_relative_import_above_root_is_ignored` (line 44) `def test_relative_import_above_root_is_ignored(tmp_path)`
- `test_find_module_prefers_origin_tree` (line 50) `def test_find_module_prefers_origin_tree(tmp_path)`
- `test_find_module_supports_packages` (line 56) `def test_find_module_supports_packages(tmp_path)`
- `test_find_module_missing` (line 62) `def test_find_module_missing(tmp_path)`
- `test_function_source_includes_closure_callees_first` (line 67) `def test_function_source_includes_closure_callees_first(tmp_path)`
- `test_function_source_missing_name` (line 78) `def test_function_source_missing_name(tmp_path)`
- `test_function_source_unparsable_module` (line 83) `def test_function_source_unparsable_module(tmp_path)`
- `test_translate_unsupported_operator_is_a_diagnostic` (line 88) `def test_translate_unsupported_operator_is_a_diagnostic()`
- `test_translate_unsupported_loop_target_is_a_diagnostic` (line 95) `def test_translate_unsupported_loop_target_is_a_diagnostic()`
- `test_verify_resolves_an_imported_function` (line 103) `def test_verify_resolves_an_imported_function(tmp_path)`
- `test_verify_reports_an_unresolved_import` (line 119) `def test_verify_reports_an_unresolved_import(tmp_path)`
- `test_closure_skips_annotation_only_references` (line 130) `def test_closure_skips_annotation_only_references(tmp_path)`
- `test_closure_skips_isinstance_class_argument` (line 142) `def test_closure_skips_isinstance_class_argument(tmp_path)`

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

#### `test_strings.py`
**Path:** `tests/test_strings.py`
**File Doc:** *String builtins: `str()` grounding and f-string laws through the kernel.*

**Functions:**
- `test_fstring_law_verifies_for_an_int` (line 18) `def test_fstring_law_verifies_for_an_int()`
- `test_fstring_law_verifies_for_a_string` (line 26) `def test_fstring_law_verifies_for_a_string()`
- `test_str_strip_lower_chain_verifies` (line 34) `def test_str_strip_lower_chain_verifies()`
- `test_str_startswith_verifies` (line 42) `def test_str_startswith_verifies()`
- `test_str_upper_endswith_verifies` (line 51) `def test_str_upper_endswith_verifies()`
