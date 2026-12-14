# Differential grounding

The Lean model of a builtin is only a claim until it is compared with CPython.
Grounding is that comparison: generate inputs, run them in real CPython and in
the Lean model, and require the same value **and** the same exception type.

```bash
testme ground sum -n 1000 --seed 0
testme ground len -n 2000
```

or from the SDK:

```python
import testme.api as tm

report = tm.ground("sum", n=1000, seed=0)
tm.emit(report.to_json())
```

## Rules

- Model builtins from CPython's C source (`Objects/`, `Python/bltinmodule.c`),
  not from the docs alone.
- Each builtin has a generator of edge cases (empty, negative, huge,
  nested, Unicode, missing keys, out-of-range slices) plus random cases from a
  fixed seed.
- Compare the outcome, including the exception class (`ValueError`,
  `TypeError`, `IndexError`, `KeyError`, `ZeroDivisionError`, ...).
- If CPython itself is buggy: find the upstream issue, model the intended
  behavior, cite it in the docstring and tests, and tell the human.
- A new builtin is not done until its Lean evaluator, its CPython generator and
  its differential tests exist and the suite is green.

## Adding a builtin

1. Add the Lean definition in `Lean/Testme/` (structural recursion or fuel).
2. Add the CPython generator to `src/testme/grounding/` (`GENERATORS`).
3. Add the Lean evaluator to `LEAN_EVALUATORS` when the builtin is computable
   in Lean.
4. Run the grounding harness and the pytest suite; commit only when both agree.

Grounding is empirical; it complements, never replaces, the kernel proof.
