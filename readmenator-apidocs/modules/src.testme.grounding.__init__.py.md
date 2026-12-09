# `src.testme.grounding`

> Source: [src/testme/grounding/__init__.py:1](../../src/testme/grounding/__init__.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Classes:** [`GroundingReport`](#groundingreport)
- **Functions:** [`capture`](#capture), [`differential`](#differential), [`ground_builtin`](#ground_builtin)
- **Constants:** [`LEAN_EVALUATORS`](#lean_evaluators), [`GENERATORS`](#generators)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_grounding___init___py__differential(["differential"])
    n_src_testme_grounding___init___py__capture(["capture"])
    n_src_testme_grounding___init___py__ground_builtin(["ground_builtin"])
    n_src_testme_grounding___init___py__GroundingReport(["GroundingReport"])
    n_src_testme_api_py__Diagnostic["api.Diagnostic"]
    n_src_testme_grounding___init___py__differential --> n_src_testme_grounding___init___py__capture
    n_src_testme_grounding___init___py__ground_builtin --> n_src_testme_grounding___init___py__GroundingReport
    n_src_testme_grounding___init___py__ground_builtin --> n_src_testme_grounding___init___py__differential
    n_src_testme_grounding___init___py__ground_builtin -.-> n_src_testme_api_py__Diagnostic
```

## Classes

<a id="groundingreport"></a>

### `GroundingReport`

`class` `dataclass` | [src/testme/grounding/__init__.py:14](../../src/testme/grounding/__init__.py#L14)

Decorators: `@dataclass(frozen=True)`

```python
class GroundingReport
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ok`](#groundingreport-ok) | `bool` |  |  |
| [`builtin`](#groundingreport-builtin) | `str` |  |  |
| [`status`](#groundingreport-status) | `str` |  |  |
| [`checked`](#groundingreport-checked) | `int` |  |  |
| [`seed`](#groundingreport-seed) | `int` |  |  |
| [`divergences`](#groundingreport-divergences) | `tuple[dict[str, Any], ...]` |  |  |
| [`diagnostics`](#groundingreport-diagnostics) | `tuple[Diagnostic, ...]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#groundingreport-to_json) | method |  |

<a id="groundingreport-to_json"></a>

#### `GroundingReport.to_json`

`method` | [src/testme/grounding/__init__.py:23](../../src/testme/grounding/__init__.py#L23)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

## Functions

<a id="capture"></a>

### `capture`

`function` | [src/testme/grounding/__init__.py:35](../../src/testme/grounding/__init__.py#L35)

```python
def capture(fn: Callable[[Any], Any], value: Any) -> dict[str, Any]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fn` | `Callable[[Any], Any]` |  |  |
| `value` | `Any` |  |  |

**Returns:** `dict[str, Any]`

*Called by:* [`differential`](#differential)

---

<a id="differential"></a>

### `differential`

`function` | [src/testme/grounding/__init__.py:42](../../src/testme/grounding/__init__.py#L42)

```python
def differential(left: Callable[[Any], Any], right: Callable[[Any], Any], inputs: Iterable[Any]) -> tuple[dict[str, Any], ...]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `left` | `Callable[[Any], Any]` |  |  |
| `right` | `Callable[[Any], Any]` |  |  |
| `inputs` | `Iterable[Any]` |  |  |

**Returns:** `tuple[dict[str, Any], ...]`

*Calls:* [`capture`](#capture)

*Called by:* [`ground_builtin`](#ground_builtin)

---

<a id="ground_builtin"></a>

### `ground_builtin`

`function` | [src/testme/grounding/__init__.py:78](../../src/testme/grounding/__init__.py#L78)

```python
def ground_builtin(builtin: str, *, n: int = 1000, seed: int = 0, lean_evaluator: Callable[[Any], Any] | None = None) -> GroundingReport
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `builtin` | `str` |  |  |
| `n` | `int` | `1000` |  |
| `seed` | `int` | `0` |  |
| `lean_evaluator` | `Callable[[Any], Any] \| None` | `None` |  |

**Returns:** `GroundingReport`

*Calls:* [`Diagnostic`](src.testme.api.py.md#diagnostic), [`GroundingReport`](#groundingreport), [`differential`](#differential)

*Called by:* [`ground`](src.testme.api.py.md#ground)

---

## Constants

<a id="lean_evaluators"></a>

### `LEAN_EVALUATORS`

`constant` | [src/testme/grounding/__init__.py:10](../../src/testme/grounding/__init__.py#L10)

```python
LEAN_EVALUATORS: dict[str, Callable[[Any], Any]] = {}
```

---

<a id="generators"></a>

### `GENERATORS`

`constant` | [src/testme/grounding/__init__.py:66](../../src/testme/grounding/__init__.py#L66)

```python
GENERATORS: dict[str, Callable[[random.Random, int], list[Any]]]
```

---
