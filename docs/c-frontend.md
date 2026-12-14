# The C front end

`tm.translate_c(source)` (or `api.translate_c`) lowers a closed subset of C into
the same TIR as Python, so a C implementation and its Python original can be
compared inside the same Lean model.

## Accepted

- Scalar parameters and locals: `int`, `long`, `long long`, `short`, `char`,
  the `unsigned` family (including `unsigned long long`), `size_t`, `ssize_t`,
  the fixed-width `intN_t`/`uintN_t` names, `bool`/`_Bool`, and `double`/`float`
  as an opaque value.
- String parameters: `const char *` / `char *`, modeled as a list of characters.
- `if`/`else`, `return`, local declarations, calls to functions defined in the
  same file, arithmetic, comparisons, logical operators.
- `strchr`/`strcmp` only in the idioms `strchr(s, c) != NULL`,
  `strchr(s, c) == NULL`, `strcmp(a, b) == 0`, `strcmp(a, b) != 0`, modeled as
  containment and equality.

Pointers are opaque strings: no indexing, no pointer arithmetic. Character
literals are one-character strings; char arithmetic is not modeled. Anything
else is rejected with `TM1100` and a hint.

## Integer semantics

Integer expressions follow C's promotion and conversion rules:

- Each operation is typed: the usual arithmetic conversions pick the common
  type (`_promote`, `_common`) and operands are converted to it.
- Unsigned operations wrap at their width, per operation, modeled with
  `Value.wrap` (two's complement), matching hardware.
- Signed arithmetic stays exact mathematical integers: a refinement of C,
  where signed overflow is undefined behavior. A program whose signed
  arithmetic overflows is not "wrong" in the model, it is just more precise.

Comparisons and conversions (`uint -> int`, `int -> uint`, mixed
signed/unsigned) follow the same conversion table.

## Differential validation

The C semantics are validated against `clang` as an oracle, never trusted from
it: `tests/test_cfront_oracle.py` compiles small programs, runs them and
compares the output with the Lean model. clang is not part of the TCB.

## Example

```python
import testme.api as tm

source = """
unsigned int half(unsigned int x) {
    return x / 2;
}
"""
result = tm.translate_c(source)
tm.emit(result.to_json())
```
