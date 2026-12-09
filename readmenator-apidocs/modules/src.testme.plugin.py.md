# `src.testme.plugin`

> Source: [src/testme/plugin.py:1](../../src/testme/plugin.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`pytest_addoption`](#pytest_addoption), [`pytest_configure`](#pytest_configure), [`pytest_unconfigure`](#pytest_unconfigure), [`pytest_collection_modifyitems`](#pytest_collection_modifyitems)
- **Constants:** [`VERIFY_ENV`](#verify_env)

## Functions

<a id="pytest_addoption"></a>

### `pytest_addoption`

`function` | [src/testme/plugin.py:10](../../src/testme/plugin.py#L10)

```python
def pytest_addoption(parser: pytest.Parser) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `parser` | `pytest.Parser` |  |  |

---

<a id="pytest_configure"></a>

### `pytest_configure`

`function` | [src/testme/plugin.py:26](../../src/testme/plugin.py#L26)

```python
def pytest_configure(config: pytest.Config) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `pytest.Config` |  |  |

---

<a id="pytest_unconfigure"></a>

### `pytest_unconfigure`

`function` | [src/testme/plugin.py:32](../../src/testme/plugin.py#L32)

```python
def pytest_unconfigure(config: pytest.Config) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `pytest.Config` |  |  |

---

<a id="pytest_collection_modifyitems"></a>

### `pytest_collection_modifyitems`

`function` | [src/testme/plugin.py:37](../../src/testme/plugin.py#L37)

```python
def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `pytest.Config` |  |  |
| `items` | `list[pytest.Item]` |  |  |

---

## Constants

<a id="verify_env"></a>

### `VERIFY_ENV`

`constant` | [src/testme/plugin.py:7](../../src/testme/plugin.py#L7)

```python
VERIFY_ENV = 'TESTME_VERIFY'
```

---
