# The Python subset

`testme` verifies a pure, closed subset of Python. Everything else is rejected
during translation with a structured diagnostic (`{code, message, location,
hint}`); nothing is silently ignored.

## Accepted

- Pure functions over `int`, `bool`, `str`, `bytes`, `None`, tuples, lists,
  dicts and frozensets (the Lean model `Value`).
- Module-level `def` functions and calls between functions of the same module
  (the dependency closure is translated together).
- Single-generator list comprehensions and generator expressions (hoisted to
  a loop with a local accumulator), f-strings without format specs or
  conversions, `str()`, and positional defaults built from literals.
- `float` literals, `+ - *` (and unary `-`) between floats or int and
  float, and the comparisons, as canonical dyadics `m * 2^e` with one
  round-half-even per operation (binary64: 53-bit significand, subnormals
  down to `2^-1074`, overflow to `inf`, NaN explicit). `-0.0` is not
  distinguished from `0.0` and NaN compares equal to itself, so laws about
  the sign of zero or NaN equality are out of the model.
- `json.loads(text)` / `json.dumps(value)` (default separators, ASCII-only
  escaping, `NaN`/`Infinity` accepted like Python). Floats serialize as
  their exact decimal expansion (round-trips through `json.loads`, but is
  not Python's shortest repr), and lone surrogates are dropped because
  Lean `Char` cannot represent them. `loads(dumps(v)) == v` round-trips are
  provable but kernel reduction is expensive: pass `max_heartbeats=` on the
  law (e.g. 4000000) and keep the values small -- a 3-element list or a
  dict can exceed the 120 s kernel timeout. Nested calls like
  `loads(dumps(x))` are hoisted into intermediate bindings. And
  `print(...)` as a discarded statement over pure arguments.
- Classes whose body is only methods (`pass` and a docstring are fine):
  `C(...)` runs `__init__` on a fresh `object "C"` value, `obj.m(args)`
  dispatches by runtime class, and `obj.attr` / `self.attr = v` read and
  rebind attributes. Objects are immutable values: attribute mutation is
  only pure inside `__init__` (a fresh object), so it is rejected in other
  methods - build and return a new object instead. Method mutation is a
  local rebinding, so aliasing an object across calls is not modeled.
- `Path` from `pathlib`: pure posix path objects with the properties
  `name`, `suffix`, `suffixes`, `stem`, `parent`, `parents`, `parts`,
  `anchor`, `drive`, `root`, the methods `as_posix`, `is_absolute`,
  `joinpath`, `with_name`, `with_suffix`, `with_stem`, `relative_to`,
  `is_relative_to`, and `p / x`. Filesystem access (`exists`, `open`,
  `read_text`, ...) is I/O and rejected.
- Module-level constants (`NAME = literal`, `NAME: T = literal`) are readable
  from the functions of the same module, e.g. lookup tables. They are emitted
  before the functions, so a constant cannot call one.
- `with` over one context manager with `__enter__`/`__exit__` methods:
  the exit call runs on completion and on exception; a truthy return
  value from `__exit__` suppresses the exception and execution continues
  after the block. On the exception path `__exit__` receives
  `(None, message, None)` -- class objects are not modeled, the message
  follows the `except ... as e` convention, and there is no traceback.
  After a suppressed exception the names hold the values they had before
  the block: partial body bindings are not modeled, so a name first bound
  inside the body and read after is rejected (bind it before the block,
  or make `__exit__` return `False`).
- `try`/`except` (without `else`/`finally`) over the modeled exception types
  (`ValueError`, `TypeError`, `KeyError`, `IndexError`, `ZeroDivisionError`,
  `RecursionError`, `AttributeError`, `Exception`), `raise` of those types, item reads and
  assignment (`xs[i]`, `d[k]`, `xs[i] = v`, `d[k] = v`) on a single local name,
  and local imports whose names are never used.
- Nested `def`s declared directly in a function body: a capture of immutable
  enclosing locals (parameters or single-assignment names) is lambda-lifted
  into an extra leading parameter, and no capture at all is hoisted as-is.
  Reassigned captures are rejected. Each
  one is hoisted to `<parent>__<name>` and may call itself, its siblings or
  module functions, never a local of an enclosing function.
- `if`/`elif`/`else`, `while`, `for` over modeled iterables, `break`,
  `continue`, `return`, assignment and augmented assignment to local names.
- Local mutation that does not escape: `xs.append(...)` on a local container
  compiles to a functional rebinding.
- Arithmetic, comparisons, boolean operators, indexing and slicing on the
  modeled types, plus the modeled builtins (`len`, `range`, `sum`, `min`,
  `max`, `abs`, `divmod`, `pow`, `sorted`, `reversed`, `enumerate`, `zip`,
  `map`, `filter`, `any`, `all`, `isinstance`, string and dict methods).

## Rejected (fail-closed)

| Code | Examples |
| --- | --- |
| `TM1001` | `async`/`await`, generators, lambdas, multiple `with` items, `match`, dict/set/multi-generator comprehensions, f-string format specs and conversions, walrus, `*args`/`**kwargs`, non-literal defaults, nested functions that capture, are conditional or are decorated |
| `TM1002` | `global`/`nonlocal` mutation, `del`, private or dunder attribute access, escaping aliasing, attribute mutation outside `__init__` |
| `TM1005` | `try`/`else`, `try`/`finally`, bare re-raise, `raise` of unmodeled exception types |
| `TM1006` | local imports whose names are used |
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
- Kernel reduction has no sharing: a proof that compares whole computed
  tuples of strings (element-wise `==`) can take tens of seconds because
  each element is re-evaluated on both sides. Prefer laws that compare
  components or indexes (`len(q.parts) == 3 and q.parts[0] == '/'`) over
  whole-tuple equality.

Determinism is a requirement: no timestamps, no absolute paths, canonical JSON
and fixed grounding seeds.
