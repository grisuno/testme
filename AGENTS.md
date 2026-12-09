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

<!-- readmenator-agent-kb-link -->
## Project Knowledge Base (MUST read before coding)

Generated offline by [ReadMenator](https://github.com/grisuno/ReadMenator) (zero-token static analysis). Humans: `KNOWLEDGE_BASE.md`.

0. Memory: `cat readmenator-agent/MEMORY.md` (business rules, workflow, constraints, style, done criteria, session log). Record new decisions with `readmenator . remember "<note>" --kind decision`.
1. Freshness: `readmenator . fresh` (exit 1 means stale: run `readmenator . --rebuild`). Without the CLI, compare `git_commit` in `readmenator-agent/MANIFEST.json` with `git log -1`.
2. Orient: `ls *.md readmenator-agent/ readmenator-wiki/`, then read `readmenator-wiki/index.md` (big picture, communities, god nodes).
3. Locate: `grep -n '<keyword>' readmenator-agent/INDEX*.md readmenator-agent/SYMBOLS*.md` before any `glob` over sources; for questions use `readmenator . ask "<question>"` (GraphRAG, `--global` for overviews).
4. Context: `cat readmenator-agent/KB_<subsystem>.md` for the subsystem you touch.
5. Before editing: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md` (blast radius, cycles, findings).

Also: `API*.md` (public functions, one line each), `ARCHITECTURE*.md` (dependency pairs), `recipes/*.md` (grounded task steps). Large docs are paged as `NAME_p2.md`, so always grep with `NAME*.md`.

    pip install readmenator && readmenator . --rebuild
<!-- /readmenator-agent-kb-link -->
