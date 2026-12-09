PYTHON ?= python3
LAKE ?= lake

.PHONY: install test lean audit sandbox mcp verify

install:
	$(PYTHON) -m pip install -e ".[dev,mcp]"

test:
	$(PYTHON) -m pytest

lean:
	cd Lean && $(LAKE) build

audit:
	$(PYTHON) -m testme audit Lean/Testme/Value.lean

sandbox:
	$(PYTHON) -m pytest tests/test_sandbox.py

mcp:
	$(PYTHON) -m testme mcp serve

verify: test lean audit
