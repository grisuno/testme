# `src.testme.mcp.server`

> Source: [src/testme/mcp/server.py:1](../../src/testme/mcp/server.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`build_server`](#build_server), [`main`](#main)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_mcp_server_py__main(["main"])
    n_src_testme_mcp_server_py__build_server(["build_server"])
    n_src_testme_determinism_py__canonical_json["determinism.canonical_json"]
    n_src_testme_sandbox_py__run_code["sandbox.run_code"]
    n_src_testme_mcp_server_py__main --> n_src_testme_mcp_server_py__build_server
    n_src_testme_mcp_server_py__build_server -.-> n_src_testme_determinism_py__canonical_json
    n_src_testme_mcp_server_py__build_server -.-> n_src_testme_sandbox_py__run_code
```

## Functions

<a id="build_server"></a>

### `build_server`

`function` | [src/testme/mcp/server.py:10](../../src/testme/mcp/server.py#L10)

```python
def build_server() -> Any
```

**Returns:** `Any`

*Calls:* [`canonical_json`](src.testme.determinism.py.md#canonical_json), [`run_code`](src.testme.sandbox.py.md#run_code)

*Called by:* [`main`](#main)

---

<a id="main"></a>

### `main`

`function` | [src/testme/mcp/server.py:35](../../src/testme/mcp/server.py#L35)

```python
def main() -> None
```

*Calls:* [`build_server`](#build_server)

---
