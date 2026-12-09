# `src.testme.emit`

> Source: [src/testme/emit/__init__.py:1](../../src/testme/emit/__init__.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Classes:** [`EmitResult`](#emitresult)
- **Functions:** [`emit_module`](#emit_module)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_emit___init___py__emit_module(["emit_module"])
    n_src_testme_emit___init___py__EmitResult(["EmitResult"])
    n_src_testme_api_py__Diagnostic["api.Diagnostic"]
    n_src_testme_emit___init___py__emit_module --> n_src_testme_emit___init___py__EmitResult
    n_src_testme_emit___init___py__emit_module -.-> n_src_testme_api_py__Diagnostic
```

## Classes

<a id="emitresult"></a>

### `EmitResult`

`class` `dataclass` | [src/testme/emit/__init__.py:10](../../src/testme/emit/__init__.py#L10)

Decorators: `@dataclass(frozen=True)`

```python
class EmitResult
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ok`](#emitresult-ok) | `bool` |  |  |
| [`lean`](#emitresult-lean) | `str \| None` |  |  |
| [`diagnostics`](#emitresult-diagnostics) | `tuple[Diagnostic, ...]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#emitresult-to_json) | method |  |

<a id="emitresult-to_json"></a>

#### `EmitResult.to_json`

`method` | [src/testme/emit/__init__.py:15](../../src/testme/emit/__init__.py#L15)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

## Functions

<a id="emit_module"></a>

### `emit_module`

`function` | [src/testme/emit/__init__.py:23](../../src/testme/emit/__init__.py#L23)

```python
def emit_module(tir: dict[str, Any]) -> EmitResult
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `tir` | `dict[str, Any]` |  |  |

**Returns:** `EmitResult`

*Calls:* [`Diagnostic`](src.testme.api.py.md#diagnostic), [`EmitResult`](#emitresult)

---
