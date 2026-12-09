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
  - `main` (function, line 35) `def main()`
  - `run` (function, line 28) `def run(code, timeout_s)`
- Depends on: `src/testme/determinism.py`, `src/testme/sandbox.py`
- Imported by: `src/testme/cli.py`, `src/testme/mcp/__main__.py`, `tests/test_mcp.py`
