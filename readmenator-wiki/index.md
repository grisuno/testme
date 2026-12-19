# Second Brain

*Last synthesized: 2026-12-19 | 54 files | 5 concept pages | offline, zero tokens*

> Raw sources -> readmenator wiki -> links (Karpathy LLM Wiki Pattern, deterministic).
> Start here, then open one community page. Prefer grep over full reads.

## Vault Overview

The codebase centres on `kernel.py`, `api.py`, `server.py`. Architecturally it is 3 layers, dominant testing (49 files) across 5 import-based communities. Recorded risk surface: 0 security findings and 1 dependency cycles.

Surprising tissue lives between src/testme: kernel, src/testme: __init__, src/testme: cli: 2 extracted cross-community imports and 12 inferred bridges. Follow `connections.json` sorted by strength before refactoring.

Open work clusters around documentation (46% file coverage), 0 security findings, 20 taint paths, and 5 suggested exploration questions in `queries.md`.

## Stats

| Metric | Value |
|--------|-------|
| Files | 54 |
| Symbols | 616 |
| Resolved imports | 51 |
| Languages | py |
| Communities | 5 |
| Doc coverage | 46% (25/54 files) |
| Security findings | 0 |
| Estimated read cost | ~7736 tokens (chars/4, offline so $0) |

## Reading Order

1. Skim Stats and God Nodes below for blast radius.
2. Open the largest community page first, then follow Connections.
3. Use `queries.md` for the next question; log the answer there.

```
grep -rn '<keyword>' index.md community_*.md
readmenator query "<question>" --target testme
```

## Concept Wiki

- [src/testme: kernel (15 files, cohesion 0.82)](./community_0_src_testme_kernel.md)
- [src/testme: __init__ (14 files, cohesion 0.76)](./community_1_src_testme_init.md)
- [src/testme: cli (10 files, cohesion 0.92)](./community_2_src_testme_cli.md)
- [src/testme: law (3 files, cohesion 1.00)](./community_3_src_testme_law.md)
- [orphans (12 files, cohesion 0.00)](./community_4_orphans.md)

## God Nodes

| File | Score |
|------|-------|
| `src/testme/kernel.py` | 36.2 |
| `src/testme/api.py` | 32.2 |
| `src/testme/mcp/server.py` | 12.3 |
| `src/testme/cli.py` | 11.3 |
| `src/testme/sandbox.py` | 8.9 |

## Strongest Connections

- 1 -> 0: depends_on (strength 0.9, EXTRACTED)
- 2 -> 1: depends_on (strength 0.9, EXTRACTED)
- 2 -> 1: bridges (strength 0.5, INFERRED)
- 2 -> 0: bridges (strength 0.5, INFERRED)
- 2 -> 0: bridges (strength 0.5, INFERRED)
- 2 -> 0: bridges (strength 0.5, INFERRED)
- 2 -> 0: bridges (strength 0.5, INFERRED)
- 0 -> 3: shares_context (strength 0.5, INFERRED)
- 0 -> 4: shares_context (strength 0.5, INFERRED)
- 1 -> 3: shares_context (strength 0.5, INFERRED)

## Navigation Tips

- Obsidian Graph View works: every community page links back here.
- `connections.json` is machine-readable for GraphRAG pipelines.
- `REPORT.md` states what was extracted vs inferred and current limits.
- Regenerate offline: `readmenator . --rebuild` (no network, no tokens).
