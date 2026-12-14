# Architecture

```
                 ┌────────────────────────────┐
                 │    testme.api (typed SDK)  │  single source of truth
                 └─────────────┬──────────────┘
       ┌───────────────┬───────┴────────┬──────────────────┐
  pytest plugin      CLI           MCP code mode      agent skills
  (@law, --testme)  (verify/ground  (1 tool: run)    (SKILL.md teaches
                     /audit/exec)                     the SDK, not N tools)
```

No front reimplements logic: `testme exec -f s.py` and the MCP `run` tool share
the same runner and sandbox. Same input, same output.

## Pipeline

```
.py ──ast.parse──▶ AST ──normalize──▶ TIR (JSON) ──emitter──▶ .lean ──kernel──▶ receipt
                                        │
                                        ├─ dependency closure
                                        ├─ purity analysis (fail-closed)
                                        └─ desugaring: for→recursion,
                                           assignments→let, local mutation→rebinding
.c ──cfront──▶ TIR ──────────────────────┘
```

## Modules

| Path | Role |
| --- | --- |
| `src/testme/api.py` | SDK facade: translate, verify, ground, audit, cache, emit |
| `src/testme/tir/` | Python AST -> TIR, purity checks, fail-closed diagnostics |
| `src/testme/cfront/` | C subset -> TIR, C typing and conversions |
| `src/testme/emit/` | TIR -> Lean, theorem statements, name mangling |
| `src/testme/kernel.py` | Lean toolchain discovery, elaboration, kernel audit |
| `src/testme/grounding/` | CPython generators and Lean evaluators |
| `src/testme/audit/` | Lean source preflight and receipt checks |
| `src/testme/sandbox.py` | code-mode runner: AST preflight, rlimits, envelope |
| `src/testme/mcp/` | MCP server exposing `run` |
| `src/testme/plugin.py`, `law.py` | pytest integration |
| `src/testme/propose/`, `mine/` | law candidate generation |
| `Lean/Testme/` | `Value`, `Outcome`, builtins, list/dict/string model |

## Invariants

- Every execution path goes through `testme.api`.
- Deterministic output only: canonical JSON, no clocks, no absolute paths.
- Unsupported constructs are rejected with structured diagnostics, never
  ignored.
- Tests may only rely on `propext`, `Classical.choice`, `Quot.sound`; `sorry`,
  `native_decide` and new axioms are forbidden.
- Never weaken a law to make it pass, never restrict `requires` to exclude a
  bug.
- Local mutation that escapes is rejected; local rebinding is the only rewrite.
