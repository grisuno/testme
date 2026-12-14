# src/testme: cli

src/testme: cli groups 10 files (py) around RunResult, to_json, preflight, add, _environment. Release gate: every front must pass before deploynator releases testme.

```mermaid
graph LR
    scripts["scripts"]
    src["src"]
    tests["tests"]
    scripts -- "calls into" --> src
    tests -- "calls into" --> src
```

## scripts (2.1)

scripts groups 1 files (py) around lean_build, main. Release gate: every front must pass before deploynator releases testme.

## src (2.2)

src groups 6 files (py) around RunResult, to_json, preflight, add, _environment.

## tests (2.3)

tests groups 3 files (py) around test_version, test_help_topic, test_translate_ok, test_translate_rejected, test_verify_prints_receipt.

**Files**:

- scripts/release_gate.py
- src/testme/__main__.py
- src/testme/cli.py
- src/testme/determinism.py
- src/testme/mcp/__main__.py
- src/testme/mcp/server.py
- src/testme/sandbox.py
- tests/test_cli.py
- tests/test_mcp.py
- tests/test_sandbox.py
