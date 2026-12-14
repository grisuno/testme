# pytest plugin

The plugin is registered through the `pytest11` entry point, so installing
`testme` is enough. Without `--testme`, `@law` tests skip with a message
instead of running.

## Options

| Option | Effect |
| --- | --- |
| `--testme` | verify `@law` items with the Lean kernel |
| `--testme-report PATH` | write a JSON receipt report of the law verification |

## Markers

- `laws`: applied automatically by `@law`; select with `-m laws`.

## Environment variables

| Variable | Effect |
| --- | --- |
| `TESTME_VERIFY` | set by the plugin when `--testme` is active (do not set by hand) |
| `TESTME_LEAN_DIR` | path to the Lean project (defaults to the bundled `Lean/`) |
| `TESTME_CACHE_DIR` | verification cache directory (default `~/.cache/testme`) |
| `TESTME_DEBUG=lean` | dump generated Lean and timings |
| `TESTME_CACHE=0` | disable cache use |
| `TESTME_EXPORT` | name of an exported artifact (see [receipts-and-cache.md](receipts-and-cache.md)) |
| `TESTME_DEV_FAST=1` | local dev loop: `@law` items are **skipped**, never reported as passed |

`TESTME_DEV_FAST` is set by `make fast`. It never writes a receipt and never
turns a law green; CI and the release gate never set it.

## Example

```bash
pytest --testme examples/suma.py examples/total.py
pytest --testme --testme-report receipt.json -m laws
```

When a law fails, the assertion carries the canonical JSON result with the
diagnostics, the generated theorem and the axioms used.
