# Receipts, hashes and the cache

## Receipts

Every verification returns a receipt: canonical JSON (`testme.receipt/v1`,
sorted keys, no timestamps, no absolute paths) with:

- `status`: `verified`, `failed`, `unsupported`, `invalid`,
  `toolchain_missing` or `exhausted`;
- `diagnostics`: structured `{code, message, location, hint}` entries;
- `axioms`: the axioms the kernel reported for the theorem;
- `cache_key`: SHA-256 over sources, law, proof, Lean version and CPython
  version;
- `result_sha256`: SHA-256 of the emitted Lean result.

A receipt is quotable evidence: a verified law reports the same `cache_key`
for the same inputs and a `result_sha256` that changes when the emitted Lean
changes. `testme audit receipt.json` re-checks a receipt.

```bash
pytest --testme --testme-report receipt.json
testme audit receipt.json
```

## Determinism

- Canonical JSON: sorted keys, NFC strings, no floats in v1.
- Content addressing, not timestamps: same source + law + proof + toolchain =
  same `cache_key`.
- Dicts keep insertion order; frozensets are canonically sorted.
- Grounding uses fixed seeds.

## Cache

```bash
testme cache stats
testme cache clear
```

- Location: `TESTME_CACHE_DIR` or `~/.cache/testme`.
- Keys: `tm.cache.key(sources=..., law=..., proof=..., lean_version=...,
  python_version=...)`.
- Honest limit: `verify` currently always re-runs the kernel check; the cache
  exposes deterministic keys and management but does not yet memoize results.
  Never treat a `cache_key` as a proof: only a fresh kernel check is.
- `TESTME_EXPORT` is reserved for exporting proof terms; it is not
  implemented yet and raises `TM3004` instead of pretending.
