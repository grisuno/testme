# CLAUDE.md — Project Working Contract

> **Mission:** testme formally verifies pure Python functions: `requires`/`ensures` laws written as pytest tests become Lean 4 theorems checked by the kernel, with every execution path (pytest, CLI, MCP code mode, cron) flowing through one deterministic SDK.

This file is the working contract for any agent — human or AI — that touches this
repository. **These rules override default behavior.** If a rule conflicts with a
convention read elsewhere, this file wins unless it explicitly defers.

This contract is instantiated for **testme**. `PLAN.md` is the project
specification and `AGENTS.md` is the short agent contract; if they conflict with
this file, this file wins unless it explicitly defers.

---

## 1. The Inviolable Principles

These principles are non-negotiable. They apply to every language, every stack,
every commit.

1. **Zero Assumption** — No value is assumed. No constant, type, signature,
   protocol field, endpoint, flag, or environment variable is invented to make
   code compile or a test pass. If a value is unknown, it is left as a documented
   blocker (`/* FIXME: source needed */` or equivalent) and the code path is
   marked pending. A plausible placeholder is still a placeholder. Every constant
   must have a verifiable source: a spec, a standard, a capture, a disassembly, a
   log, a header, a contract. "Probably" is not a source.

2. **Evidence over Intuition** — Every behavioral claim — a constant, an offset,
   a return value, a side effect, an error code — must be traceable to evidence:
   a test that exercises it, a spec that states it, a standard that defines it, a
   capture that shows it, or a log that proves it. "I think it works that way" is
   not evidence. When evidence is missing, the claim is a blocker, not a fact.

3. **Safe by Default** — The unsafe configuration must not be representable in
   the API. Validation of inputs, bounds on buffers, handling of error returns,
   no unbounded copies, no unchecked casts, no silent swallowing of failures.
   Fail closed: if a guarantee cannot be verified, the operation is rejected. A
   missing check is a bug, not a TODO. The default posture is deny; permission is
   explicit and narrow.

4. **Non-Interference** — A component must not break what another component owns.
   A detector does not claim the resource it detects. A library does not mutate
   state it does not own. A test does not leave side effects for the next test. A
   migration does not lock out existing callers. If two components share a
   boundary, the contract at that boundary is explicit and guarded. Interference
   with a working system is a critical bug.

5. **Traceability (Immutable Nomenclature)** — Names that encode provenance are
   kept one-to-one with their source: a disassembly symbol, a standard field, a
   protocol tag, a spec identifier. They are not renamed to _v2, _New, _Fixed,
   _clean. Renaming severs the link to the evidence and is forbidden. Aesthetic
   preference does not override traceability.

6. **Extensible by Design** — Code is written for the 100th case, not just the
   first. Identifiers are centralized, access is indexed or dispatch-based, APIs
   are generic over the thing they operate on. Adding a new instance of the thing
   the project manages must not require touching a switch statement, a
   hand-rolled serializer, or a copy-pasted handler. If the third addition smells
   like duplication, the abstraction is extracted before the fourth.

**Separation doctrine:** pure logic — math, parsing, encoding, decisions, state
transitions — lives in functions with no I/O and no hidden state. This is the
directly testable surface. Orchestrators — the parts that read files, open
sockets, call frameworks, touch the clock, hit the network — only wire and call
the pure functions. Responsibilities are never mixed. If a function both
computes and talks to the outside world, split it.

---

## 2. Style and Conventions

- **Language and stack:** Python 3.14 for the tool and pytest plugin; Lean 4.36.0 + Lake for the verification runtime; MCP 2.x for code mode. Versions are pinned in `pyproject.toml`, `Lean/lean-toolchain` and `Lean/lakefile.toml`.
  Within a project, the stack is fixed — do not introduce a second language or
  framework mid-stream without a spec that justifies it.
- **Identifiers and strings in code: English.** Comments explain a non-obvious
  *why*, never the *what* the code already says. Documentation (specs, this file,
  README) may be in the team's working language.
- **Naming:** consistent prefix or namespace per module. No global mutable state
  without an explicit, lifecycle-managed singleton. Every acquisition (alloc,
  open, connect, lock) has a named, idempotent releaser.
- **Formatting:** whatever the project's formatter enforces, enforced
  automatically on save and on CI. No manual reformats mixed into logic commits.
- **Headers / interface definitions:** document the contract — inputs, outputs,
  errors, ownership, thread-safety — not the implementation.

---

## 3. Methodology: SDD + Strict TDD + BDD Given-When-Then

For every module, the cycle is inviolable and **in this order**, boyscout mode,
technical-debt extinguisher:

