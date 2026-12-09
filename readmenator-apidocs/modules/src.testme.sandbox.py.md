# `src.testme.sandbox`

> Source: [src/testme/sandbox.py:1](../../src/testme/sandbox.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Classes:** [`RunResult`](#runresult)
- **Functions:** [`preflight`](#preflight), [`run_code`](#run_code)
- **Constants:** [`ALLOWED_MODULES`](#allowed_modules), [`ALLOWED_STDLIB`](#allowed_stdlib), [`FORBIDDEN_CALLS`](#forbidden_calls), [`FORBIDDEN_ATTRS`](#forbidden_attrs), [`RESULT_MARKER`](#result_marker), [`RUNNER`](#runner)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_sandbox_py__run_code(["run_code"])
    n_src_testme_sandbox_py__RunResult(["RunResult"])
    n_src_testme_sandbox_py__preflight(["preflight"])
    n_src_testme_api_py__Diagnostic["api.Diagnostic"]
    n_src_testme_api_py__Location["api.Location"]
    n_src_testme_sandbox_py__run_code --> n_src_testme_sandbox_py__RunResult
    n_src_testme_sandbox_py__run_code --> n_src_testme_sandbox_py__preflight
    n_src_testme_sandbox_py__preflight -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_sandbox_py__preflight -.-> n_src_testme_api_py__Location
```

## Classes

<a id="runresult"></a>

### `RunResult`

`class` `dataclass` | [src/testme/sandbox.py:80](../../src/testme/sandbox.py#L80)

Decorators: `@dataclass(frozen=True)`

```python
class RunResult
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ok`](#runresult-ok) | `bool` |  |  |
| [`status`](#runresult-status) | `str` |  |  |
| [`emitted`](#runresult-emitted) | `tuple[Any, ...]` |  |  |
| [`stdout`](#runresult-stdout) | `str` |  |  |
| [`stderr`](#runresult-stderr) | `str` |  |  |
| [`error`](#runresult-error) | `dict[str, Any] \| None` |  |  |
| [`exit_code`](#runresult-exit_code) | `int` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#runresult-to_json) | method |  |

<a id="runresult-to_json"></a>

#### `RunResult.to_json`

`method` | [src/testme/sandbox.py:89](../../src/testme/sandbox.py#L89)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

## Functions

<a id="preflight"></a>

### `preflight`

`function` | [src/testme/sandbox.py:101](../../src/testme/sandbox.py#L101)

```python
def preflight(code: str) -> list[Diagnostic]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `code` | `str` |  |  |

**Returns:** `list[Diagnostic]`

*Calls:* [`Diagnostic`](src.testme.api.py.md#diagnostic), [`Location`](src.testme.api.py.md#location)

*Called by:* [`run_code`](#run_code)

---

<a id="run_code"></a>

### `run_code`

`function` | [src/testme/sandbox.py:183](../../src/testme/sandbox.py#L183)

```python
def run_code(code: str, *, timeout_s: int = 10, memory_mb: int = 512, output_limit: int = 65536) -> RunResult
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `code` | `str` |  |  |
| `timeout_s` | `int` | `10` |  |
| `memory_mb` | `int` | `512` |  |
| `output_limit` | `int` | `65536` |  |

**Returns:** `RunResult`

*Calls:* [`RunResult`](#runresult), [`preflight`](#preflight)

*Called by:* [`build_server`](src.testme.mcp.server.py.md#build_server)

---

## Constants

<a id="allowed_modules"></a>

### `ALLOWED_MODULES`

`constant` | [src/testme/sandbox.py:17](../../src/testme/sandbox.py#L17)

```python
ALLOWED_MODULES = frozenset({'testme', 'testme.api'})
```

---

<a id="allowed_stdlib"></a>

### `ALLOWED_STDLIB`

`constant` | [src/testme/sandbox.py:18](../../src/testme/sandbox.py#L18)

```python
ALLOWED_STDLIB
```

---

<a id="forbidden_calls"></a>

### `FORBIDDEN_CALLS`

`constant` | [src/testme/sandbox.py:32](../../src/testme/sandbox.py#L32)

```python
FORBIDDEN_CALLS
```

---

<a id="forbidden_attrs"></a>

### `FORBIDDEN_ATTRS`

`constant` | [src/testme/sandbox.py:35](../../src/testme/sandbox.py#L35)

```python
FORBIDDEN_ATTRS
```

---

<a id="result_marker"></a>

### `RESULT_MARKER`

`constant` | [src/testme/sandbox.py:56](../../src/testme/sandbox.py#L56)

```python
RESULT_MARKER = '__TESTME_RESULT__'
```

---

<a id="runner"></a>

### `RUNNER`

`constant` | [src/testme/sandbox.py:58](../../src/testme/sandbox.py#L58)

```python
RUNNER
```

---
