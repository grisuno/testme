# Architecture

## Internal Dependencies

- `examples/code_mode.py` -> `src/testme/api.py`
- `src/testme/__init__.py` -> `src/testme/law.py`
- `src/testme/__main__.py` -> `src/testme/cli.py`
- `src/testme/audit/__init__.py` -> `src/testme/api.py`
- `src/testme/cli.py` -> `src/testme/mcp/server.py`
- `src/testme/cli.py` -> `src/testme/sandbox.py`
- `src/testme/emit/__init__.py` -> `src/testme/api.py`
- `src/testme/grounding/__init__.py` -> `src/testme/api.py`
- `src/testme/mcp/__main__.py` -> `src/testme/mcp/server.py`
- `src/testme/mcp/server.py` -> `src/testme/determinism.py`
- `src/testme/mcp/server.py` -> `src/testme/sandbox.py`
- `src/testme/sandbox.py` -> `src/testme/api.py`
- `src/testme/tir/__init__.py` -> `src/testme/api.py`
- `tests/test_cli.py` -> `src/testme/cli.py`
- `tests/test_mcp.py` -> `src/testme/mcp/server.py`
- `tests/test_plugin.py` -> `src/testme/law.py`
- `tests/test_sandbox.py` -> `src/testme/sandbox.py`

## External Imports

- `conftest.py` -> pathlib, sys
- `examples/suma.py` -> testme
- `src/testme/__init__.py` -> testme
- `src/testme/api.py` -> __future__, dataclasses, functools, os, pathlib, platform, shutil, subprocess, testme, testme.audit, testme.grounding, testme.tir, typing
- `src/testme/audit/__init__.py` -> __future__, dataclasses, re, typing
- `src/testme/cli.py` -> __future__, argparse, json, pathlib, testme, typing
- `src/testme/determinism.py` -> __future__, hashlib, json, pathlib, platform, typing, unicodedata
- `src/testme/emit/__init__.py` -> __future__, dataclasses, typing
- `src/testme/grounding/__init__.py` -> __future__, builtins, dataclasses, random, typing
- `src/testme/law.py` -> __future__, dataclasses, inspect, os, pytest, testme, typing
- `src/testme/mcp/server.py` -> __future__, mcp.server.mcpserver, testme, typing
- `src/testme/plugin.py` -> __future__, os, pytest
- `src/testme/sandbox.py` -> __future__, ast, dataclasses, json, os, pathlib, resource, subprocess, sys, tempfile, testme, typing
- `src/testme/tir/__init__.py` -> __future__, ast, typing
- `tests/test_api.py` -> testme
- `tests/test_audit.py` -> testme
- `tests/test_cli.py` -> json
- `tests/test_determinism.py` -> pytest, testme
- `tests/test_grounding.py` -> testme.grounding
- `tests/test_lean_build.py` -> pathlib, pytest, shutil, subprocess
- `tests/test_mcp.py` -> asyncio, json
- `tests/test_plugin.py` -> pytest
