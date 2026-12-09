# Agent rules

Read `PLAN.md` before changing anything. It is the specification; this file is the short contract.

## Workflow

- Work through phases M0 -> M8 in order. Do not advance without green CI.
- One todo per phase item; update status as you go.
- Run `python -m pytest` before every commit.
- Run `testme audit` on Lean sources you touch.

## Invariants

- Every execution path (pytest, CLI, MCP code mode, cron) goes through `testme.api`. No duplicated logic.
- Deterministic output only: canonical JSON, no timestamps, no absolute paths, no unseeded randomness.
- Unsupported constructs are rejected with structured diagnostics, never ignored.
- Tests may only rely on the axioms `propext`, `Classical.choice`, `Quot.sound`. `sorry`, `native_decide` and new axioms are forbidden.
- Never weaken a law to make it pass, never restrict `requires` to exclude a bug, and never use `sorry` or axioms.
- Model builtins from CPython's C source and validate them differentially before committing.
- Local mutation that escapes is rejected; local rebinding is the only rewrite allowed.

## Style

- English identifiers, comments and docs.
- No comments in code unless they explain a non-obvious invariant.
- Structured errors: `{code, message, location, hint}`.
- Stable exit codes: 0 verified, 1 failed law, 2 unsupported, 3 toolchain, 4 sandbox.
