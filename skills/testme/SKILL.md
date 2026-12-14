---
name: testme
description: Use testme code mode to formally verify pure Python functions. Load when a task mentions testme, requires/ensures laws, Lean-backed verification of Python, or the `run` MCP tool of this project.
---

# testme code mode

`testme` has one MCP tool: `run({code, timeout_s?})`. You write a Python script against the SDK instead of calling many tools.

## Protocol

1. Start with `import testme.api as tm`.
2. Discover the surface with `tm.help()` or `tm.help("translate")`.
3. Do the work with SDK calls.
4. Return data with `tm.emit(value)`; the server replies with canonical JSON.
5. Logs and debugging text go to `stdout`/`stderr`; only `tm.emit` is the result.

## Common flows

Translate a pure function and inspect TIR:

```python
import testme.api as tm

source = "def double(x):\n    return x * 2\n"
result = tm.translate(source)
tm.emit(result.to_json())
```

State and check a law:

```python
import testme.api as tm

law = tm.Law(name="id", requires="True", ensures="x == x", proof="by rfl")
tm.emit(tm.verify(law).to_json())
```

Audit Lean source before trusting it:

```python
import testme.api as tm

tm.emit(tm.check_axioms("theorem t : True := by trivial").to_json())
```

## Docs

Full reference in the repository: `docs/quickstart.md`, `docs/mcp-code-mode.md`,
`docs/trust-model.md`, `docs/cli.md`. Read them before assuming a behavior.

## Dev loop

- `make fast`: pure-Python checks; kernel-backed tests and `@law` items are
  skipped, never reported as passed.
- `testme ground <builtin>`: differential check against CPython, milliseconds.
- `pytest --testme -k <law>`: kernel check for one law.
- The release gate runs the full suite plus `lake build`; there is no skip flag
  in the release path.

## Rules

- Everything unsupported is rejected with structured diagnostics; never assume it was ignored.
- Read `receipt.status` and `receipt.diagnostics` before concluding anything.
- Verification needs a pinned Lean toolchain; when it is missing the receipt says `toolchain_missing`.
- The code-mode sandbox is an AST preflight plus rlimits, not a security sandbox: do not run untrusted code.
- Same script + same inputs = same canonical output. Do not depend on clocks or randomness.
