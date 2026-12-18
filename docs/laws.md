# Writing laws

A law is a pytest test decorated with `@law`:

```python
from testme import law


@law(
    requires="is_int_list(l) and is_int_list(r)",
    ensures="suma(l) + suma(r) == suma(l + r)",
    proof="""simp only [«test_suma_append:requires/2», Outcome.ok.injEq] at requires
obtain ⟨hl, hr⟩ := Value.and_true requires
...""",
)
def test_suma_append(l, r):
    assert suma(l) + suma(r) == suma(l + r)
```

- `requires` is the hypothesis, `ensures` the goal. Both are Python
  expressions over the function parameters, using the modeled builtins.
- The parameters of the test are the universally quantified variables.
- `proof` is Lean tactic code. It proves
  `requires -> ensures`; it cannot restate the theorem.
- The test body is what runs when verification is off (fuzzing in a later
  phase); it should state the same property.

## Statement/proof separation

The theorem statement is generated only by the trusted translator:

```lean
theorem «test_suma_append» (l r : Value)
    (requires : «test_suma_append:requires/2» l r = .ok (.bool true)) :
    «test_suma_append:ensures/2» l r = .ok (.bool true) := by
  <your proof>
```

The proof file cannot redeclare the goal or change the allowlist.

## Rules

- Only `propext`, `Classical.choice` and `Quot.sound` may appear as axioms.
  `sorry`, `admit`, `native_decide` and new axioms are rejected (`testme audit`
  and the kernel audit both check this).
- Tactics only: `run_tac`, `run_cmd`, `run_term_elab` and `elab` are rejected.
- A law with a vacuous `requires` is rejected: if the hypothesis can never hold,
  the theorem proves nothing.
- Never weaken a law to make it pass, and never tighten `requires` to exclude a
  failing input. Fix the code or the model.

## Laws over imported code

A law may name a function the test file imports instead of defining it:

```python
from testme import law
from modules.chain_registry import render_text


@law(requires="True", ensures="render_text(t, {}) == t", proof="...")
def test_render_identity(t):
    ...
```

The closure resolves the import by path from the test file's directory (then
its ancestors and `sys.path`) and translates the imported function together
with its same-module callees, so the law pins the shipped source instead of a
copy. The module is never imported, which keeps resolution deterministic and
side-effect free. Only top-level functions are resolved: a name bound to a
class, a constant or a re-export is rejected as an unknown callable.

## Common proof patterns

- `rfl` when `ensures` reduces definitionally.
- `simp only [«law:requires/N», Outcome.ok.injEq] at requires` then
  `obtain ⟨...⟩ := Value.and_true requires` to unpack a conjunction.
- `simp [«law:ensures/N», fn, Value.*_append, Value.add, Value.beq_refl]` to
  unfold both sides to the same normal form.
- `Value.isIntList_eq_true_of_truthy` plus `Value.isIntList_list` to turn a
  typed hypothesis back into a Python list.

## Finding laws

- `testme propose path.py` proposes `@law` insertions as a diff (never silently
  rewrites a test body); `--write` applies them.
- `testme mine .` mines a ReadMenator graph into law candidates.

Laws get human review: a weak law (one that `length` would also satisfy) proves
fine without catching the bug.
