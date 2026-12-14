"""Differential oracle: the Lean model of C must agree with clang's output.

clang is only an oracle here, never part of the trusted base: it is compiled
and run outside the kernel, and any divergence fails the test.
"""

import shutil
import subprocess

import pytest

import testme.api as tm
from testme.emit import emit_module
from testme.kernel import _run_lean, find_lake, lean_project_dir

HAS_CLANG = shutil.which("clang") is not None
HAS_LEAN = find_lake() is not None and lean_project_dir() is not None
needs_tools = pytest.mark.skipif(
    not (HAS_CLANG and HAS_LEAN), reason="clang or Lean toolchain not installed"
)

CLAMP_C = """
long long clamp(long long value, long long low, long long high) {
    if (value < low) return low;
    if (value > high) return high;
    return value;
}
"""

INPUTS = [
    (1, 0, 5),
    (-3, 0, 5),
    (9, 0, 5),
    (0, 0, 0),
    (-7, -10, -5),
    (5, 5, 5),
]

LEAN_MODEL = """
def showOutcome : Outcome → String
  | .ok v => Value.pyRepr v
  | .exc _ => "exc"
  | .exhausted => "exhausted"
"""


def clang_outputs(tmp_path, source, name, inputs, cast="long long", fmt="%lld"):
    harness = source + "\nint main(void) {\n"
    for args in inputs:
        call = ", ".join(f"({cast}){arg}" for arg in args)
        harness += f'  printf("{fmt}\\n", ({cast}){name}({call}));\n'
    harness += "  return 0;\n}\n"
    harness = '#include <stdio.h>\n' + harness
    path = tmp_path / "oracle.c"
    path.write_text(harness, encoding="utf-8")
    exe = tmp_path / "oracle"
    subprocess.run(
        ["clang", "-O0", "-w", str(path), "-o", str(exe)],
        check=True, capture_output=True, text=True,
    )
    result = subprocess.run([str(exe)], check=True, capture_output=True, text=True)
    return [int(line) for line in result.stdout.split()]


def lean_outputs(source, name, inputs):
    translated = tm.translate_c(source)
    assert translated.ok, translated.diagnostics
    emitted = emit_module(translated.tir)
    assert emitted.ok, emitted.diagnostics
    lines = [emitted.lean, LEAN_MODEL]
    for index, args in enumerate(inputs):
        call = f"{name} " + " ".join(f"(Value.int ({arg}))" for arg in args)
        lines.append(f'#eval "{index}:" ++ showOutcome ({call})')
    run = _run_lean("\n".join(lines) + "\n", 120)
    assert run.status == "ran" and run.returncode == 0, run.output
    parsed = {}
    for line in run.output.splitlines():
        line = line.strip()
        if line.startswith('"') and line.endswith('"') and ":" in line:
            index, _, value = line[1:-1].partition(":")
            parsed[int(index)] = int(value)
    return [parsed[index] for index in range(len(inputs))]


@needs_tools
def test_clamp_matches_clang(tmp_path):
    assert clang_outputs(tmp_path, CLAMP_C, "clamp", INPUTS) == lean_outputs(
        CLAMP_C, "clamp", INPUTS
    )


UCHAR_C = """
unsigned char inc(unsigned char x) {
    return x + 1;
}
"""

SCHAR_C = """
signed char dec(signed char x) {
    return x - 1;
}
"""

UCHAR_INPUTS = [(0,), (1,), (254,), (255,), (300,), (-1,)]
SCHAR_INPUTS = [(-129,), (0,), (-128,), (127,)]


@needs_tools
def test_unsigned_char_wraps_like_clang(tmp_path):
    assert clang_outputs(tmp_path, UCHAR_C, "inc", UCHAR_INPUTS) == lean_outputs(
        UCHAR_C, "inc", UCHAR_INPUTS
    )


@needs_tools
def test_signed_char_wraps_like_clang(tmp_path):
    assert clang_outputs(tmp_path, SCHAR_C, "dec", SCHAR_INPUTS) == lean_outputs(
        SCHAR_C, "dec", SCHAR_INPUTS
    )


BUMP_C = """
unsigned char bump(unsigned char x) {
    unsigned char y = x;
    y = y + 1;
    return y;
}
"""

BUMP_INPUTS = [(0,), (1,), (254,), (255,), (300,), (-1,)]


@needs_tools
def test_narrow_locals_wrap_like_clang(tmp_path):
    assert clang_outputs(tmp_path, BUMP_C, "bump", BUMP_INPUTS) == lean_outputs(
        BUMP_C, "bump", BUMP_INPUTS
    )


