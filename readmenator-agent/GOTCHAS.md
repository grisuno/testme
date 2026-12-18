# Gotchas

## God Nodes (high connectivity)

These files have the most connections. Changes here have high blast radius.

- `src/testme/api.py` (score: 32.20, imported by 13 files)

## Blast Radius (change impact)

Editing these files can break the listed number of dependents. Run their tests after any change.

- `src/testme/api.py` -- 13 direct, 34 total dependents

## Hotspots (complexity + centrality)

- `src/testme/api.py` -- complexity: 0.9, centrality: 1.0, combined: 1.0
- `scripts/release_gate.py` -- complexity: 0.0, centrality: 0.2, combined: 0.2
- `examples/total.py` -- complexity: 0.1, centrality: 0.0, combined: 0.1
- `examples/suma.py` -- complexity: 0.1, centrality: 0.0, combined: 0.0
- `examples/code_mode.py` -- complexity: 0.0, centrality: 0.0, combined: 0.0

## Dependency Cycles

Circular dependencies. Refactor to break the cycle.

- `src/testme/api.py` -> `src/testme/kernel.py` -> `src/testme/api.py`

## Layer Violations

- `src/testme/audit/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/cfront/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/emit/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/grounding/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/kernel.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/mine/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/propose/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/sandbox.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/tir/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `tests/test_cfront.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
