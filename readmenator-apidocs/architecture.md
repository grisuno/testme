# testme Architecture and Execution Flows

[Back to index](index.md)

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