UINT_DEC_C = """
unsigned int dec32(unsigned int x) {
    return x - 1;
}
"""

UINT_DEC_INPUTS = [(0,), (1,), (5,), (-1,), (2147483648,), (4294967295,)]


@needs_tools
def test_unsigned_int_wraps_like_clang(tmp_path):
    assert clang_outputs(tmp_path, UINT_DEC_C, "dec32", UINT_DEC_INPUTS,
                         cast="unsigned int", fmt="%u") == lean_outputs(
        UINT_DEC_C, "dec32", UINT_DEC_INPUTS
    )


UINT_MUL_C = """
unsigned int mul32(unsigned int x) {
    unsigned int y = x;
    y = y * 3;
    return y;
}
"""

UINT_MUL_INPUTS = [(0,), (1,), (1431655765,), (1431655766,), (4000000000,)]


@needs_tools
def test_unsigned_int_locals_wrap_like_clang(tmp_path):
    assert clang_outputs(tmp_path, UINT_MUL_C, "mul32", UINT_MUL_INPUTS,
                         cast="unsigned int", fmt="%u") == lean_outputs(
        UINT_MUL_C, "mul32", UINT_MUL_INPUTS
    )


ULONG_DEC_C = """
unsigned long dec64(unsigned long x) {
    return x - 1;
}
"""

ULONG_DEC_INPUTS = [(0,), (1,), (2**32,), (2**63,), (2**64 - 1,)]


@needs_tools
def test_unsigned_long_wraps_like_clang(tmp_path):
    assert clang_outputs(tmp_path, ULONG_DEC_C, "dec64", ULONG_DEC_INPUTS,
                         cast="unsigned long", fmt="%lu") == lean_outputs(
        ULONG_DEC_C, "dec64", ULONG_DEC_INPUTS
    )


UINT64_MUL_C = """
unsigned long long mul64(unsigned long long x) {
    return x * 3;
}
"""

UINT64_MUL_INPUTS = [(0,), (1,), (2**62,), (2**63 + 1,)]


@needs_tools
def test_uint64_t_wraps_like_clang(tmp_path):
    assert clang_outputs(tmp_path, UINT64_MUL_C, "mul64", UINT64_MUL_INPUTS,
                         cast="unsigned long long", fmt="%llu") == lean_outputs(
        UINT64_MUL_C, "mul64", UINT64_MUL_INPUTS
    )


LESS_C = """
int less(int a, unsigned int b) {
    if (a < b) return 1;
    return 0;
}
"""

LESS_INPUTS = [(-1, 1), (1, -1), (-1, 4294967295), (5, 5), (0, 0)]


@needs_tools
def test_mixed_signed_unsigned_comparison_matches_clang(tmp_path):
    assert clang_outputs(tmp_path, LESS_C, "less", LESS_INPUTS,
                         cast="int", fmt="%d") == lean_outputs(
        LESS_C, "less", LESS_INPUTS
    )


TO_INT_C = """
int to_int(unsigned int u) {
    return u;
}
"""

TO_INT_INPUTS = [(0,), (1,), (2147483648,), (4294967295,)]


@needs_tools
def test_unsigned_to_signed_conversion_matches_clang(tmp_path):
    assert clang_outputs(tmp_path, TO_INT_C, "to_int", TO_INT_INPUTS,
                         cast="unsigned int", fmt="%d") == lean_outputs(
        TO_INT_C, "to_int", TO_INT_INPUTS
    )


TO_UINT_C = """
unsigned int to_uint(int i) {
    return i;
}
"""

TO_UINT_INPUTS = [(-1,), (0,), (5,), (-2147483648,)]


@needs_tools
def test_signed_to_unsigned_conversion_matches_clang(tmp_path):
    assert clang_outputs(tmp_path, TO_UINT_C, "to_uint", TO_UINT_INPUTS,
                         cast="int", fmt="%u") == lean_outputs(
        TO_UINT_C, "to_uint", TO_UINT_INPUTS
    )


MIXED_DIV_C = """
unsigned int div_mix(unsigned int a, int b) {
    return a / b;
}
"""

MIXED_DIV_INPUTS = [(7, 2), (4294967295, 2), (10, 3), (5, 5)]


@needs_tools
def test_unsigned_division_matches_clang(tmp_path):
    assert clang_outputs(tmp_path, MIXED_DIV_C, "div_mix", MIXED_DIV_INPUTS,
                         cast="unsigned int", fmt="%u") == lean_outputs(
        MIXED_DIV_C, "div_mix", MIXED_DIV_INPUTS
    )
