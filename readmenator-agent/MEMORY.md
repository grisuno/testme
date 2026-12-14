# Project Memory

> Cross-session context for agents. Sections 1-6 are regenerated from the source tree with zero LLM tokens: declared rules are quoted verbatim with `file:line`, measured baselines come from the scan. Section 7 is written by agents and humans and is preserved across rebuilds.

Generated from 44 files at commit `affa96661e09`. Read this first, then `readmenator-wiki/index.md`, then `readmenator . ask "<question>"` for anything specific.

## 1. Purpose and domain

- What it is: Formal verification for pure Python functions with pytest and Lean 4: write `requires`/`ensures` laws, run `pytest --testme`, and Lean's kernel checks the universal theorem for the closed subset that has a Lean model. (`README.md:3`)
- Domain vocabulary (term, files): `testme` (21), `lean` (14), `law` (12), `json` (11), `source` (9), `rejected` (8), `without` (8), `report` (8), `audit` (7), `verify` (7), `not` (7), `run` (7), `axioms` (6), `proof` (6), `canonical` (6)
- Subsystem `src/testme: __init__`: 12 files, core `src/testme/cfront/__init__.py`: The C front end: a pure subset of C into the same TIR as Python.
- Subsystem `src/testme: cli`: 10 files, core `src/testme/cli.py`
- Subsystem `src/testme/grounding`: 7 files, core `src/testme/kernel.py`: Run generated Lean through the kernel and audit the axioms it used.
- Subsystem `src/testme: law`: 3 files, core `src/testme/law.py`
- Business rules that the code cannot show live in section 7: record them there.

## 2. Workflow

Detected commands:
- `python -m pytest -q` (pyproject.toml)
- `testme --help` (pyproject.toml [project.scripts])
- `make install` (Makefile)
- `make test` (Makefile)
- `make lean` (Makefile)
- `make audit` (Makefile)
- `make sandbox` (Makefile)
- `make mcp` (Makefile)
- `make verify` (Makefile)
- `CI workflow ci.yml` (.github/workflows/ci.yml)

