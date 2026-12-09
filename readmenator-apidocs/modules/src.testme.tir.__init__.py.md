# `src.testme.tir`

> Source: [src/testme/tir/__init__.py:1](../../src/testme/tir/__init__.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`translate_source`](#translate_source)
- **Constants:** [`IGNORED_IMPORT_ROOTS`](#ignored_import_roots), [`PURE_BUILTINS`](#pure_builtins), [`PURE_METHODS`](#pure_methods), [`FORBIDDEN_CALLS`](#forbidden_calls), [`FORBIDDEN_NODES`](#forbidden_nodes)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_tir___init___py__translate_source(["translate_source"])
    n_src_testme_api_py__Diagnostic["api.Diagnostic"]
    n_src_testme_api_py__Location["api.Location"]
    n_src_testme_api_py__TranslationResult["api.TranslationResult"]
    n_src_testme_tir___init___py__translate_source -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_tir___init___py__translate_source -.-> n_src_testme_api_py__Location
    n_src_testme_tir___init___py__translate_source -.-> n_src_testme_api_py__TranslationResult
```

## Functions

<a id="translate_source"></a>

### `translate_source`

`function` | [src/testme/tir/__init__.py:415](../../src/testme/tir/__init__.py#L415)

```python
def translate_source(source: str, module: str = '<string>', filename: str | None = None) -> TranslationResult
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `source` | `str` |  |  |
| `module` | `str` | `'<string>'` |  |
| `filename` | `str \| None` | `None` |  |

**Returns:** `TranslationResult`

*Calls:* [`Diagnostic`](src.testme.api.py.md#diagnostic), [`Location`](src.testme.api.py.md#location), [`TranslationResult`](src.testme.api.py.md#translationresult)

*Called by:* [`translate`](src.testme.api.py.md#translate)

---

## Constants

<a id="ignored_import_roots"></a>

### `IGNORED_IMPORT_ROOTS`

`constant` | [src/testme/tir/__init__.py:8](../../src/testme/tir/__init__.py#L8)

```python
IGNORED_IMPORT_ROOTS = frozenset({'testme'})
```

---

<a id="pure_builtins"></a>

### `PURE_BUILTINS`

`constant` | [src/testme/tir/__init__.py:10](../../src/testme/tir/__init__.py#L10)

```python
PURE_BUILTINS
```

---

<a id="pure_methods"></a>

### `PURE_METHODS`

`constant` | [src/testme/tir/__init__.py:41](../../src/testme/tir/__init__.py#L41)

```python
PURE_METHODS
```

---

<a id="forbidden_calls"></a>

### `FORBIDDEN_CALLS`

`constant` | [src/testme/tir/__init__.py:61](../../src/testme/tir/__init__.py#L61)

```python
FORBIDDEN_CALLS
```

---

<a id="forbidden_nodes"></a>

### `FORBIDDEN_NODES`

`constant` | [src/testme/tir/__init__.py:86](../../src/testme/tir/__init__.py#L86)

```python
FORBIDDEN_NODES: tuple[tuple[type[ast.AST], str, str], ...]
```

---
