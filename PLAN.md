# Master plan: `testme`

Executable specification for a coding agent. `testme` formally verifies pure Python functions: `requires`/`ensures` laws written as pytest tests are translated into universal Lean 4 theorems and checked by the kernel. v1 = a pure, closed subset of Python, with explicit fail-closed rejection of every unsupported construct.

A project courtesy of **LazyOwn Redteam**.

---

## 0. Scope warning (read first)

Python has no stable core IR, its runtime is written in C, and its data is mutable. Therefore:

- **v1 = a pure, closed subset of Python**, with explicit rejection of anything unsupported.
- The agent delivers incremental value per phase; every phase has verifiable acceptance criteria.
- **Humans review the laws; the agent writes the tests.** A weak law (e.g. `sum(l)+sum(r)==sum(l++r)`, which `length` also satisfies) proves fine without catching the bug.

## 1. Goal and non-goals

**Goal.** A `testme` package with a pytest plugin that lets you write:

```python
@law(requires="is_int_list(l) and is_int_list(r)",
     ensures="suma(l) + suma(r) == suma(l + r)",
     proof=Path("proofs/suma_append.lean").read_text())
def test_suma_append(l, r): ...
```

and, on `pytest --testme`, translates the function and its dependencies to Lean, states `∀ l r, requires → ensures`, and checks it with the kernel. `requires` is the hypothesis, `ensures` is the goal.

**v1 non-goals (reject during translation, do not ignore):** I/O, sockets, class inheritance, generators, `async`, threads/processes, `eval`/`exec`, monkeypatching, C extensions, metaclasses, `float` (later phase), shared mutation. Nothing involving external systems can be verified.

## 2. Guiding principle: one core, four fronts

```
                    ┌────────────────────────────┐
                    │    testme.api (typed SDK)   │  ← single source of truth
                    └────────────┬───────────────┘
        ┌───────────────┬────────┴────────┬──────────────────┐
   pytest plugin      CLI             MCP code mode      skill/agent
   (@law, --testme)  (verify/ground/   (1 tool: run)    (SKILL.md teaches
                      audit/exec)                        the SDK, not 50 tools)
```

Rule: no front reimplements logic; all call the SDK. `testme exec -f s.py` (human/cron) and the MCP `run` tool (agent) share **the same runner and sandbox**: same input, same output.

## 3. Determinism (first-class requirement)

- Canonical JSON: sorted keys, no floats in v1, NFC Unicode, versioned schema (`testme.receipt/v1`).
- Content addressing: SHA-256 of sources + dependency closure + law + proof + toolchain + CPython version = cache key.
- Pins recorded in the lockfile and in every receipt: Python runtime 3.14.x, stable Lean 4 pinned in `lakefile.toml` + `lake-manifest.json`.
- Total ordering everywhere: `dict` = list of pairs (insertion order), `set` = canonical sorted form.
- No timestamps or absolute paths in output; injectable clock only in receipts, disabled by default.
- Fixed Hypothesis seeds by default; same seeds → same cases.
- Stable exit codes: `0` verified, `1` failed law, `2` unsupported construct, `3` toolchain error, `4` sandbox violation.
- Structured errors always: `{code, message, location:{file,line,col}, hint}`; never free text alone.

## 4. MCP in code mode

- **One tool only**: `run({code, timeout_s?, fuel?})`. The agent writes a Python script against `testme.api`; the server runs it in the sandbox and returns `{ok, emitted, stdout, error?, receipt?}`.
- SDK (stable surface, self-documented via `tm.help()`):

```python
tm.translate(source | path, module=...) -> TranslationResult
tm.verify(law=Law(...), proof=...)       -> VerifyResult
tm.check_axioms(lean_src)                -> AxiomReport
tm.ground(builtin, n=1000, seed=0)       -> GroundingReport
tm.cache.stats() / .invalidate() / .key(...)
tm.report(receipt_json)                  -> human summary
tm.export(name)                         -> term for TESTME_EXPORT
tm.emit(obj)                            -> canonical script output
```

