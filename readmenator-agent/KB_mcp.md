# Subsystem: mcp

## src/testme/mcp/__init__.py
- Layer: testing
- Language: py

## src/testme/mcp/__main__.py
- Layer: testing
- Language: py
- Depends on: `src/testme/mcp/server.py`

## src/testme/mcp/server.py
- Layer: testing
- Language: py
- Symbols:
  - `build_server` (function, line 10) `def build_server()`
  - `main` (function, line 36) `def main()`
  - `run` (function, line 29) `def run(code, timeout_s)`
- Depends on: `src/testme/determinism.py`, `src/testme/sandbox.py`
- Imported by: `scripts/release_gate.py`, `src/testme/cli.py`, `src/testme/mcp/__main__.py`, `tests/test_mcp.py`
