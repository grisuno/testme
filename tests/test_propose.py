"""Proposing @law decorators without rewriting the test body."""

from testme.propose import propose, propose_file

SOURCE = '''def suma(xs):
    return sum(xs)


def test_suma_append(l, r):
    assert suma(l) + suma(r) == suma(l + r)
'''

TWO_TESTS = '''def f(x):
    return x


def test_a():
    assert f(1) == 1


def test_b():
    assert f(2) == 2
'''


def test_proposes_the_real_law_decorator():
    report = propose(SOURCE, path="m.py")
    assert report.ok
    assert len(report.laws) == 1
    law = report.laws[0]
    assert law.test == "test_suma_append"
    assert law.functions == ("suma",)
    assert law.requires == "True"
    assert law.ensures == "suma(l) + suma(r) == suma(l + r)"
    assert law.decorator[0] == "@law("


def test_requires_is_not_invented():
    report = propose(SOURCE, path="m.py")
    assert "is_int_list" not in report.modified
    assert "TODO(human-review)" in report.modified


def test_body_is_byte_for_byte_preserved():
    report = propose(SOURCE, path="m.py")
    assert "    assert suma(l) + suma(r) == suma(l + r)\n" in report.modified
    assert "..." not in report.modified
    compile(report.modified, "m.py", "exec")


def test_diff_only_inserts_lines():
    report = propose(SOURCE, path="m.py")
    removed = [
        line
        for line in report.diff.splitlines()
        if line.startswith("-") and not line.startswith("---")
    ]
    assert removed == []


def test_literal_asserts_are_refused_not_overfit():
    report = propose(TWO_TESTS, path="m.py")
    assert report.laws == ()
    assert {diagnostic.code for diagnostic in report.diagnostics} == {"TM7003"}


def test_import_is_added_once_for_many_tests():
    source = """def f(x):
    return x


def test_a(xs):
    assert f(xs) == xs


def test_b(ys):
    assert f(ys) == ys
"""
    report = propose(source, path="m.py")
    assert len(report.laws) == 2
    assert report.modified.count("from testme import law") == 1


def test_existing_law_decorator_is_not_duplicated():
    source = '''from testme import law


def f(x):
    return x


@law(requires="True", ensures="True")
def test_x():
    assert f(1) == 1
'''
    report = propose(source, path="m.py")
    assert report.laws == ()


def test_tests_without_asserts_are_ignored():
    source = "def test_nothing():\n    pass\n"
    assert propose(source, path="m.py").laws == ()


def test_asserts_without_module_functions_are_ignored():
    source = "def test_plain():\n    assert 1 + 1 == 2\n"
    assert propose(source, path="m.py").laws == ()


def test_proposal_is_idempotent():
    first = propose(SOURCE, path="m.py")
    second = propose(first.modified, path="m.py")
    assert second.laws == ()
    assert second.modified == first.modified


def test_propose_file_does_not_write_by_default(tmp_path):
    path = tmp_path / "test_m.py"
    path.write_text(SOURCE, encoding="utf-8")
    report = propose_file(path)
    assert report.ok
    assert path.read_text(encoding="utf-8") == SOURCE


def test_propose_file_writes_only_when_asked(tmp_path):
    path = tmp_path / "test_m.py"
    path.write_text(SOURCE, encoding="utf-8")
    propose_file(path, write=True)
    written = path.read_text(encoding="utf-8")
    assert "@law(" in written
    assert "assert suma(l) + suma(r) == suma(l + r)" in written
