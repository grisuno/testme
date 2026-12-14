# Development and release

## Local loop

```bash
make fast        # pure-Python checks; kernel-backed tests and laws are skipped
make test        # full pytest suite (needs Lean for the kernel tests)
make lean        # lake build in Lean/
make audit       # testme audit on the Lean sources
make verify      # test + lean + audit
```

`make fast` sets `TESTME_DEV_FAST=1` and deselects the `lean` marker. It is a
feedback loop, not a verification: skipped laws are reported as skipped, never
as passed. The kernel is mandatory in CI and in the release gate.

## Release gate

`deploynator.toml` runs, before any release:

1. `python -m pytest -q` -- the full suite, kernel included.
2. `python scripts/release_gate.py` -- CLI front, `lake build`, MCP tool
   surface and a real law verified through the API.

The gate is intentionally strict: there is no skip flag in the release path.

## Release

```bash
deploynator release --type feat --project . "message"
```

Deploynator bumps the version, runs the gate, regenerates docs with
ReadMenator (`readmenator . --rebuild`), commits, tags, creates the GitHub
release, uploads the wheel and sdist to PyPI, and pushes.

## Where documentation comes from

- Hand-written docs: `docs/` and the README topic table.
- Generated knowledge base: `readmenator-agent/`, `readmenator-wiki/`,
  `KNOWLEDGE_BASE.md` (regenerated on every release; the site goes to
  `readmenator-site/`, which is gitignored).
- Freshness check: compare `git_commit` in `readmenator-agent/MANIFEST.json`
  with `git log -1`, or run `readmenator . fresh`.

## Skills

`skills/testme/SKILL.md` teaches code mode; `skills/testme-lean/SKILL.md`
teaches the law workflow. See [skills.md](skills.md).
