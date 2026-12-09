# `src.testme.audit`

> Source: [src/testme/audit/__init__.py:1](../../src/testme/audit/__init__.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Classes:** [`AxiomReport`](#axiomreport)
- **Functions:** [`audit_axioms`](#audit_axioms), [`audit_lean_source`](#audit_lean_source)
- **Constants:** [`ALLOWED_AXIOMS`](#allowed_axioms), [`FORBIDDEN_PATTERNS`](#forbidden_patterns)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_audit___init___py__audit_axioms(["audit_axioms"])
    n_src_testme_audit___init___py__AxiomReport(["AxiomReport"])
    n_src_testme_audit___init___py__audit_lean_source(["audit_lean_source"])
    n_src_testme_api_py__Diagnostic["api.Diagnostic"]
    n_src_testme_api_py__Location["api.Location"]
    n_src_testme_audit___init___py__audit_axioms --> n_src_testme_audit___init___py__AxiomReport
    n_src_testme_audit___init___py__audit_lean_source --> n_src_testme_audit___init___py__AxiomReport
    n_src_testme_audit___init___py__audit_axioms -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_audit___init___py__audit_lean_source -.-> n_src_testme_api_py__Diagnostic
    n_src_testme_audit___init___py__audit_lean_source -.-> n_src_testme_api_py__Location
```

## Classes

<a id="axiomreport"></a>

### `AxiomReport`

`class` `dataclass` | [src/testme/audit/__init__.py:25](../../src/testme/audit/__init__.py#L25)

Decorators: `@dataclass(frozen=True)`

```python
class AxiomReport
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ok`](#axiomreport-ok) | `bool` |  |  |
| [`axioms`](#axiomreport-axioms) | `tuple[str, ...]` |  |  |
| [`forbidden`](#axiomreport-forbidden) | `tuple[str, ...]` |  |  |
| [`findings`](#axiomreport-findings) | `tuple[Diagnostic, ...]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#axiomreport-to_json) | method |  |

<a id="axiomreport-to_json"></a>

#### `AxiomReport.to_json`

`method` | [src/testme/audit/__init__.py:31](../../src/testme/audit/__init__.py#L31)

```python
def to_json(self) -> dict
```

**Returns:** `dict`

---

## Functions

<a id="audit_axioms"></a>

### `audit_axioms`

`function` | [src/testme/audit/__init__.py:40](../../src/testme/audit/__init__.py#L40)

```python
def audit_axioms(axioms: Iterable[str]) -> AxiomReport
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `axioms` | `Iterable[str]` |  |  |

**Returns:** `AxiomReport`

*Calls:* [`Diagnostic`](src.testme.api.py.md#diagnostic), [`AxiomReport`](#axiomreport)

---

<a id="audit_lean_source"></a>

### `audit_lean_source`

`function` | [src/testme/audit/__init__.py:54](../../src/testme/audit/__init__.py#L54)

```python
def audit_lean_source(source: str, filename: str = '<lean>') -> AxiomReport
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `source` | `str` |  |  |
| `filename` | `str` | `'<lean>'` |  |

**Returns:** `AxiomReport`

*Calls:* [`Diagnostic`](src.testme.api.py.md#diagnostic), [`Location`](src.testme.api.py.md#location), [`AxiomReport`](#axiomreport)

*Called by:* [`check_axioms`](src.testme.api.py.md#check_axioms)

---

## Constants

<a id="allowed_axioms"></a>

### `ALLOWED_AXIOMS`

`constant` | [src/testme/audit/__init__.py:9](../../src/testme/audit/__init__.py#L9)

```python
ALLOWED_AXIOMS = frozenset({'propext', 'Classical.choice', 'Quot.sound'})
```

---

<a id="forbidden_patterns"></a>

### `FORBIDDEN_PATTERNS`

`constant` | [src/testme/audit/__init__.py:11](../../src/testme/audit/__init__.py#L11)

```python
FORBIDDEN_PATTERNS: tuple[tuple[re.Pattern[str], str, str], ...]
```

---