1. **Spec** — `spec/<module>.md`: inputs, outputs, error table, safety
   guarantees, what is explicitly out of scope, and — critically — the **source
   of every constant and assumption** (standard, capture, contract, disassembly).
   Written in Given-When-Then (BDD) form: *Given* a precondition, *When* an
   action, *Then* an observable outcome. The spec is the contract the tests
   enforce and the code fulfills.

2. **Test (red)** — `tests/test_<module>.<ext>` in the project's test framework.
   It must **fail** because no implementation exists yet. Tests target the pure
   functions first (unit, deterministic, no I/O) and the orchestrators second
   (integration, with I/O stubbed or sandboxed). A test that cannot fail is not a
   test — delete it or make it assert something real.

3. **Code (green)** — `src/<module>.<ext>` with the minimum code to pass the
   tests. **No compilable placeholders:** an unknown value is a documented
   blocker, never a fudged constant. If a test cannot be written because a value
   is unknown, the test is marked skip-with-reason and the blocker is recorded;
   the implementation does not pretend.

4. **Refactor** — harden pointers/bounds/ownership, improve legibility, extract
   duplication, without breaking tests. **Refactor is never out of scope.** If
   you see duplicated logic, unify it — this is imperative: seek duplicated logic
   and extinguish it without losing functionality. If you can do in 10 or 1 line
   what you did in 40, do it, as long as it respects the project's design
   principles and loses no functionality and adds no debt. Boyscout mode: if you
   see technical debt, extinguish it without breaking functionality. The same
   applies to security failures and vulnerabilities — their extinction is never
   out of scope.

5. **Validate** —
   - Unit + integration suite green.
   - Static analysis clean (whatever the project uses: linter, type checker,
     dependency scanner).
   - Dynamic analysis clean where applicable (sanitizers for memory/UB, leak
     checker, race detector). Zero leaks, zero UB, zero races before closing.
   - The project's golden/characterization test — the one canonical example
     every contributor knows — must pass. Always.

6. **Fuzz** — every path that takes external input is fuzzed: parsers,
   deserializers, protocol decoders, input validators. The fuzzer runs until it
   finds no crashes, no leaks, no undefined behavior, no assertion failures for a
   meaningful budget. Findings are fixed at the source, not by suppressing the
   fuzzer. New input-taking code ships with a fuzz target.

7. **Document** — **only after** validate and fuzz pass: update the spec, this
   `CLAUDE.md` (blocker resolved, new doctrine, new invariant), the README.
   Documenting before validating is documenting what is not yet true.

**Do not write implementation before spec and test.** Do not advance a phase
until the previous one is green, validated, and (where applicable) fuzzed.

**Test-driven design:** pure logic — math, parsing, encoding, decisions — lives
in pure functions with no I/O (the directly testable surface); orchestrators only
wire and call those pure functions. Design so that the interesting behavior is
the testable behavior.

---

## 4. Technology Stack

> This section is **the only project-specific part that must be filled in**.
> Everything else in this template is stack-neutral. Delete technologies that do
> not apply; add rows that do.

| Component | Technology | Note |
| :-- | :-- | :-- |
| Tool and pytest plugin | Python 3.14 | `requires-python >=3.13`; CI pins 3.14 |
| Verification runtime | Lean 4.36.0 + Lake | pinned in `Lean/lean-toolchain` |
| Agent interface | MCP 2.3 code mode | one tool: `run` |
| Tests | pytest 9 | TDD. `make test`. |
| Static analysis | TIR purity analysis + `testme audit` | CI gate |
| Dynamic analysis | sandboxed code-mode runner | `RLIMIT_AS`, timeout, AST preflight |
| Fuzzing | Hypothesis (M5) | fixed seeds; wired once laws are executable |
| Packaging | setuptools via `pyproject.toml` | `make install`. |

**The Makefile / build script is the single source of truth for commands.**
Wrapper scripts are thin delegators. If a wrapper duplicates build logic it
desynchronizes and becomes debt — unify.

### Hardening

List the compiler/runtime flags the project mandates (bounds checking, stack
protection, fortify, strict warnings-as-errors, etc.). If the language has no
such flags, state the static-analysis gate that substitutes for them.

### Critical blockers (values pending evidence)

