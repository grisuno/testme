# orphans

*Community 4 | 12 files | cohesion 0.00*

## Definition

This community groups 12 file(s) rooted at `tests` with dominant language py (cohesion 0.00). Central symbols: `ImportedName`, `_ModuleState`, `_by_name`, `_closure_order`, `_definitions`, `_external_roots`, `_graph`, `_lake`. Core file: `tests/test_api.py` (38 symbols). Documented purpose: Resolve imported names in a law's closure to their module source.  A law lives in a test file but names the function under test through an import. The translato.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `conftest.py` | py | testing | 0 | no |
| `examples/suma.py` | py | utility | 3 | no |
| `examples/total.py` | py | utility | 6 | no |
| `src/testme/mcp/__init__.py` | py | testing | 0 | no |
| `src/testme/plugin.py` | py | testing | 7 | no |
| `src/testme/resolve.py` | py | testing | 23 | yes |
| `tests/test_api.py` | py | testing | 38 | no |
| `tests/test_audit.py` | py | testing | 7 | no |
| `tests/test_determinism.py` | py | testing | 5 | no |
| `tests/test_lean_build.py` | py | testing | 2 | no |
| `tests/test_mine.py` | py | testing | 10 | yes |
| `tests/test_propose.py` | py | testing | 12 | yes |

## Key Symbols

- `suma` (function, `examples/suma.py:4`) `def suma(xs)`
- `test_suma_append` (function, `examples/suma.py:19`) `def test_suma_append(l, r)`
- `test_sum_empty` (function, `examples/suma.py:24`) `def test_sum_empty()`
- `total` (function, `examples/total.py:4`) `def total()`
- `test_total` (function, `examples/total.py:12`) `def test_total()`
- `sum_all` (function, `examples/total.py:16`) `def sum_all(xs)`
- `test_sum_all` (function, `examples/total.py:28`) `def test_sum_all()`
- `countdown` (function, `examples/total.py:32`) `def countdown(n)`
- `test_countdown` (function, `examples/total.py:43`) `def test_countdown()`
- `pytest_addoption` (function, `src/testme/plugin.py:10`) `def pytest_addoption(parser)`
- `pytest_configure` (function, `src/testme/plugin.py:26`) `def pytest_configure(config)`
- `pytest_unconfigure` (function, `src/testme/plugin.py:32`) `def pytest_unconfigure(config)`
- `pytest_runtest_makereport` (function, `src/testme/plugin.py:38`) `def pytest_runtest_makereport(item, call)`
- `_verified_law_this_session` (function, `src/testme/plugin.py:44`) `def _verified_law_this_session(session)`
- `pytest_sessionfinish` (function, `src/testme/plugin.py:54`) `def pytest_sessionfinish(session, exitstatus)`
- `pytest_collection_modifyitems` (function, `src/testme/plugin.py:66`) `def pytest_collection_modifyitems(config, items)`
- `ImportedName` (class, `src/testme/resolve.py:22`) `class ImportedName` - One name bound by a module-level import.
- `_package_parts` (function, `src/testme/resolve.py:36`) `def _package_parts(origin)` - Return the dotted package parts of `origin`'s directory, outermost first.
- `absolute_module` (function, `src/testme/resolve.py:46`) `def absolute_module(module, level, origin)` - Resolve a possibly relative import to an absolute dotted module.
- `import_table` (function, `src/testme/resolve.py:69`) `def import_table(tree, origin)` - Map every module-level import binding to where it comes from.
- `search_roots` (function, `src/testme/resolve.py:97`) `def search_roots(origin)` - Return the directories searched for modules, in deterministic order.
- `_external_roots` (function, `src/testme/resolve.py:118`) `def _external_roots()` - Directories holding the interpreter's own modules (stdlib, site).
- `is_project_module` (function, `src/testme/resolve.py:130`) `def is_project_module(path)` - Whether `path` belongs to the project instead of the interpreter.
- `find_module` (function, `src/testme/resolve.py:148`) `def find_module(dotted, origin)` - Locate the file of a dotted module without importing it.
- `_definitions` (function, `src/testme/resolve.py:169`) `def _definitions(tree)`
- `_closure_order` (function, `src/testme/resolve.py:173`) `def _closure_order(name, table)` - Return `name` and its same-module callees, callees before callers.
- `visit` (function, `src/testme/resolve.py:178`) `def visit(current)`
- `_ModuleState` (class, `src/testme/resolve.py:193`) `class _ModuleState` - Parsed view of one module used by the cross-module closure.
- `_module_state` (function, `src/testme/resolve.py:203`) `def _module_state(path)`
- `closure_sources` (function, `src/testme/resolve.py:232`) `def closure_sources(origin, seeds)` - Resolve `seeds` (names bound in `origin`) across modules, verbatim.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 0
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme: kernel) and community 4 (orphans).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: __init__) and community 4 (orphans).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme: cli) and community 4 (orphans).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 3 (src/testme: law) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 9 file(s) lack file-level docs (e.g. `conftest.py`)? What purpose do they serve?
- What would break if the most connected file in orphans changed?
- Should orphans be split, given cohesion 0.00?

## Sources

- `conftest.py`
- `examples/suma.py`
- `examples/total.py`
- `src/testme/mcp/__init__.py`
- `src/testme/plugin.py`
- `src/testme/resolve.py`
- `tests/test_api.py`
- `tests/test_audit.py`
- `tests/test_determinism.py`
- `tests/test_lean_build.py`
- `tests/test_mine.py`
- `tests/test_propose.py`