- Script protocol: `tm.emit()` sets the result; logs go to stderr; the server returns canonical JSON only.
- Sandbox v1: subprocess with `RLIMIT_AS`, timeout and output cap; restricted cwd; deny-by-default AST preflight (allowed imports: `testme.api` + a pure stdlib subset); no writes outside tmp; network blocked (v1 documents the limit; bwrap/nsjail optional in M6).
- Determinism: within limits the result is reproducible; timeout/fuel exhaustion → `exhausted`, never confused with a failed law.
- The `skills/testme/SKILL.md` skill teaches the flow: `tm.help()` → translate → verify → read receipt → iterate. It works with any agent, not one specific product.

## 5. Lean runtime model (`Lean/Testme/`)

### 5.1 Values

```lean
inductive Value where
  | none
  | bool   (b : Bool)
  | int    (i : Int)                      -- arbitrary precision
  | str    (cs : List Char)               -- Unicode code points
  | bytes  (bs : List UInt8)
  | tuple  (xs : List Value)
  | list   (xs : List Value)              -- immutable in the pure subset
  | dict   (kvs : List (Value × Value))   -- insertion order (Python ≥3.7)
  | fset   (xs : List Value)              -- frozenset in canonical sorted form
```

Documented and tested semantic decisions:

1. **`dict` preserves insertion order**: list of pairs, not an abstract map.
2. **`set` has unspecified iteration order**: laws must not depend on it; "marked" variants that exhaust the computation when a builtin exposes more than equality of an opaque value.
3. **`str` as `List Char`** (code points), not Lean's UTF-8 `String`; methods are modeled over code points.
4. **CPython recursion limit** (`RecursionError`, ~1000 frames): modeled as `exc`, divergence recorded in docstring and tests.

### 5.2 Result and totality

```lean
inductive Outcome where
  | ok (v : Value) | exc (e : PyExc) | exhausted
```

Every translated function returns `Outcome`. Proving an `ensures` also proves the computation returns for every admissible input (totality). Modeled exceptions (`IndexError`, `KeyError`, `ZeroDivisionError`, `TypeError`, …) are part of the result, not the metalanguage.

### 5.3 Built-ins

- Model from CPython's source (`Objects/`, `Python/bltinmodule.c`), not just the docs.
- Every public executable built-in corresponds to a real Python function; helpers live in `Testme.*` modules, never in modules that imitate the stdlib.
- Define by **structural recursion or fuel**: the kernel only reduces well-founded recursion over a `Nat` measure; bodies must be unfoldable by the kernel to evaluate translated programs.
- v1 catalog (~35 functions): `len, range, sum, min, max, abs, divmod, pow(int), sorted, reversed, enumerate, zip, map, filter, any, all, isinstance` (over modeled types), arithmetic/logical/comparison operators, local `list.append`, indexing, slicing, `str.split/join/strip/upper/lower/startswith/endswith/find/replace`, `dict.get/keys/values/items`, `in`, concatenation.

## 6. Translation pipeline

```
.py source ──ast.parse──▶ AST ──normalize──▶ TIR (JSON) ──emitter──▶ .lean
                              │
                              ├─ dependency closure (imports, topological)
                              ├─ purity analysis (fail-closed rejection)
                              └─ desugaring: for→recursion, comprehensions→folds,
                                 assignments→let, local mutation→functional rebinding
```

- **TIR**: small lambda-calculus-like IR with `Const, Var, Lam, App, Let, If, Match, BinOp, Call, Raise, Loop`. Stable JSON for golden fixtures (regenerable JSON+Lean).
- **Names**: mangled identifiers `«module.func/arity»`.
- **Induction principles**: generate `«f/n».induct` for every recursive function.
- **Import cycles**: v1 rejects them with a report of the cycle's modules.
- **Cutoff**: drop dependencies the inputs provably never reach.
- **Local mutation**: `xs.append(...)` on a local, non-escaping container compiles to rebinding; escaping aliasing is rejected.

## 7. pytest plugin

