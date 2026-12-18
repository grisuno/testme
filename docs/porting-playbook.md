# Porting playbook: from LazyOwn near-misses to verified laws

This document is the executable queue behind the port report. Each entry is a
real function the sweep marked as *not portable*, with the verbatim `before`
and the proposed `after`. The units are functions and universal laws, not
pytest cases: a law proves a property for every input, the pytest test stays
as regression and as a grounding oracle.

Companion tool: `scripts/parametrize_corpus.py` in LazyOwn mines
`@pytest.mark.parametrize` tables into `tests/corpus/parametrize_corpus.json`
(deduplicated `(args, path, expected)` witnesses per function, guard-aware).

## 1. Lambda-lifting: a nested def that captures enclosing locals

`modules/chain_registry.py` - `evaluate_when` (the sweep: *nested function
captures enclosing locals: values*).

```python
def evaluate_when(expression, variables=None):
    ...
    values = {str(key): str(value) for key, value in (variables or {}).items()}

    def _eval(node):
        ...
        return values.get(node.id, "")
```

```python
def _eval_when(node, values):          # top-level, capture becomes a parameter
    ...
    return values.get(node.id, "")


def evaluate_when(expression, variables=None):
    ...
    values = {str(key): str(value) for key, value in (variables or {}).items()}
    return _eval_when(tree, values)
```

Rules: lift only closures over immutable values (parameters, module constants).
A nested def that mutates a captured list stays rejected. Sweep bucket: 27
tests.

## 2. Keyword-only defaults and non-literal defaults

`modules/campaign_export.py` - `render_markdown` (the sweep: *only positional
defaults built from literals are supported*).

```python
def render_markdown(
    rows,
    *,
    filters=None,
    generated_at=None,
):
```

```python
def render_markdown(rows, filters=None, generated_at=None):
```

The subset models positional defaults from literals only. Prefer dropping the
`*` marker for pure helpers, or hoist the default into a module constant
(`DEFAULT_FILTERS = None` is pointless, but `PAGE_LIMIT = 50` is not) now that
module-level constants are part of the subset. Sweep bucket: 22 tests.

## 3. Tuple unpacking (the sweep's "*attribute mutation*" is a misdiagnosis)

`modules/loop/identity_diff.py` - `_request_head`:

```python
def _request_head(payload):
    head = str(payload.get("req_head", "") or "").strip()
    method, _, url = head.partition(" ")
    return method.upper(), url.strip()
```

Tuple unpacking assignment (`a, b = f()`) is not modeled yet; the frontend now
reports it as *tuple unpacking assignment is not supported yet* instead of
blaming attribute mutation. Two ways out:

```python
def _request_head(payload):
    head = str(payload.get("req_head", "") or "").strip()
    head_parts = head.partition(" ")
    return head_parts[0].upper(), head_parts[2].strip()
```

or model the destructuring in the emitter as a `match` on the tuple value with
a `ValueError` on length mismatch. Genuine attribute mutation (outside
`__init__`) stays rejected: refactor to rebuild the object instead. Sweep
bucket: 14 tests.

## 4. getattr with a literal name over a known type: project to the attribute

`modules/exploit_engine/ports.py` - `resolve_candidate_port`:

```python
explicit = str(getattr(candidate, "port", "") or "").strip()
service = str(getattr(candidate, "service", "") or "").strip()
product = _norm(getattr(candidate, "product", ""))
version = _norm(getattr(candidate, "version", ""))
```

```python
explicit = str(candidate.port or "").strip()      # port declared on the dataclass
service = str(candidate.service or "").strip()
product = _norm(candidate.product)
version = _norm(candidate.version)
```

Give the type the missing attribute with an empty default and read it directly.
Dynamic `getattr` (computed name) stays rejected. `isinstance(x, int)` maps to
a tag check (`Value.isInt`) once bool-in-int is decided and grounded. Sweep
bucket: 11 tests.

## 5. Cross-module closure: follow imports of pure project modules

`tests/test_ad_lab_shell_evidence.py` needs `detect_shell`
(`modules/atomic_exploit/evidence.py`), whose closure reaches
`modules/atomic_exploit/parser.py`. The sweep counts 207 tests blocked here -
the largest near-miss bucket, and an artifact of the closure cutoff, not of
the language.

The emitter already prefixes names (`_prefix_name(tir, name)` with
`tir["prefix"]`), so the work is in the resolver: compute the transitive pure
closure across files using the readmenator dependency graph, translate in
topological order and emit prefixed definitions. Laws then reference
qualified names.

## Ordering by leverage

1. Cross-module closure (207) - infrastructure, unlocks the rest.
2. String methods already allowed by the frontend but missing in emit (61):
   model one closed idiom at a time (`split(sep)` with a literal separator
   yes; `maxsplit` later or rejected) with grounding rows.
3. Lambda-lifting (27).
4. Defaults (22) and tuple unpacking (14).
5. getattr/isinstance (11).

Everything outside this list is the impure shell: fixtures, mocks, subprocess,
network. It stays in pytest (property-based tests for data transforms,
differential/golden tests for payload assembly, runtime contracts at the
pure/impure boundary) and is never modeled in Lean.
