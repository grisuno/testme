# src/testme/grounding

src/testme/grounding groups 7 files (py) around KernelResult, to_json, exit_code, find_lake, lean_project_dir. Run generated Lean through the kernel and audit the axioms it used.

```mermaid
graph LR
    src["src"]
    tests["tests"]
    tests -- "calls into" --> src
```

## src (3.1)

src groups 2 files (py) around KernelResult, to_json, exit_code, find_lake, lean_project_dir. Run generated Lean through the kernel and audit the axioms it used.

## tests (3.2)

tests groups 5 files (py) around clang_outputs, lean_outputs, test_clamp_matches_clang, test_unsigned_char_wraps_like_clang, test_signed_char_wraps_like_clang. Differential oracle: the Lean model of C must agree with clang's output.  clang is...

**Files**:

- src/testme/grounding/__init__.py
- src/testme/kernel.py
- tests/test_cfront_oracle.py
- tests/test_examples.py
- tests/test_grounding.py
- tests/test_kernel.py
- tests/test_redteam.py
