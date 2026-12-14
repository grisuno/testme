# testme

Formal verification for pure Python (and a closed C subset) with pytest and
Lean 4: write `requires`/`ensures` laws next to your code and
`pytest --testme` translates the code to Lean, where the kernel checks the
universal theorem. Anything outside the subset is rejected with a structured
diagnostic, never ignored.

- One core (`testme.api`) and four fronts: pytest plugin, CLI, MCP in code
  mode, and agent skills.
- Deterministic by design: canonical JSON, content hashes, pinned toolchains,
  verifiable receipts.
- The C front end lowers C into the same TIR as Python, so a port and its
  original can be compared in the same model.

```bash
pip install testme_lean   # import testme; needs elan + Lean 4
```

```python
from testme import law


def suma(xs):
    return sum(xs)


@law(requires="True", ensures="suma([]) == 0", proof="rfl")
def test_sum_empty():
    assert suma([]) == 0
```

```bash
pytest --testme
```

## Topics

| Topic | Documentation |
| --- | --- |
| Install, first law, first receipt | [docs/quickstart.md](docs/quickstart.md) |
| Python subset: what is accepted and what is rejected | [docs/python-subset.md](docs/python-subset.md) |
| Writing `requires`/`ensures` laws and Lean proofs | [docs/laws.md](docs/laws.md) |
| The C front end and its integer semantics | [docs/c-frontend.md](docs/c-frontend.md) |
| Differential grounding of builtins against CPython | [docs/grounding.md](docs/grounding.md) |
| Trust model, kernel sandbox and code-mode sandbox | [docs/trust-model.md](docs/trust-model.md) |
| CLI reference and exit codes | [docs/cli.md](docs/cli.md) |
| pytest plugin, markers and environment variables | [docs/pytest-plugin.md](docs/pytest-plugin.md) |
| MCP code mode (`run` tool, SDK surface) | [docs/mcp-code-mode.md](docs/mcp-code-mode.md) |
| Receipts, hashes and the verification cache | [docs/receipts-and-cache.md](docs/receipts-and-cache.md) |
| Architecture and invariants | [docs/architecture.md](docs/architecture.md) |
| Local dev loop, release gate, deploynator + readmenator | [docs/development.md](docs/development.md) |
| Agent skills shipped with the repo | [docs/skills.md](docs/skills.md) |

The full specification lives in [PLAN.md](PLAN.md); agent rules in [AGENTS.md](AGENTS.md).

A project courtesy of **LazyOwn Redteam**.

<!-- deploynator-footer -->

---

Deployed with [deploynator](https://github.com/grisuno/deploynator)

<!-- /deploynator-footer -->
<!-- testme-footer -->

---

Tested with [TestMe](https://github.com/grisuno/testme)

<!-- /testme-footer -->

<!-- readmenator-kb-link -->
## Knowledge Base

This project has been analyzed by [ReadMenator](https://github.com/grisuno/ReadMenator),
a zero-token polyglot static analysis tool. Regenerate with
`pip install readmenator && readmenator . --rebuild`. Analysis outputs:

- **[KNOWLEDGE_BASE.md](./KNOWLEDGE_BASE.md)** -- Full architecture reference with all
  classes, functions, imports, dependency graphs, UML class diagrams, security
  audit findings, community analysis, taint paths, hotspots, cycles, and more.
- **[readmenator-agent/](./readmenator-agent/)** -- Agent-friendly, grep-optimized index.
  - `INDEX.md` -- Quick reference: what each file does
  - `SYMBOLS.md` -- Every symbol with file:line
  - `ARCHITECTURE.md` -- Internal dependency pairs + external imports
  - `API.md` -- Public function contracts
  - `GOTCHAS.md` -- Change warnings (blast radius, cycles, hotspots)
  - `SECURITY.md` -- Findings by severity with fix hints
  - `MEMORY.md` -- Rules, workflow, style, deliverables, session log
  - `MANIFEST.json` -- Freshness (git_commit + source_fingerprint) + read order
  - `KB_<subsystem>.md` -- Per-subsystem context
  - `recipes/*.md` -- Grounded task guides (add-function, fix-cycle, ...)
- **[readmenator-wiki/](./readmenator-wiki/)** -- Navigable wiki (start here for the big picture).
  - `index.md` -- Entry point: overview, reading order, god nodes, connections
  - `community_*.md` -- One synthesis page per code community
  - `connections.json` -- Typed bridges between communities
  - `queries.md` -- Suggested questions + answer log
  - `REPORT.md` -- Honest audit: coverage, confidence, limits
- **[readmenator-graphrag/](./readmenator-graphrag/)** -- Zero-token GraphRAG index.
  - `index.json` + `REPORTS.md` -- Query with `readmenator . ask "<question>"`
- **[readmenator-apidocs/](./readmenator-apidocs/)** -- API reference (Sphinx/Doxygen style).
  - `index.md` + `modules/*.md` -- Signatures, parameters, returns, raises, examples, call graphs
  - `architecture.md` -- Tiered architecture + execution flows (control flow, call tree, sequence)
  - `classes.md`, `genindex.md`, `COVERAGE.md` -- Hierarchy, A-Z index, doc coverage + warnings
  - `index.html` + `api/` -- Offline searchable browser and machine-readable model (`api/index.json`, `api/modules/*.jsonl` one entity per line)
- **[readmenator-maps/](./readmenator-maps/)** -- Interactive gallery (`index.html`).
  - 5 system maps: architecture, workflow, sequence, dataflow, lifecycle
  - `graph-force.html` -- Force-graph explorer (2D/3D, reach, paths, lenses)
  - `graph-bundle.html` -- Edge bundle explorer (circle + sphere)
  - `components.html` -- Component diagrams
- **[readmenator-site/](./readmenator-site/)** -- Static site (GitHub Pages ready).
  - Gallery copy + `llms.txt` (agent entry point) + `md/` docs + video
- **[readmenator-diagrams/](./readmenator-diagrams/)** -- Component diagrams.
  - `analysis.json` + `graph LR` markdown + per-component pages + `index.html`
- **[readmenator-rules/](./readmenator-rules/)** -- Suggested Semgrep rules (`*.yml`),
  `yara_rules.yar` (YARA-lite) + `exclusions.yaml` (false-positive blocklist)
- **[readmenator.mp4](./readmenator.mp4)** -- Cinematic synthwave overview video
- **[.cursorrules](./.cursorrules)** -- Generated AI assistant rules
- **[readmenator_audit.sarif](./readmenator_audit.sarif)** -- SARIF v2.1.0 audit (when security scan is on)

Cache (`.readmenator_cache/`), packaged agent skills (`.claude/skills/`), and the
GitHub wiki mirror are also produced on `run`/`--rebuild`.

AI agents: Read `readmenator-wiki/index.md` first for the big picture, then `readmenator-agent/INDEX.md` for grep-friendly lookup.
Developers: Read `KNOWLEDGE_BASE.md` for full architecture reference, open `readmenator-maps/index.html` for the visual gallery.
<!-- /readmenator-kb-link -->

