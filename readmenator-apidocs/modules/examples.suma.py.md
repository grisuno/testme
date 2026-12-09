# `examples.suma`

> Source: [examples/suma.py:1](../../examples/suma.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`suma`](#suma), [`test_suma_append`](#test_suma_append)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_examples_suma_py__test_suma_append(["test_suma_append"])
    n_examples_suma_py__suma(["suma"])
    n_examples_suma_py__test_suma_append --> n_examples_suma_py__suma
```

## Functions

<a id="suma"></a>

### `suma`

`function` | [examples/suma.py:4](../../examples/suma.py#L4)

```python
def suma(xs)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `xs` |  |  |  |

*Called by:* [`test_suma_append`](#test_suma_append)

---

<a id="test_suma_append"></a>

### `test_suma_append`

`function` | [examples/suma.py:12](../../examples/suma.py#L12)

Decorators: `@law(requires='is_int_list(l) and is_int_list(r)', ensures='suma(l) + suma(r) == suma(l + r)')`

```python
def test_suma_append(l, r)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `l` |  |  |  |
| `r` |  |  |  |

*Calls:* [`suma`](#suma)

---
