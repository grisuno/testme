# `src.testme.law`

> Source: [src/testme/law.py:1](../../src/testme/law.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Classes:** [`Law`](#law)
- **Functions:** [`law`](#law)
- **Constants:** [`F`](#f), [`VERIFY_ENV`](#verify_env)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_law_py__law(["law"])
    n_src_testme_law_py__Law(["Law"])
    n_src_testme_api_py__verify["api.verify"]
    n_src_testme_law_py__law --> n_src_testme_law_py__Law
    n_src_testme_law_py__law -.-> n_src_testme_api_py__verify
```

## Classes

<a id="law"></a>

### `Law`

`class` `dataclass` | [src/testme/law.py:17](../../src/testme/law.py#L17)

Decorators: `@dataclass(frozen=True)`

```python
class Law
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`name`](#law-name) | `str` |  |  |
| [`requires`](#law-requires) | `str` |  |  |
| [`ensures`](#law-ensures) | `str` |  |  |
| [`proof`](#law-proof) | `str \| None` | `None` |  |
| [`params`](#law-params) | `tuple[str, ...]` | `()` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_api`](#law-to_api) | method |  |

<a id="law-to_api"></a>

#### `Law.to_api`

`method` | [src/testme/law.py:24](../../src/testme/law.py#L24)

```python
def to_api(self) -> api.Law
```

**Returns:** `api.Law`

---

## Functions

<a id="law"></a>

### `law`

`function` | [src/testme/law.py:33](../../src/testme/law.py#L33)

```python
def law(*, requires: str, ensures: str, proof: str | None = None) -> Callable[[F], F]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `requires` | `str` |  |  |
| `ensures` | `str` |  |  |
| `proof` | `str \| None` | `None` |  |

**Returns:** `Callable[[F], F]`

*Calls:* [`verify`](src.testme.api.py.md#verify), [`Law`](#law)

---

## Constants

<a id="f"></a>

### `F`

`constant` | [src/testme/law.py:11](../../src/testme/law.py#L11)

```python
F = TypeVar('F', bound=Callable[..., Any])
```

---

<a id="verify_env"></a>

### `VERIFY_ENV`

`constant` | [src/testme/law.py:13](../../src/testme/law.py#L13)

```python
VERIFY_ENV = 'TESTME_VERIFY'
```

---
