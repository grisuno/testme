# src/testme: law

*Community 3 | 3 files | cohesion 1.00*

## Definition

This community groups 3 file(s) rooted at `src/testme` with dominant language py (cohesion 1.00). Central symbols: `Law`, `_FakeConfig`, `_FakeItem`, `_FakeReport`, `_FakeSession`, `__init__`, `decorate`, `get_closest_marker`. Core file: `tests/test_plugin.py` (19 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `src/testme/__init__.py` | py | testing | 0 | no |
| `src/testme/law.py` | py | testing | 5 | no |
| `tests/test_plugin.py` | py | testing | 19 | no |

## Key Symbols

- `Law` (class, `src/testme/law.py:18`) `class Law`
- `to_api` (method, `src/testme/law.py:25`) `def to_api(self)`
- `law` (function, `src/testme/law.py:35`) `def law()`
- `decorate` (function, `src/testme/law.py:36`) `def decorate(fn)`
- `wrapper` (function, `src/testme/law.py:46`) `def wrapper()`
- `sample_law` (function, `tests/test_plugin.py:7`) `def sample_law(x)`
- `test_metadata` (function, `tests/test_plugin.py:11`) `def test_metadata()`
- `test_skips_without_verify` (function, `tests/test_plugin.py:19`) `def test_skips_without_verify(monkeypatch)`
- `test_verify_mode_without_toolchain_skips` (function, `tests/test_plugin.py:25`) `def test_verify_mode_without_toolchain_skips(monkeypatch)`
- `_FakeConfig` (class, `tests/test_plugin.py:31`) `class _FakeConfig`
- `__init__` (method, `tests/test_plugin.py:32`) `def __init__(self, rootpath, testme)`
- `getoption` (method, `tests/test_plugin.py:36`) `def getoption(self, name)`
- `_FakeReport` (class, `tests/test_plugin.py:41`) `class _FakeReport`
- `__init__` (method, `tests/test_plugin.py:42`) `def __init__(self, passed)`
- `_FakeItem` (class, `tests/test_plugin.py:46`) `class _FakeItem`
- `__init__` (method, `tests/test_plugin.py:47`) `def __init__(self, law, passed)`
- `get_closest_marker` (method, `tests/test_plugin.py:51`) `def get_closest_marker(self, name)`
- `_FakeSession` (class, `tests/test_plugin.py:55`) `class _FakeSession`
- `__init__` (method, `tests/test_plugin.py:56`) `def __init__(self, config, items)`
- `test_sessionfinish_marks_tested` (function, `tests/test_plugin.py:61`) `def test_sessionfinish_marks_tested(tmp_path)`
- `test_sessionfinish_skips_without_flag` (function, `tests/test_plugin.py:71`) `def test_sessionfinish_skips_without_flag(tmp_path)`
- `test_sessionfinish_skips_on_failure` (function, `tests/test_plugin.py:81`) `def test_sessionfinish_skips_on_failure(tmp_path)`
- `test_sessionfinish_skips_when_every_law_was_skipped` (function, `tests/test_plugin.py:91`) `def test_sessionfinish_skips_when_every_law_was_skipped(tmp_path)`
- `test_sessionfinish_skips_when_no_law_ran` (function, `tests/test_plugin.py:101`) `def test_sessionfinish_skips_when_no_law_ran(tmp_path)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 2
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 0 (src/testme: __init__) and community 3 (src/testme: law).
- [INFERRED] shares_context community 1 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 1 (src/testme: cli) and community 3 (src/testme: law).
- [INFERRED] shares_context community 2 <-> 3 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 2 (src/testme/grounding) and community 3 (src/testme: law).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (language py and layer testing) with no import path between community 3 (src/testme: law) and community 4 (orphans).

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `src/testme/__init__.py`)? What purpose do they serve?
- What would break if the most connected file in src/testme: law changed?
- Should src/testme: law be split, given cohesion 1.00?

## Sources

- `src/testme/__init__.py`
- `src/testme/law.py`
- `tests/test_plugin.py`
