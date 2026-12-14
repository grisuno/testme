# The Python subset

`testme` verifies a pure, closed subset of Python. Everything else is rejected
during translation with a structured diagnostic (`{code, message, location,
hint}`); nothing is silently ignored.

## Accepted

- Pure functions over `int`, `bool`, `str`, `bytes`, `None`, tuples, lists,
  dicts and frozensets (the Lean model `Value`).
- Module-level `def` functions and calls between functions of the same module
  (the dependency closure is translated together).
- `if`/`elif`/`else`, `while`, `for` over modeled iterables, `return`,
  assignment and augmented assignment to local names.
- Local mutation that does not escape: `xs.append(...)` on a local container
  compiles to a functional rebinding.
- Arithmetic, comparisons, boolean operators, indexing and slicing on the
  modeled types, plus the modeled builtins (`len`, `range`, `sum`, `min`,
  `max`, `abs`, `divmod`, `pow`, `sorted`, `reversed`, `enumerate`, `zip`,
  `map`, `filter`, `any`, `all`, `isinstance`, string and dict methods).

## Rejected (fail-closed)

| Code | Examples |
| --- | --- |
| `TM1001` | classes, `async`/`await`, generators, lambdas, `with`, `match`, `break`/`continue`, comprehensions, f-strings, walrus, `*args`/`**kwargs`, default arguments, nested functions |
| `TM1002` | `global`/`nonlocal` mutation, `del`, private or dunder attribute access, escaping aliasing |
| `TM1005` | `try`/`except`, explicit `raise` (modeled in a later phase) |
| `TM1006` | imports inside functions |
| `TM1007` | decorators other than `law` |
| `TM1000` | syntax errors |

I/O, sockets, threads, `eval`/`exec`, monkeypatching, C extensions and
metaclasses are outside the language entirely.

## Semantics

- Every translated function returns `Outcome`: `ok value`, `exc e` or
  `exhausted`. Proving `ensures` also proves the computation returns for every
  admissible input (totality).
- `dict` preserves insertion order (list of pairs); `frozenset` is kept in
  canonical sorted order, so laws must not depend on set iteration order.
- `str` is a list of Unicode code points.
- Loops are bounded by construction: static `for` loops unroll up to
  `MAX_UNROLL = 100`, `while` loops get `MAX_FUEL = 1000` steps and return
  `exhausted` when the fuel runs out -- never a false `ok`.
- Recursion is modeled with structural recursion; CPython's recursion limit is
  documented in the model, not silently ignored.

Determinism is a requirement: no timestamps, no absolute paths, canonical JSON
and fixed grounding seeds.
