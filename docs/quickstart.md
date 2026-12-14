# Quickstart

## Requirements

- Python 3.13+
- [elan](https://github.com/leanprover/elan) with the Lean toolchain pinned in
  `Lean/lean-toolchain` (Lean 4). Without Lean, verification reports
  `toolchain_missing` (exit 3) instead of pretending to succeed.

## Install

```bash
pip install testme-lean        # distribution name; the package is `testme`
# or from a checkout:
pip install -e ".[dev,mcp]"
```

For a checkout, point the tools at the bundled Lean project if it is not the
current directory:

```bash
export TESTME_LEAN_DIR=/path/to/Lean
```

## A first law

```python
# suma.py
from testme import law


def suma(xs):
    return sum(xs)


@law(requires="True", ensures="suma([]) == 0", proof="rfl")
def test_sum_empty():
    assert suma([]) == 0
```

`requires` is the hypothesis, `ensures` is the goal and the test parameters are
the universally quantified variables. The body is ordinary pytest; the proof is
Lean tactic code for the theorem `requires -> ensures`.

## Verify it

```bash
pytest --testme suma.py        # through the plugin
testme verify --requires "True" --ensures "suma([]) == 0" \
  --proof rfl --source suma.py # through the CLI
```

A verified law produces a receipt with `status: verified`, a `cache_key` and a
`result_sha256`:

```bash
pytest --testme --testme-report receipt.json suma.py
testme audit receipt.json
```

## Fast loop while writing a proof

```bash
make fast                     # pure-Python checks, kernel-backed tests skipped
testme ground sum -n 1000     # grounding harness against CPython
pytest --testme -k my_law     # kernel check once the proof is ready
```

## Next

- [python-subset.md](python-subset.md) -- what testme accepts.
- [laws.md](laws.md) -- how to write laws and proofs.
- [cli.md](cli.md) -- every command.
