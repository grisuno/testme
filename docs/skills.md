# Agent skills

The repo ships two skills. They teach an agent the SDK and the workflow; they
never reimplement logic.

| Skill | Load it when | What it does |
| --- | --- | --- |
| `skills/testme/SKILL.md` | using code mode, the `run` MCP tool or `testme run` | protocol (`tm.help()` -> calls -> `tm.emit`), common flows, sandbox limits |
| `skills/testme-lean/SKILL.md` | formalizing a pure Python/C function: laws, grounding, proofs, receipts | spec-first flow, grounding, `@law`, verification, integration |

## Flow

1. `skills/testme-lean`: specify, ground, translate, verify, quote the receipt.
2. `skills/testme`: execute the SDK calls in code mode when an MCP session is
   available.
3. After a green gate and release: ReadMenator regenerates the knowledge base;
   agents read `readmenator-wiki/index.md` and `readmenator-agent/INDEX.md`
   before touching code.

## Conventions for skills

- English, no emojis.
- Every claim in a skill must be executable: cite the command or the SDK call.
- Skills never weaken the invariants: no `sorry`, no axiom tricks, no
  "temporarily disable the kernel".