- `@law(requires=..., ensures=..., proof=...)` on functions whose parameters are the universally quantified variables; alternative: `laws("group")` context manager.
- Each law group registers as **one pytest item**; `pytest --testme` verifies, `pytest -m laws` selects.
- **Cache** by content hash: sources + dependency closure + law + proof + Lean version + CPython version. Env vars: `TESTME_DEBUG=lean` (dump generated .lean and timings), `TESTME_CACHE=0`, `TESTME_EXPORT`.
- **Derived fuzzing**: each law also generates a Hypothesis test that filters by `requires` and runs the real code.
- Orchestration: `lake env lean` per subprocess (or LeanInteract as the Python–Lean interface); per-law report: verified / failed / unsupported construct.

**Generated theorem shape** (trusted translator only):

```lean
theorem «suma_append» (l r : Value)
    (requires : «suma_append:requires/2» l r = .ok (.bool true)) :
    «suma_append:ensures/2» l r = .ok (.bool true) := by
  <user/agent proof>
```

## 8. TCB and security

1. **Axiom allowlist**: only `propext`, `Classical.choice`, `Quot.sound`; reject `sorry`, `native_decide` and new axioms. Per-declaration audit in CI.
2. **Statement–proof separation**: only the translator generates the theorem statement; the user proof file cannot redeclare the goal.
3. **Deny-by-default syntax preflight** on user Lean: forbid `#eval`, `run_cmd`, `initialize`, `@[implemented_by]`, `@[extern]`, `axiom`, `import all` of runtime internals.
4. **Elaboration sandbox**: subprocess without network, restricted FS.
5. **Multi-kernel**: export proof terms and recheck with independent Lean verifiers.
6. **JSON receipt** per verification: source hashes, CPython version, Lean toolchain, laws, axioms used, result.
7. **Differential grounding** (§9) + model mutation testing to avoid self-confirming loops.

## 9. Differential grounding against CPython (mandatory before every builtin commit)

1. Generate inputs with Hypothesis: edge cases (0, negatives, huge ints, empty/nested lists, Unicode strings, missing keys, out-of-range slices) + random ones.
2. Run the same inputs in real CPython and in the Lean model (`lake env lean` evaluation).
3. Compare value **and exception type**; ≥1000 inputs per builtin in CI, fixed seed.
4. If CPython has a bug: find the upstream issue, model the intended behavior, cite it in docstring and tests, and tell the human.

## 10. Repository layout

```
testme/
├── AGENTS.md                    # agent rules
├── PLAN.md                      # this document
├── README.md
├── pyproject.toml               # testme package + pytest11 entry point
├── src/testme/
│   ├── api.py                   # SDK: single source of truth
│   ├── determinism.py           # canonical json, hashing, injectable clock
│   ├── tir/                     # AST→TIR, purity, closure, desugaring
│   ├── emit/                    # TIR→Lean, names, .induct
│   ├── plugin.py                # pytest hooks, @law, cache, reports
│   ├── cli.py                   # verify/ground/audit/exec/mcp serve
│   ├── mcp/server.py            # code mode: 1 tool `run`
│   ├── sandbox.py               # AST preflight + limits
│   ├── grounding/               # CPython↔Lean differential
│   └── audit/                   # axioms, preflight, receipt, export
├── Lean/
│   ├── lakefile.toml
│   ├── Testme.lean
│   ├── Testme/Value.lean        # Value, Outcome, PyExc, comparison, monad
│   ├── Testme/Builtins/         # modeled builtins
│   └── TestmeTest/              # runtime tests, public API, axiom audit
├── skills/testme/SKILL.md       # teaches the code-mode protocol
├── tests/{fixtures/translations, grounding}/
└── examples/                    # suma, reverse, sorted, roundtrip
```

## 11. Phases and acceptance criteria

