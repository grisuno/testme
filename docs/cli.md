# CLI reference

```bash
testme --help
testme help [topic]      # machine-readable SDK help (JSON)
```

## Commands

| Command | Purpose |
| --- | --- |
| `testme version` | print the version |
| `testme translate PATH [--module M] [--json]` | translate a pure Python module to TIR |
| `testme verify --requires R --ensures E [--name N] [--param P]... [--proof P \| --proof-file F] [--source S]` | state and check a law |
| `testme run -f FILE [--timeout S]` (alias `exec`) | run a code-mode script under the preflight and rlimits |
| `testme audit PATH [--kernel]` | audit a Lean file (regex preflight) or a receipt JSON; `--kernel` asks per declaration |
| `testme propose PATH [--write]` | propose `@law` decorators as a diff |
| `testme mine PATH [--timeout S]` | mine a ReadMenator graph (or a directory) into law candidates |
| `testme ground BUILTIN [-n N] [--seed S]` | differential grounding harness against CPython |
| `testme cache stats` / `testme cache clear` | inspect or clear the verification cache |
| `testme mcp serve` | start the MCP code-mode server |

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | verified |
| 1 | failed law |
| 2 | unsupported construct or invalid input |
| 3 | toolchain missing or toolchain error |
| 4 | sandbox violation or exhausted resources |

Errors are always structured: `{code, message, location, hint}`.

## Examples

```bash
testme verify --requires "True" --ensures "suma([]) == 0" --proof rfl --source examples/suma.py
testme translate examples/suma.py --json
testme ground sum -n 1000 --seed 0
```
