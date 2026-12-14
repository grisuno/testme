# Recipe: Fix a Dependency Cycle

Target cycle: `src/testme/api.py` -> `src/testme/kernel.py` -> `src/testme/api.py`

1. Read the imports between these files: `grep -n '^import\|^from\|#include' src/testme/api.py`, `grep -n '^import\|^from\|#include' src/testme/kernel.py`
2. Move the shared symbols into a new leaf module both sides import
3. Verify: `readmenator . && grep -c 'Dependency Cycles' readmenator-agent/GOTCHAS.md`
