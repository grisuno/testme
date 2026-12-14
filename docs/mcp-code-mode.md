# MCP code mode

The MCP server exposes **one tool**: `run({code, timeout_s?})`. Instead of
dozens of narrow tools, the agent writes a Python script against the SDK and
the server executes it in the sandbox.

```bash
testme mcp serve
```

## Protocol

1. `import testme.api as tm`
2. Discover the surface with `tm.help()` or `tm.help("verify")`.
3. Do the work with SDK calls.
4. Return data with `tm.emit(value)`; the server replies with canonical JSON.
5. Logs go to stdout/stderr; only `tm.emit` is the result.

## SDK surface

`tm.help()` currently lists: `cache`, `check_axioms`, `emit`, `export`,
`ground`, `kernel_axioms`, `mark_tested`, `mine`, `propose`, `report`,
`translate`, `verify`, plus `Law`, `Diagnostic`, `translate_c` and the result
dataclasses.

```python
import testme.api as tm

source = """
def suma(xs):
    return sum(xs)
"""

translated = tm.translate(source)
law = tm.Law(name="sum_empty", requires="True", ensures="suma([]) == 0", proof="rfl")
receipt = tm.verify(law, source=source)
tm.emit({
    "translate_ok": translated.ok,
    "status": receipt.status,
    "cache_key": receipt.receipt.get("cache_key"),
    "result_sha256": receipt.receipt.get("result_sha256"),
})
```

`verify(..., source=...)` accepts a path or the source text itself, so designs
can be explored without touching the filesystem.

## Sandbox

Scripts run under an AST preflight and rlimits -- a guardrail, **not a
security sandbox** (see [trust-model.md](trust-model.md)). Timeout or resource
exhaustion returns `exhausted`, never a verified result.
