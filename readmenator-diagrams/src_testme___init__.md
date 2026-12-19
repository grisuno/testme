# src/testme: __init__

src/testme: __init__ groups 14 files (py) around TestmeError, __init__, to_json, Location, to_json. translate_c: Parse pure C source into the same TIR as Python, or reject it.

```mermaid
graph LR
    examples["examples"]
    src["src"]
    tests["tests"]
    examples -- "calls into" --> src
    tests -- "calls into" --> src
```

## examples (2.1)

examples groups 1 files (py).

## src (2.2)

src groups 9 files (py) around TestmeError, __init__, to_json, Location, to_json. translate_c: Parse pure C source into the same TIR as Python, or reject it.

## tests (2.3)

tests groups 4 files (py) around test_footer_line_is_english_without_emoji, test_footer_block_is_anchored, test_ensure_footer_appends_when_missing, test_ensure_footer_is_idempotent, test_ensure_footer_wraps_plain_line. Tests for the C front end and the Lean emitter.

**Files**:

- examples/code_mode.py
- src/testme/api.py
- src/testme/audit/__init__.py
- src/testme/badge.py
- src/testme/cfront/__init__.py
- src/testme/emit/__init__.py
- src/testme/grounding/__init__.py
- src/testme/mine/__init__.py
- src/testme/propose/__init__.py
- src/testme/tir/__init__.py
- tests/test_badge.py
- tests/test_cfront.py
- tests/test_cfront_oracle.py
- tests/test_emit.py
