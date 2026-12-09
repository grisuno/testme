# `src.testme.determinism`

> Source: [src/testme/determinism.py:1](../../src/testme/determinism.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`nfc`](#nfc), [`canonical_json`](#canonical_json), [`canonical_bytes`](#canonical_bytes), [`sha256_text`](#sha256_text), [`sha256_file`](#sha256_file), [`hash_map`](#hash_map), [`cache_key`](#cache_key), [`relative_path`](#relative_path), [`platform_fingerprint`](#platform_fingerprint)
- **Constants:** [`RECEIPT_SCHEMA`](#receipt_schema)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_determinism_py__canonical_bytes(["canonical_bytes"])
    n_src_testme_determinism_py__canonical_json(["canonical_json"])
    n_src_testme_determinism_py__hash_map(["hash_map"])
    n_src_testme_determinism_py__sha256_text(["sha256_text"])
    n_src_testme_determinism_py__cache_key(["cache_key"])
    n_src_testme_determinism_py__platform_fingerprint(["platform_fingerprint"])
    n_src_testme_determinism_py__canonical_bytes --> n_src_testme_determinism_py__canonical_json
    n_src_testme_determinism_py__hash_map --> n_src_testme_determinism_py__canonical_json
    n_src_testme_determinism_py__hash_map --> n_src_testme_determinism_py__sha256_text
    n_src_testme_determinism_py__cache_key --> n_src_testme_determinism_py__canonical_json
    n_src_testme_determinism_py__cache_key --> n_src_testme_determinism_py__sha256_text
    n_src_testme_determinism_py__platform_fingerprint --> n_src_testme_determinism_py__canonical_json
    n_src_testme_determinism_py__platform_fingerprint --> n_src_testme_determinism_py__sha256_text
```

## Functions

<a id="nfc"></a>

### `nfc`

`function` | [src/testme/determinism.py:13](../../src/testme/determinism.py#L13)

```python
def nfc(text: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `str`

---

<a id="canonical_json"></a>

### `canonical_json`

`function` | [src/testme/determinism.py:27](../../src/testme/determinism.py#L27)

```python
def canonical_json(value: Any) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |

**Returns:** `str`

*Called by:* [`cache_key`](#cache_key), [`canonical_bytes`](#canonical_bytes), [`hash_map`](#hash_map), [`platform_fingerprint`](#platform_fingerprint), [`build_server`](src.testme.mcp.server.py.md#build_server)

---

<a id="canonical_bytes"></a>

### `canonical_bytes`

`function` | [src/testme/determinism.py:37](../../src/testme/determinism.py#L37)

```python
def canonical_bytes(value: Any) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |

**Returns:** `bytes`

*Calls:* [`canonical_json`](#canonical_json)

---

<a id="sha256_text"></a>

### `sha256_text`

`function` | [src/testme/determinism.py:41](../../src/testme/determinism.py#L41)

```python
def sha256_text(text: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `str`

*Called by:* [`cache_key`](#cache_key), [`hash_map`](#hash_map), [`platform_fingerprint`](#platform_fingerprint)

---

<a id="sha256_file"></a>

### `sha256_file`

`function` | [src/testme/determinism.py:45](../../src/testme/determinism.py#L45)

```python
def sha256_file(path: str | Path) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `str \| Path` |  |  |

**Returns:** `str`

---

<a id="hash_map"></a>

### `hash_map`

`function` | [src/testme/determinism.py:53](../../src/testme/determinism.py#L53)

```python
def hash_map(items: dict[str, str]) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `items` | `dict[str, str]` |  |  |

**Returns:** `str`

*Calls:* [`canonical_json`](#canonical_json), [`sha256_text`](#sha256_text)

---

<a id="cache_key"></a>

### `cache_key`

`function` | [src/testme/determinism.py:57](../../src/testme/determinism.py#L57)

```python
def cache_key(*, sources: dict[str, str], law: dict[str, Any], proof: str | None, lean_version: str, python_version: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `sources` | `dict[str, str]` |  |  |
| `law` | `dict[str, Any]` |  |  |
| `proof` | `str \| None` |  |  |
| `lean_version` | `str` |  |  |
| `python_version` | `str` |  |  |

**Returns:** `str`

*Calls:* [`canonical_json`](#canonical_json), [`sha256_text`](#sha256_text)

---

<a id="relative_path"></a>

### `relative_path`

`function` | [src/testme/determinism.py:79](../../src/testme/determinism.py#L79)

```python
def relative_path(path: str | Path, root: str | Path | None = None) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `str \| Path` |  |  |
| `root` | `str \| Path \| None` | `None` |  |

**Returns:** `str`

---

<a id="platform_fingerprint"></a>

### `platform_fingerprint`

`function` | [src/testme/determinism.py:88](../../src/testme/determinism.py#L88)

```python
def platform_fingerprint() -> str
```

**Returns:** `str`

*Calls:* [`canonical_json`](#canonical_json), [`sha256_text`](#sha256_text)

---

## Constants

<a id="receipt_schema"></a>

### `RECEIPT_SCHEMA`

`constant` | [src/testme/determinism.py:10](../../src/testme/determinism.py#L10)

```python
RECEIPT_SCHEMA = 'testme.receipt/v1'
```

---
