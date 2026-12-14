---
name: testme-lean
description: Load when formalizing a pure Python or C function with testme: writing requires/ensures laws, grounding a builtin against CPython, proving with Lean, or checking a verification receipt. Also load when readmenator flags a pure hotspot or deploynator gates a release on verified laws.
---

# testme-lean: executable contract, grounding, kernel

A reasoning protocol for turning a pure function into a checked law. The Lean
proof is a theorem about the model; grounding is the empirical link between the
model and CPython. Keep both, and keep the subset closed: faithful where
modeled, explicit rejection everywhere else.

## When to activate

- The user asks for a pure function or algorithm: no IO, no global mutation,
  no classes.
- The task mentions a law, invariant, property, formal verification or `@law`.
- Python semantics must be validated against the model before writing tests.
- Correctness matters more than delivery speed, or deploynator/readmenator
  already flagged the module.

Do not activate for impure code, integration glue, CLI scripts, configuration
or fixture-only tests.

## Mandatory flow

### 1. Specify before implementing

Never write the body first.

a. Propose `requires`/`ensures` in plain language plus a tentative translation
   to pure Python expressions.
b. Check that the expressions stay inside the modeled subset: no floats,
   `is`, comprehensions, `try/except`, or methods outside `PURE_METHODS`. When
   unsure, run `tm.translate("def f(...):\n    ...\n")` in code mode to get the
   structured diagnostics.
c. Present the spec and wait for explicit approval. The spec is the contract;
   the code is derived from it.

### 2. Ground before touching Lean

```python
tm.ground("len", n=5000, seed=42)
```

- Divergence: the spec or the model is wrong. Do not proceed to the kernel.
- Ok: you have empirical confidence that the model matches CPython for that
  builtin.
- No evaluator registered for the builtin (`max`, `min`, `sorted` today):
  say so explicitly and proceed with caution.

### 3. Implement and annotate

Write the function plus the decorator:

```python
from testme import law

@law(requires="...", ensures="...", proof="...")
def f(x):
    ...
```

- The body must satisfy the spec. If it fails, fix the body or the spec in the
  open; never silently.
- Start from a minimal proof (`rfl`, `simp only [...]`), refine later.
- Never use `sorry`, `admit`, `native_decide`, `run_tac` or any tactic blocked
  by `audit_proof`.

### 4. Verify and keep the receipt

Run `pytest --testme` or `tm.verify(law, source=...)`.

- `status == "verified"`: the law holds in the model under the axiom allowlist
  (`propext`, `Classical.choice`, `Quot.sound`).
- `status == "toolchain_missing"`: no Lean toolchain. Ground harder and tell
  the user that kernel verification did not run.
- Any other status: read `receipt.diagnostics`, fix, re-run. Do not ship.

The receipt is verifiable memory: quote `cache_key` and `result_sha256` in
later answers instead of re-verifying from scratch.

### 5. Integrate with the ecosystem

- readmenator: use it to find pure candidates, and rebuild the knowledge base
  after verifying so `SECURITY.md`/`GOTCHAS.md` reflect the new contract.
- deploynator: keep `pytest --testme` in the release gate. A failed law blocks
  the release; a verified receipt is a prerequisite, not an option.
- Documentation: link each verified function to its receipt in the knowledge
  base. The spec lives in the code (`@law`), not in separate docs.
- Hand-written reference: `docs/laws.md`, `docs/python-subset.md`,
  `docs/c-frontend.md`, `docs/grounding.md`, `docs/trust-model.md`,
  `docs/receipts-and-cache.md`.

### Local loop vs release gate

- Fast iteration: `make fast` (kernel-backed tests and laws are skipped, never
  passed), `testme ground <builtin>`, `tm.translate(...)` for diagnostics.
- Kernel check: `pytest --testme -k <law>` or `tm.verify(law, source=...)`.
- Release: deploynator runs the full suite, `lake build` and the release gate;
  the kernel is mandatory there. Never add a skip flag to the release path.

## Code mode

The project ships one MCP server (`testme mcp`) with a single code-mode tool,
`run({code, timeout_s?})`. Write a Python script against the SDK instead of
calling many tools:

```python
import testme.api as tm

source = "def double(x):\n    return x * 2\n"
tm.emit(tm.translate(source).to_json())
```

1. `import testme.api as tm`.
2. Discover with `tm.help()` or `tm.help("translate")`.
3. Do the work with SDK calls.
4. Return data with `tm.emit(value)`.

Same script and inputs give the same canonical output. Do not depend on
clocks, randomness or absolute paths.

### End-to-end example

A full loop over a small snippet: translate, ground, verify, receipt.

```python
import testme.api as tm

source = """
def suma(xs):
    return sum(xs)
"""

# 1. Translate: fail-closed diagnostics for anything outside the subset.
translated = tm.translate(source)
if not translated.ok:
    tm.emit({"stage": "translate", "diagnostics": [d.to_json() for d in translated.diagnostics]})

# 2. Ground: the Lean model of sum must agree with CPython.
ground = tm.ground("sum", n=1000, seed=42)
if not ground.ok:
    tm.emit({"stage": "ground", "report": ground.to_json()})

# 3. Verify: the law names the function the spec talks about.
law = tm.Law(name="sum_empty", requires="True", ensures="suma([]) == 0", proof="rfl")
receipt = tm.verify(law, source=source)

# 4. Receipt: quote cache_key and result_sha256 instead of re-verifying.
tm.emit({
    "stage": "verify",
    "status": receipt.status,
    "diagnostics": [d.to_json() for d in receipt.diagnostics],
    "cache_key": receipt.receipt.get("cache_key"),
    "result_sha256": receipt.receipt.get("result_sha256"),
})
```

A verified run reports `status: verified`, a stable `cache_key` and a
`result_sha256` that changes whenever the emitted Lean changes.

## Hard rules

- Never invent Python semantics. Ground or check the docs.
- Never skip grounding because it looks obvious.
- Never modify `requires`/`ensures` to make a wrong test pass. If the law does
  not prove, either the spec or the implementation is wrong; find which.
- Receipts are immutable. If something changes, generate a new one.
- The MCP sandbox is an AST preflight plus rlimits, not real isolation. Never
  run untrusted code through code mode.
- Unsupported constructs are rejected with structured diagnostics, never
  ignored. Never weaken a law to make it pass.

## Anti-patterns

- Writing the body, adding `@law` afterwards, then tuning the spec until it
  passes.
- Trusting "I know how Python works" without grounding.
- Using testme-lean for IO or mutation.
- Ignoring receipts in long sessions ("I verified it earlier").
- Mixing impure business logic into `@law` functions.

## Expected output per task

| Task | Minimum deliverable |
| --- | --- |
| New pure function | Approved spec, grounding ok, `@law`, verified receipt |
| Refactor of an existing function | Spec diff, comparative grounding, new receipt |
| Builtin semantics check | Grounding report (n, seed, divergences) |
| Design exploration | Tentative `tm.translate` runs with diagnostics |
| CI integration | `pytest --testme` in the gate, receipt linked from docs |
