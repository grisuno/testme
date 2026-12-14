# Trust model and sandboxes

## What is trusted

The TCB is small and explicit:

1. **The Lean kernel** -- it checks the final proof terms.
2. **The pinned toolchain** -- Lean version in `Lean/lean-toolchain`,
   `lake-manifest.json` for dependencies.
3. **The translator** -- it generates the theorem statement. A user proof
   cannot restate the goal (statement/proof separation).

Nothing else is trusted: not the regex preflight, not clang, not the user's
Lean code.

## Kernel sandbox (two processes)

Verification never trusts elaboration:

1. **Process 1 (untrusted elaboration).** The generated module and the proof
   are elaborated with strict options (`autoImplicit` off, linters as errors).
   Anything outside the allowlist (tactics in terms, `#eval`, imports of
   runtime internals) is rejected here.
2. **Process 2 (kernel check).** The elaborated module is imported with
   `--trust=0` (`-t/--trust=num`; 0 means *do not trust any macro and type
   check all imported modules*). In Lean's own words, with `--trust=0` every
   declaration in every imported module is re-type-checked by the kernel, so a
   poisoned or hand-written `.olean` cannot smuggle in a bad proof.
   `#print axioms` then reports the axioms of each declaration.

Diagnostics: `TM3103` when the strict re-elaboration fails, `TM3104` when the
kernel rejects the elaborated module.

The axiom allowlist is `propext`, `Classical.choice`, `Quot.sound`.
`testme audit Lean/file.lean --kernel` asks the kernel per declaration; the
plain `testme audit` uses a regex preflight (best-effort, defense in depth,
never the guarantee).

## Code-mode sandbox

`testme run -f script.py` and the MCP `run` tool execute agent-written Python
with `import testme.api as tm`. The isolation is:

- **AST preflight** (deny-by-default): only `import testme.api` (and
  `from testme.api import ...` of public names), no `getattr`/`setattr`/
  `vars`/`globals`/`locals`, no private or dunder attributes, no dangerous
  attributes anywhere (`subprocess`, `os`, `sys`, `shutil`, `pathlib`,
  `format`, exec/spawn families, ...).
- **rlimits and timeout**: address-space limit, CPU timeout, output cap,
  restricted cwd.

This is **not a security sandbox**: it is a guardrail against accidents and
careless scripts, not against a determined attacker. There is no network or
namespace isolation. Do not run code you would not run yourself.

The honest limit is part of the contract: `exhausted` (timeout, fuel, memory)
is reported as such, never confused with a failed or verified law.