Track here any value the project cannot yet source. Each entry: what is unknown,
why it matters, the method to resolve it (disassembly, capture, standard, log),
and the status. **No value in this list is ever filled with a guess.** When
resolved, move it to the resolved log with the evidence link.
```

---

## 5. Build, Hardening, and Verification

- **Build command:** `make install` (Python package) and `make lean` (Lean library).
- **Test command:** `make test`.
- **Static analysis command:** `make audit`.
- **Dynamic analysis command:** `make sandbox`.
- **Fuzz command:** pending M5 (Hypothesis-driven law fuzzing).

Every PR / integration must pass build + test + static analysis clean before
merge. Dynamic analysis and fuzzing are gates for paths that take external input.

The build file is the single source of truth for these commands. If you need a
new command, add it to the build file, not to a stray script.

---

## 6. Repository Structure

```
testme/
├── CLAUDE.md                  # this file
├── AGENTS.md                  # short agent contract
├── PLAN.md                    # specification and phases (acts as spec/)
├── Makefile                   # single source of truth for commands
├── pyproject.toml             # package, entry points, pytest config
├── src/testme/                # SDK, TIR, emitter, CLI, MCP, sandbox, audit
├── Lean/                      # Lean 4 runtime
│   ├── lakefile.toml
│   ├── lean-toolchain
│   ├── Testme/Value.lean
│   └── TestmeTest/
├── tests/                     # pytest suites
├── skills/testme/SKILL.md     # code-mode protocol for agents
└── examples/                  # runnable examples
```

&gt; Adapt to the project&#x27;s real layout. The invariant: spec, src, and tests live
&gt; as first-class siblings, each module present in all three.

---

## 7. Roadmap

&gt; **Status convention:** *closed* = spec + test green + static analysis clean +
&gt; dynamic analysis clean (where applicable) + fuzzed (where applicable). What
&gt; only compiles but could not be exercised is marked **pending validation**, not
&gt; verified.

### 7.1 Current status

| Component | Status | Evidence |
| :-- | :-- | :-- |
| M0 scaffolding | closed | 48 pytest tests passing; `lake build` succeeds on Lean 4.36.0 |
| Kernel verification (`verify`) | pending | structured `unsupported` receipt until M3 |
| Differential grounding | pending | harness tested; Lean evaluators land in M1 |

**Active doctrine decisions** (not evident in the code; do not re-litigate):

- **Fail-closed translation:** unsupported Python constructs are rejected with structured diagnostics, never ignored.

- **One core, four fronts:** pytest, CLI, MCP code mode and cron all call `testme.api`; no front reimplements logic.

- **No fake proofs:** without a pinned toolchain the receipt says `toolchain_missing`, never `verified`.

### 7.2 Closed milestones

- **M0 scaffolding:** package, SDK, sandbox, single-tool MCP server, CLI, pytest plugin, TIR purity analysis, axiom audit, Lean `Value`/`Outcome` runtime skeleton. Evidence: 48 tests green and the Lean library builds.

### 7.3 Roadmap — to cross

- **M1:** model 10 int/bool builtins in Lean and validate them differentially against CPython (≥1000 inputs each, fixed seed).

**Ongoing background:** fuzzing of input paths; static/dynamic analysis hygiene;
documentation post-validation; continuous boyscout-mode debt extinction.

---

## 8. Rules for the Assistant (AI)

- Apply the full cycle of §3 **in order**: spec → red test → green code →
  refactor → validate (suite + static + dynamic) → fuzz → document. Do not skip
  steps, do not front-run implementation without spec + test, and do not
  document before validating and fuzzing.

- **Zero Assumption.** When a constant or contract is uncertain, ask for
  evidence with a directed question (inverse-Socratic: &quot;in the source of truth,
  go to X, follow the reference to Y, copy the value at Z&quot;). Never invent a
  value to unblock yourself.

- **Fail closed.** When a safety guarantee (bounds, pointer, ownership, I/O
  error) is in doubt, reject the operation; never weaken a guarantee for
  convenience. Missing validation is a bug, not a TODO.

- **Non-Interference.** A component does not break what another owns. Verify the
  boundary contract before touching a shared resource.

- **Immutable nomenclature.** Keep provenance-encoding names as they are. Do not
  rename &quot;to improve.&quot; Traceability is a requirement.

- Be honest about what is not verified: code that could not be exercised here
  (real I/O, hardware, network, production environment) is marked pending
  validation, not verified.

- Verify that every symbol, flag, and constant exists before recommending it
  (read the source, run the tool, check the standard). Do not rely on recall for
  specifics.

- New commands go in the **build file** (single source of truth), not in stray
  scripts that desynchronize (see §5).

- **Boyscout mode:** extinguishing technical debt and security failures is never
  out of scope, always without losing functionality. Seek and extinguish
  duplicated logic. If 40 lines can be 10 or 1 without losing functionality or
  adding debt, do it.

- **Lateral thinking** when the environment demands it (missing dependency,
  unsupported platform, unusual constraint). Document the non-obvious solution in
  the spec so the next agent does not re-derive it.

- When unsure between two approaches, prefer the one with the smaller blast
  radius and the more testable surface. State the trade-off; do not silently
  pick.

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
