# testme

Formal verification for pure Python functions with pytest and Lean 4: write `requires`/`ensures` laws, run `pytest --testme`, and Lean's kernel checks the universal theorem.

- One core (`testme.api`) and four fronts: pytest plugin, CLI, MCP in code mode, and an agent skill.
- Deterministic by design: canonical JSON, content-addressed cache, pinned toolchains, verifiable receipts.
- Automatable by agent, cron or human through the same execution path.

The full specification lives in [PLAN.md](PLAN.md).

A project courtesy of **LazyOwn Redteam**.

<!-- deploynator-footer -->

---

Deployed with [deploynator](https://github.com/grisuno/deploynator)

<!-- /deploynator-footer -->
