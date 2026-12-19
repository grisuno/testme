"""Classes, attributes, Path and with over the modeled values, kernel checked."""

from __future__ import annotations

from pathlib import Path

import pytest

from testme import api
from testme.emit import emit_module
from testme.kernel import find_lake, lean_project_dir

ROOT = Path(__file__).resolve().parents[1]
needs_lean = pytest.mark.skipif(
    find_lake() is None or lean_project_dir(ROOT) is None,
    reason="Lean toolchain not installed",
)

OBJECTS_SOURCE = """
from pathlib import Path

class Vec:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def scaled(self, k):
        return Vec(self.x * k, self.y * k)

class Tracker:
    def __init__(self):
        self.seen = 0

    def __enter__(self):
        return 'ready'

    def __exit__(self, kind, value, trace):
        return False

def total(a, b):
    v = Vec(a, b)
    w = v.scaled(2)
    return w.x + w.y

class Leaky:
    def __enter__(self):
        return 0

    def __exit__(self, kind, value, trace):
        return True

def run(x):
    with Tracker() as t:
        y = x + 1
    return y

def swallow(x):
    y = 0
    with Leaky() as c:
        raise ValueError('boom')
    return y

def locate(name):
    base = Path('/srv/app')
    data = base / 'data'
    p = data / name
    return p.name

def ext(name):
    base = Path('/srv/app')
    p = base / name
    return p.suffix

def stem(name):
    p = Path('/srv/app/archive.tar.gz')
    return p.stem

def parents(name):
    q = Path('/srv/app')
    r = q / name
    s = r.parents[1]
    return s.as_posix()

def restem(name):
    q = Path('/srv/app')
    r = q / name
    s = r.with_stem('x')
    return s.as_posix()

def parent_parts(name):
    q = Path('/srv/app')
    r = q / name
    s = r.parent
    return len(s.parts) == 3 and s.parts[0] == '/' and s.parts[2] == 'app'
"""


def test_class_translates_to_method_functions():
    source = """
class Counter:
    def __init__(self, start):
        self.count = start

    def value(self):
        return self.count
"""
    result = api.translate(source)
    assert result.ok, result.diagnostics
    names = [fn["name"] for fn in result.tir["functions"]]
    assert names == ["Counter.__init__", "Counter.value"]
    assert result.tir["classes"] == [
        {
            "name": "Counter",
            "attributes": [],
            "methods": [
                {"name": "__init__", "function": "Counter.__init__", "kind": "method"},
                {"name": "value", "function": "Counter.value", "kind": "method"},
            ],
        }
    ]


def test_constructor_and_method_dispatch_emit():
    source = """
class Counter:
    def __init__(self, start):
        self.count = start

    def value(self):
        return self.count

def read(x):
    counter = Counter(x)
    return counter.value()
"""
    result = api.translate(source)
    assert result.ok, result.diagnostics
    emitted = emit_module(result.tir)
    assert emitted.ok, emitted.diagnostics
    assert '.object "Counter" []' in emitted.lean
    assert "Counter___init__" in emitted.lean
    assert "Counter_value" in emitted.lean
    assert '.attributeError "value"' in emitted.lean


def test_attribute_mutation_in_method_rebinds_locally():
    source = """
class Counter:
    def __init__(self):
        self.count = 0

    def bump(self):
        self.count = self.count + 1
        return self.count
"""
    result = api.translate(source)
    assert result.ok
    bump = next(fn for fn in result.tir["functions"] if fn["name"] == "Counter.bump")
    assert any(stmt.get("k") == "setattr" for stmt in bump["body"])


def test_attribute_read_translates():
    source = "def f(v):\n    return v.x\n"
    result = api.translate(source)
    assert result.ok, result.diagnostics
    ret = result.tir["functions"][0]["body"][0]
    assert ret["value"] == {"k": "getattr", "value": {"k": "var", "name": "v"}, "attr": "x"}


def test_path_call_and_division_translate():
    source = "from pathlib import Path\n\ndef f(name):\n    p = Path('/a') / name\n    return p\n"
    result = api.translate(source)
    assert result.ok, result.diagnostics
    assert result.tir["functions"][0]["body"][0]["value"]["op"] == "div"


def test_with_translates():
    source = """
class M:
    def __enter__(self):
        return 1

    def __exit__(self, kind, value, trace):
        return False

def f():
    with M() as x:
        y = x
    return y
"""
    result = api.translate(source)
    assert result.ok, result.diagnostics
    with_node = result.tir["functions"][2]["body"][0]
    assert with_node["k"] == "with"
    assert with_node["name"] == "x"


@needs_lean
def test_object_laws_verify():
    cases = [
        ("test_total", "total(1, 2) == 6"),
        ("test_run", "run(1) == 2"),
        ("test_swallow", "swallow(5) == 0"),
        ("test_locate", "locate('a.txt') == 'a.txt'"),
        ("test_ext", "ext('a.tar.gz') == '.gz'"),
        ("test_stem", "stem('x') == 'archive.tar'"),
        ("test_parent_parts", "parent_parts('x')"),
        ("test_parents", "parents('d.txt') == '/srv'"),
        ("test_restem", "restem('a.tar.gz') == '/srv/app/x.gz'"),
    ]
    for name, ensures in cases:
        law = api.Law(name=name, requires="True", ensures=ensures, proof="rfl")
        result = api.verify(law, proof="rfl", source=OBJECTS_SOURCE)
        assert result.status == "verified", (ensures, result.to_json())


@needs_lean
def test_property_static_and_class_methods_verify():
    source = (
        "class Circle:\n"
        "    scale: int = 2\n\n"
        "    def __init__(self, radius: int) -> None:\n"
        "        self.radius = radius\n\n"
        "    @property\n"
        "    def area(self) -> int:\n"
        "        return self.radius * self.radius * self.scale\n\n"
        "    @staticmethod\n"
        "    def unit() -> int:\n"
        "        return 1\n\n"
        "    @classmethod\n"
        "    def default_area(cls) -> int:\n"
        "        return Circle(3).area\n\n\n"
        "def report(radius):\n"
        "    circle = Circle(radius)\n"
        "    return circle.area + Circle.unit() + Circle.default_area()\n"
    )
    law = api.Law(name="test_report", requires="True", ensures="report(2) == 8 + 1 + 18", proof="rfl")
    result = api.verify(law, proof="rfl", source=source)
    assert result.status == "verified", result.to_json()