| Phase | Content | Acceptance (verifiable) | Estimate* |
|---|---|---|---|
| **M0** | Scaffolding and contract: SDK stub, CLI, MCP `run`, determinism, pins, CI, `AGENTS.md` | `lake build` and `pytest` green; `tm.help()` over MCP stdio returns canonical JSON; receipt v1 validated by schema; axiom audit in CI | 2–3 days |
| **M1** | `Value`, `Outcome`, 10 int/bool builtins + differential | ≥1000 inputs/builtin without divergence; runtime tests with the kernel | 1–2 wks |
| **M2** | AST→TIR→Lean translator for pure recursive functions; fixtures; `.induct` | Golden fixtures regenerable; generated Lean elaborates; 20 forbidden constructs rejected with structured errors | 2–3 wks |
| **M3** | pytest plugin: `@law`, theorem generation, cache, report | **MVP**: `pytest --testme` verifies `sum_empty` and `sum_append` with real proofs; cache invalidates on source change; MCP `run` reproduces CLI output | 1–2 wks |
| **M4** | list/str/dict/tuple, slicing, comprehensions, `sorted` | Laws: `reverse(reverse(xs))==xs`, `sorted` idempotence, `len(l+r)==len(l)+len(r)` | 2–3 wks |
| **M5** | Modeled exceptions, local `try/except`, totality, derived Hypothesis fuzzing | Roundtrip law of a pure encoder; a law that **fails** on a buggy implementation (without weakening it) | 1–2 wks |
| **M6** | TCB hardening: preflight, sandbox, statement–proof separation, multi-kernel, receipt | Internal red team: 10 attacks (axiom smuggle, `implemented_by`, redeclared goal, sandbox escape…) fail closed | 1–2 wks |
| **M7** | Full MCP code mode + skill + CLI + receipts + `cutoff` | Same script through MCP, CLI and pytest yields an identical receipt; the skill takes an agent from zero to a verified law | 1–2 wks |
| **M8** | Docs, 5 examples, performance, API snapshot | Timings measured; SDK snapshot; code-mode protocol docs | 1 wk |
| Future | float (opaque rounding), dataclasses, higher-order, generators, concurrency (LTS + sleep sets) | — | months |

*Estimates for agent + human review work. Useful MVP: **M0–M3**.

**Golden rule for the agent**: when investigating a bug, state the general expected property and let verification fail on the faulty implementation; **never** replace the law with one that passes, never restrict `requires` to exclude the bug, never use `sorry`/axioms to make it pass.

## 12. Risk register

| Risk | Mitigation |
|---|---|
| Semantic fidelity to CPython (C runtime, no official spec) | Mandatory differential grounding; version pin; model from C source |
| `dict`/`set` ordering, Unicode, recursion limit | Explicit decisions §5.1; marked variants; documented divergences |
| Kernel performance evaluating the model | Structural recursion, exposed bodies, avoid `opaque` on the executable path; profiler |
| Test maintenance when code changes | Shallow embedding ties tests to code shape; agents re-pair tests; blocking CI |
| Weak or vacuous laws | Mandatory human review of `requires`/`ensures`; vacuity detector; derived fuzzing |
| Self-confirming agent loop | External grounding + model mutation testing + TCB red team |
| Insufficient MCP sandbox | Preflight + limits + optional bwrap; red team in M6 |

## 13. Master prompt for the agent

> Execute `PLAN.md` to build `testme`, a formal verifier for Python with pytest and Lean 4. Permanent rules: (1) work through phases M0→M8 in order, never advance without green CI; (2) pin the Python runtime to 3.14.x and the Lean version in `lakefile.toml` + `lake-manifest.json`; (3) model every builtin from CPython's source and validate it differentially against CPython (≥1000 inputs, including errors, fixed seed) before committing; (4) tests may only use the axioms `propext`, `Classical.choice`, `Quot.sound`; `sorry`, `native_decide` and new axioms are forbidden; (5) never weaken a law to make it pass; concrete counterexamples go into ordinary tests; (6) every unsupported construct is rejected with an explicit error, never ignored; (7) stop for human review of the laws (`requires`/`ensures`) before M3 and M5; (8) every execution path (pytest, CLI, MCP code mode, cron) goes through the `testme.api` SDK, with no duplicated logic. First deliverable: complete M0 and the M1 skeleton with `Value`, `Outcome` and the first 10 differentially validated builtins.