Session protocol:
1. Start: read this file, then `readmenator . fresh` (exit 1 means run `readmenator . --rebuild`).
2. Orient: `readmenator-wiki/index.md`; for a question use `readmenator . ask "<question>"` (local = entities + sources, `--global` = community reports).
3. Before editing a file: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md`.
4. After the change: run the tests above, then `readmenator . --rebuild` so the maps, wiki, and this file stay true.
5. End: record decisions, business rules, and gotchas with `readmenator . remember "<note>" --kind decision`.

## 3. Rules and constraints

Declared:
- Every execution path (pytest, CLI, MCP code mode, cron) goes through `testme.api`. No duplicated logic. (`AGENTS.md:14`)
- Deterministic output only: canonical JSON, no timestamps, no absolute paths, no unseeded randomness. (`AGENTS.md:15`)
- Unsupported constructs are rejected with structured diagnostics, never ignored. (`AGENTS.md:16`)
- Tests may only rely on the axioms `propext`, `Classical.choice`, `Quot.sound`. `sorry`, `native_decide` and new axioms are forbidden. (`AGENTS.md:17`)
- Never weaken a law to make it pass, never restrict `requires` to exclude a bug, and never use `sorry` or axioms. (`AGENTS.md:18`)
- Model builtins from CPython's C source and validate them differentially before committing. (`AGENTS.md:19`)
- Local mutation that escapes is rejected; local rebinding is the only rewrite allowed. (`AGENTS.md:20`)
- **Zero Assumption** — No value is assumed. No constant, type, signature, (`CLAUDE.md:20`)
- **Evidence over Intuition** — Every behavioral claim — a constant, an offset, (`CLAUDE.md:28`)
- **Safe by Default** — The unsafe configuration must not be representable in (`CLAUDE.md:34`)
- **Non-Interference** — A component must not break what another component owns. (`CLAUDE.md:41`)
- **Traceability (Immutable Nomenclature)** — Names that encode provenance are (`CLAUDE.md:48`)
- **Extensible by Design** — Code is written for the 100th case, not just the (`CLAUDE.md:54`)
- Apply the full cycle of §3 **in order**: spec → red test → green code → (`CLAUDE.md:267`)
- **Zero Assumption.** When a constant or contract is uncertain, ask for (`CLAUDE.md:272`)
- **Fail closed.** When a safety guarantee (bounds, pointer, ownership, I/O (`CLAUDE.md:277`)
- **Non-Interference.** A component does not break what another owns. Verify the (`CLAUDE.md:281`)
- **Immutable nomenclature.** Keep provenance-encoding names as they are. Do not (`CLAUDE.md:284`)
- Be honest about what is not verified: code that could not be exercised here (`CLAUDE.md:287`)
- Verify that every symbol, flag, and constant exists before recommending it (`CLAUDE.md:291`)
- New commands go in the **build file** (single source of truth), not in stray (`CLAUDE.md:295`)
- **Boyscout mode:** extinguishing technical debt and security failures is never (`CLAUDE.md:298`)
- **Lateral thinking** when the environment demands it (missing dependency, (`CLAUDE.md:303`)
- When unsure between two approaches, prefer the one with the smaller blast (`CLAUDE.md:307`)

Measured baseline:
- Security findings at medium or above: 0 (see `readmenator-agent/SECURITY.md`); do not add new ones.
- Dependency cycles: 1; layer violations: 12 (see `readmenator-agent/GOTCHAS.md`).

## 4. Style norms

Declared:
- English identifiers, comments and docs. (`AGENTS.md:24`)
- No comments in code unless they explain a non-obvious invariant. (`AGENTS.md:25`)
- Structured errors: `{code, message, location, hint}`. (`AGENTS.md:26`)
- Stable exit codes: 0 verified, 1 failed law, 2 unsupported, 3 toolchain, 4 sandbox. (`AGENTS.md:27`)
- **Language and stack:** Python 3.14 for the tool and pytest plugin; Lean 4.36.0 + Lake for the verification runtime; MCP 2.x for code mode. Versions are pinned in `pyproject.toml`, `Lean/lean-toolchain` and `Lean/lakefile.toml`. (`CLAUDE.md:72`)
- **Identifiers and strings in code: English.** Comments explain a non-obvious (`CLAUDE.md:75`)
- **Naming:** consistent prefix or namespace per module. No global mutable state (`CLAUDE.md:78`)
- **Formatting:** whatever the project's formatter enforces, enforced (`CLAUDE.md:81`)
- **Headers / interface definitions:** document the contract — inputs, outputs, (`CLAUDE.md:83`)

Measured baseline:
- py: 44 files, 445 symbols; docstrings on 5% of symbols; functions snake_case (100%); types PascalCase (100%); median file 87 lines, max 877.
- Tests: 19 files under tests; follow the existing naming (e.g. `test_api.py`).

## 5. Minimum deliverables

Declared:
- none declared in instruction files (add them to AGENTS.md or record them in section 7)

Measured baseline:
- Tests pass: `python -m pytest -q`.
- Docstring coverage stays at or above 5%.
- No new security findings at medium or above (current: 0).
- No new dependency cycles (current: 1).
- Files stay under 300 lines where possible (`readmenator . lint`).
- Docs refreshed: `readmenator . --rebuild`, and decisions recorded in section 7.

## 6. Risks to respect

- God nodes (changes ripple widely): `src/testme/api.py`, `src/testme/kernel.py`, `src/testme/mcp/server.py`, `src/testme/cli.py`, `src/testme/sandbox.py`
- Hotspots (complex and central): `src/testme/api.py`, `src/testme/kernel.py`, `src/testme/cfront/__init__.py`, `src/testme/cli.py`, `src/testme/sandbox.py`
- Cycle: `src/testme/api.py` -> `src/testme/kernel.py` -> `src/testme/api.py`
- Full blast radius: `readmenator-agent/GOTCHAS.md`; findings: `readmenator-agent/SECURITY.md`.

## 7. Session log (preserved across rebuilds)

Append with `readmenator . remember "<note>" --kind <kind>` (kinds: business, decision, rule, workflow, style, deliverable, gotcha, todo, note) or the MCP tool `readmenator.remember`. Record business rules, decisions and their reasons, workflow changes, and anything the next session must not rediscover.

<!-- readmenator:memory:notes:begin -->
<!-- readmenator:memory:notes:end -->
