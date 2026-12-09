# `src.testme.api`

> Source: [src/testme/api.py:1](../../src/testme/api.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Classes:** [`Location`](#location), [`Diagnostic`](#diagnostic), [`Law`](#law), [`AxiomReport`](#axiomreport), [`GroundingReport`](#groundingreport), [`TranslationResult`](#translationresult), [`VerifyResult`](#verifyresult)
- **Exceptions:** [`TestmeError`](#testmeerror)
- **Functions:** [`translate`](#translate), [`verify`](#verify), [`check_axioms`](#check_axioms), [`ground`](#ground), [`emit`](#emit), [`export`](#export), [`report`](#report), [`help`](#help)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class TestmeError
    <<exception>> TestmeError
    TestmeError : __init__()
    TestmeError : to_json()
    class Location
    Location : str file
    Location : int line
    Location : int column
    Location : to_json()
    class Diagnostic
    Diagnostic : str code
    Diagnostic : str message
    Diagnostic : Location  None location
    Diagnostic : str  None hint
    Diagnostic : to_json()
    class Law
    Law : str name
    Law : str requires
    Law : str ensures
    Law : str  None proof
    Law : to_json()
    class AxiomReport
    AxiomReport : bool ok
    AxiomReport : tuple[str, ] axioms
    AxiomReport : tuple[str, ] forbidden
    AxiomReport : tuple[Diagnostic, ] findings
    AxiomReport : to_json()
    class GroundingReport
    GroundingReport : bool ok
    GroundingReport : str builtin
    GroundingReport : str status
    GroundingReport : int checked
    GroundingReport : int seed
    GroundingReport : tuple[dict[str, Any], ] divergences
    GroundingReport : tuple[Diagnostic, ] diagnostics
    GroundingReport : to_json()
    class TranslationResult
    TranslationResult : bool ok
    TranslationResult : str module
    TranslationResult : tuple[str, ] functions
    TranslationResult : dict[str, Any]  None tir
    TranslationResult : tuple[Diagnostic, ] diagnostics
    TranslationResult : to_json()
    class VerifyResult
    VerifyResult : bool ok
    VerifyResult : str status
    VerifyResult : Law law
    VerifyResult : tuple[Diagnostic, ] diagnostics
    VerifyResult : dict[str, Any] receipt
    VerifyResult : to_json()
    VerifyResult : format()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_src_testme_api_py__Diagnostic_to_json(["Diagnostic.to_json"])
    n_src_testme_api_py__Location_to_json(["Location.to_json"])
    n_src_testme_api_py__VerifyResult_to_json(["VerifyResult.to_json"])
    n_src_testme_api_py__Law_to_json(["Law.to_json"])
    n_src_testme_api_py__verify(["verify"])
    n_src_testme_api_py__Diagnostic(["Diagnostic"])
    n_src_testme_api_py__VerifyResult(["VerifyResult"])
    n_src_testme_api_py__export(["export"])
    n_src_testme_api_py__TestmeError___init__(["TestmeError.__init__"])
    n_src_testme_api_py__translate(["translate"])
    n_src_testme_tir___init___py__translate_source["__init__.translate_source"]
    n_src_testme_api_py__check_axioms(["check_axioms"])
    n_src_testme_audit___init___py__audit_lean_source["__init__.audit_lean_source"]
    n_src_testme_api_py__ground(["ground"])
    n_src_testme_grounding___init___py__ground_builtin["__init__.ground_builtin"]
    n_src_testme_api_py__Diagnostic_to_json --> n_src_testme_api_py__Location_to_json
    n_src_testme_api_py__VerifyResult_to_json --> n_src_testme_api_py__Law_to_json
    n_src_testme_api_py__verify --> n_src_testme_api_py__Diagnostic
    n_src_testme_api_py__verify --> n_src_testme_api_py__Law_to_json
    n_src_testme_api_py__verify --> n_src_testme_api_py__VerifyResult
    n_src_testme_api_py__export --> n_src_testme_api_py__TestmeError___init__
    n_src_testme_api_py__translate -.-> n_src_testme_tir___init___py__translate_source
    n_src_testme_api_py__check_axioms -.-> n_src_testme_audit___init___py__audit_lean_source
    n_src_testme_api_py__ground -.-> n_src_testme_grounding___init___py__ground_builtin
```

## Classes

<a id="location"></a>

### `Location`

`class` `dataclass` | [src/testme/api.py:50](../../src/testme/api.py#L50)

Decorators: `@dataclass(frozen=True)`

```python
class Location
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`file`](#location-file) | `str` |  |  |
| [`line`](#location-line) | `int` |  |  |
| [`column`](#location-column) | `int` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#location-to_json) | method |  |

<a id="location-to_json"></a>

#### `Location.to_json`

`method` | [src/testme/api.py:55](../../src/testme/api.py#L55)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

*Called by:* [`Diagnostic.to_json`](#diagnostic-to_json)

---

<a id="diagnostic"></a>

### `Diagnostic`

`class` `dataclass` | [src/testme/api.py:60](../../src/testme/api.py#L60)

Decorators: `@dataclass(frozen=True)`

```python
class Diagnostic
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`code`](#diagnostic-code) | `str` |  |  |
| [`message`](#diagnostic-message) | `str` |  |  |
| [`location`](#diagnostic-location) | `Location \| None` | `None` |  |
| [`hint`](#diagnostic-hint) | `str \| None` | `None` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#diagnostic-to_json) | method |  |

<a id="diagnostic-to_json"></a>

#### `Diagnostic.to_json`

`method` | [src/testme/api.py:66](../../src/testme/api.py#L66)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

*Calls:* [`Location.to_json`](#location-to_json)

---

<a id="law"></a>

### `Law`

`class` `dataclass` | [src/testme/api.py:76](../../src/testme/api.py#L76)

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

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#law-to_json) | method |  |

<a id="law-to_json"></a>

#### `Law.to_json`

`method` | [src/testme/api.py:82](../../src/testme/api.py#L82)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

*Called by:* [`VerifyResult.to_json`](#verifyresult-to_json), [`verify`](#verify)

---

<a id="axiomreport"></a>

### `AxiomReport`

`class` `dataclass` | [src/testme/api.py:92](../../src/testme/api.py#L92)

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

`method` | [src/testme/api.py:98](../../src/testme/api.py#L98)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

<a id="groundingreport"></a>

### `GroundingReport`

`class` `dataclass` | [src/testme/api.py:108](../../src/testme/api.py#L108)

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

`method` | [src/testme/api.py:117](../../src/testme/api.py#L117)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

<a id="translationresult"></a>

### `TranslationResult`

`class` `dataclass` | [src/testme/api.py:130](../../src/testme/api.py#L130)

Decorators: `@dataclass(frozen=True)`

```python
class TranslationResult
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ok`](#translationresult-ok) | `bool` |  |  |
| [`module`](#translationresult-module) | `str` |  |  |
| [`functions`](#translationresult-functions) | `tuple[str, ...]` |  |  |
| [`tir`](#translationresult-tir) | `dict[str, Any] \| None` |  |  |
| [`diagnostics`](#translationresult-diagnostics) | `tuple[Diagnostic, ...]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#translationresult-to_json) | method |  |

<a id="translationresult-to_json"></a>

#### `TranslationResult.to_json`

`method` | [src/testme/api.py:137](../../src/testme/api.py#L137)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

<a id="verifyresult"></a>

### `VerifyResult`

`class` `dataclass` | [src/testme/api.py:148](../../src/testme/api.py#L148)

Decorators: `@dataclass(frozen=True)`

```python
class VerifyResult
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`ok`](#verifyresult-ok) | `bool` |  |  |
| [`status`](#verifyresult-status) | `str` |  |  |
| [`law`](#verifyresult-law) | `Law` |  |  |
| [`diagnostics`](#verifyresult-diagnostics) | `tuple[Diagnostic, ...]` |  |  |
| [`receipt`](#verifyresult-receipt) | `dict[str, Any]` |  |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`to_json`](#verifyresult-to_json) | method |  |
| [`format`](#verifyresult-format) | method |  |

<a id="verifyresult-to_json"></a>

#### `VerifyResult.to_json`

`method` | [src/testme/api.py:155](../../src/testme/api.py#L155)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

*Calls:* [`Law.to_json`](#law-to_json)

<a id="verifyresult-format"></a>

#### `VerifyResult.format`

`method` | [src/testme/api.py:164](../../src/testme/api.py#L164)

```python
def format(self) -> str
```

**Returns:** `str`

---

## Exceptions

<a id="testmeerror"></a>

### `TestmeError`

`exception` | [src/testme/api.py:35](../../src/testme/api.py#L35)

```python
class TestmeError(Exception)
```

Bases: `Exception`

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#testmeerror-__init__) | constructor |  |
| [`to_json`](#testmeerror-to_json) | method |  |

<a id="testmeerror-__init__"></a>

#### `TestmeError.__init__`

`constructor` | [src/testme/api.py:36](../../src/testme/api.py#L36)

```python
def __init__(self, code: str, message: str, hint: str | None = None) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `code` | `str` |  |  |
| `message` | `str` |  |  |
| `hint` | `str \| None` | `None` |  |

*Called by:* [`export`](#export)

<a id="testmeerror-to_json"></a>

#### `TestmeError.to_json`

`method` | [src/testme/api.py:42](../../src/testme/api.py#L42)

```python
def to_json(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

## Functions

<a id="translate"></a>

### `translate`

`function` | [src/testme/api.py:206](../../src/testme/api.py#L206)

```python
def translate(source: str | Path, module: str | None = None) -> TranslationResult
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `source` | `str \| Path` |  |  |
| `module` | `str \| None` | `None` |  |

**Returns:** `TranslationResult`

*Calls:* [`translate_source`](src.testme.tir.__init__.py.md#translate_source)

---

<a id="verify"></a>

### `verify`

`function` | [src/testme/api.py:223](../../src/testme/api.py#L223)

```python
def verify(law: Law, *, proof: str | None = None, source: str | Path | None = None) -> VerifyResult
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `law` | `Law` |  |  |
| `proof` | `str \| None` | `None` |  |
| `source` | `str \| Path \| None` | `None` |  |

**Returns:** `VerifyResult`

*Calls:* [`Diagnostic`](#diagnostic), [`Law.to_json`](#law-to_json), [`VerifyResult`](#verifyresult)

*Called by:* [`law`](src.testme.law.py.md#law)

---

<a id="check_axioms"></a>

### `check_axioms`

`function` | [src/testme/api.py:307](../../src/testme/api.py#L307)

```python
def check_axioms(lean_src: str, filename: str = '<lean>') -> AxiomReport
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `lean_src` | `str` |  |  |
| `filename` | `str` | `'<lean>'` |  |

**Returns:** `AxiomReport`

*Calls:* [`audit_lean_source`](src.testme.audit.__init__.py.md#audit_lean_source)

---

<a id="ground"></a>

### `ground`

`function` | [src/testme/api.py:313](../../src/testme/api.py#L313)

```python
def ground(builtin: str, n: int = 1000, seed: int = 0) -> GroundingReport
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `builtin` | `str` |  |  |
| `n` | `int` | `1000` |  |
| `seed` | `int` | `0` |  |

**Returns:** `GroundingReport`

*Calls:* [`ground_builtin`](src.testme.grounding.__init__.py.md#ground_builtin)

---

<a id="emit"></a>

### `emit`

`function` | [src/testme/api.py:367](../../src/testme/api.py#L367)

```python
def emit(value: Any) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `value` | `Any` |  |  |

---

<a id="export"></a>

### `export`

`function` | [src/testme/api.py:374](../../src/testme/api.py#L374)

```python
def export(name: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `str` |  |  |

**Returns:** `str`

**Raises**

- [`TestmeError`](#testmeerror): (raised in the body, not documented)

*Calls:* [`TestmeError.__init__`](#testmeerror-__init__)

---

<a id="report"></a>

### `report`

`function` | [src/testme/api.py:382](../../src/testme/api.py#L382)

```python
def report(receipt: dict[str, Any]) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `receipt` | `dict[str, Any]` |  |  |

**Returns:** `str`

---

<a id="help"></a>

### `help`

`function` | [src/testme/api.py:434](../../src/testme/api.py#L434)

```python
def help(topic: str | None = None) -> dict[str, Any]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `topic` | `str \| None` | `None` |  |

**Returns:** `dict[str, Any]`

---
