# Gotchas

## God Nodes (high connectivity)

These files have the most connections. Changes here have high blast radius.

- `src/testme/api.py` (score: 15.50, imported by 6 files)

## Blast Radius (change impact)

Editing these files can break the listed number of dependents. Run their tests after any change.

- `src/testme/api.py` -- 6 direct, 13 total dependents

## Hotspots (complexity + centrality)

- `src/testme/api.py` -- complexity: 1.0, centrality: 1.0, combined: 1.0
- `examples/code_mode.py` -- complexity: 0.0, centrality: 0.1, combined: 0.1
- `examples/suma.py` -- complexity: 0.1, centrality: 0.1, combined: 0.1

## Layer Violations

- `src/testme/audit/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/emit/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/grounding/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/sandbox.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
- `src/testme/tir/__init__.py` (testing) -> `src/testme/api.py` (presentation): testing must not import presentation
