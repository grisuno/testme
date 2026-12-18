# src/testme: kernel

src/testme: kernel groups 14 files (py) around KernelResult, to_json, exit_code, find_lake, lean_project_dir. Run generated Lean through the kernel and audit the axioms it used.

```mermaid
graph LR
    src["src"]
    tests["tests"]
    tests -- "calls into" --> src
```

## src (2.1)

src groups 1 files (py) around KernelResult, to_json, exit_code, find_lake, lean_project_dir. Run generated Lean through the kernel and audit the axioms it used.

## tests (2.2)

tests groups 13 files (py) around test_suma_append_verifies, test_sum_empty_verifies, test_buggy_suma_fails_the_law_without_weakening_it, test_total_loop_verifies, test_sum_all_dynamic_loop_verifies. The MVP of PLAN.md M3: the example laws really verify.

**Files**:

- src/testme/kernel.py
- tests/test_examples.py
- tests/test_exceptions.py
- tests/test_floats.py
- tests/test_grounding.py
- tests/test_items.py
- tests/test_json.py
- tests/test_kernel.py
- tests/test_loops.py
- tests/test_nested.py
- tests/test_objects.py
- tests/test_redteam.py
- tests/test_resolve.py
- tests/test_strings.py
