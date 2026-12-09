# `src.testme.cli`

> Source: [src/testme/cli.py:1](../../src/testme/cli.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`build_parser`](#build_parser), [`main`](#main)
- **Constants:** [`EXIT_OK`](#exit_ok), [`EXIT_FAILED`](#exit_failed), [`EXIT_UNSUPPORTED`](#exit_unsupported), [`EXIT_TOOLCHAIN`](#exit_toolchain), [`EXIT_SANDBOX`](#exit_sandbox)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_cli_py__main(["main"])
    n_src_testme_cli_py__build_parser(["build_parser"])
    n_src_testme_cli_py__main --> n_src_testme_cli_py__build_parser
```

## Functions

<a id="build_parser"></a>

### `build_parser`

`function` | [src/testme/cli.py:114](../../src/testme/cli.py#L114)

```python
def build_parser() -> argparse.ArgumentParser
```

**Returns:** `argparse.ArgumentParser`

*Called by:* [`main`](#main)

---

<a id="main"></a>

### `main`

`function` | [src/testme/cli.py:173](../../src/testme/cli.py#L173)

```python
def main(argv: Sequence[str] | None = None) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argv` | `Sequence[str] \| None` | `None` |  |

**Returns:** `int`

*Calls:* [`build_parser`](#build_parser)

---

## Constants

<a id="exit_ok"></a>

### `EXIT_OK`

`constant` | [src/testme/cli.py:11](../../src/testme/cli.py#L11)

```python
EXIT_OK = 0
```

---

<a id="exit_failed"></a>

### `EXIT_FAILED`

`constant` | [src/testme/cli.py:12](../../src/testme/cli.py#L12)

```python
EXIT_FAILED = 1
```

---

<a id="exit_unsupported"></a>

### `EXIT_UNSUPPORTED`

`constant` | [src/testme/cli.py:13](../../src/testme/cli.py#L13)

```python
EXIT_UNSUPPORTED = 2
```

---

<a id="exit_toolchain"></a>

### `EXIT_TOOLCHAIN`

`constant` | [src/testme/cli.py:14](../../src/testme/cli.py#L14)

```python
EXIT_TOOLCHAIN = 3
```

---

<a id="exit_sandbox"></a>

### `EXIT_SANDBOX`

`constant` | [src/testme/cli.py:15](../../src/testme/cli.py#L15)

```python
EXIT_SANDBOX = 4
```

---
