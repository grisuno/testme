---
name: tla
description: Model-check a protocol or state machine with TLA+ before (or beside) proving it in Lean. Use when a change touches concurrency, retries, at-most-once delivery, locks or any invariant over a sequence of steps, or when asked to write TLA+ specs/tests.
---

# TLA+ model checking

TLA+ checks an *abstract model* of a protocol over every reachable state
(bounded by the constants in the config). It finds counterexample traces,
it does not prove code correct: pair it with the Lean law for the code and
use the model to find the protocol bugs first.

## When to use it

- Delivery, retry, dedupe, ack and lock protocols.
- State machines with invariants ("never delivered twice", "never lost").
- Before a Lean proof: a smaller model makes the proof target obvious.
- Not for: numeric algorithms, string handling, anything without state
  transitions. That is Lean/testme territory.

## Anatomy of a spec

```
---- MODULE Delivery ----
EXTENDS Naturals, Sequences, FiniteSets

CONSTANTS Commands, Dedupe, MaxQueued

VARIABLES queue, executed

vars == <<queue, executed>>

Init == queue = <<>> /\ executed = <<>>

Send(c) ==
    /\ Len(queue) < MaxQueued
    /\ queue' = Append(queue, c)
    /\ UNCHANGED executed

Deliver ==
    /\ Len(queue) > 0
    /\ \/ Dedupe /\ Head(queue) \notin {executed[i] : i \in 1..Len(executed)}
       \/ ~Dedupe
    /\ executed' = Append(executed, Head(queue))
    /\ queue' = Tail(queue)

Ack ==
    /\ Len(queue) > 0
    /\ queue' = Tail(queue)
    /\ UNCHANGED executed

Next == \E c \in Commands : Send(c) \/ Deliver \/ Ack

Spec == Init /\ [][Next]_vars /\ WF_vars(Next)

NoDoubleExecution ==
    \A i, j \in 1..Len(executed) : i < j => executed[i] # executed[j]
====
```

Rules that keep a model checkable:

1. One action per transition; every variable appears in every action
   (`UNCHANGED` or a primed assignment).
2. Bounded constants in the config (`Commands = {c1, c2}`): the model is
   checked only for those sizes.
3. Invariants as separate definitions named `No...`/`Always...`.
4. `WF_vars(Next)` only when liveness matters.
5. A tiny instance that violates the invariant is worth more than a big
   one that passes.

## Config

```
SPECIFICATION Spec
CONSTANTS
    Commands = {c1, c2}
    Dedupe = TRUE
    MaxQueued = 2
INVARIANT NoDoubleExecution
```

## Run it

With the JVM implementation (`tla2tools.jar`, download once):

```shell
curl -sL -o tla2tools.jar https://github.com/tlaplus/tlaplus/releases/latest/download/tla2tools.jar
java -cp tla2tools.jar tlc2.TLC -config Delivery.cfg MC.tla
```

`MC.tla` instantiates the spec: `---- MODULE MC ---- EXTENDS Delivery Spec == Init /\ [][Next]_vars ----`.

Without the JVM (`tla` npm package, the TLA-ts TLC reimplementation):

```shell
npx -y tla -config Delivery.cfg MC.tla
```

Both print `No error` or the violating trace plus state counts. A
violation trace is the deliverable: read it bottom-up, turn each step
into one action, and decide whether the model or the protocol is wrong.

## Workflow for an agent

1. Write `Init`, one action per protocol step, `Next`, `Spec`.
2. State the invariant as a plain TLA+ predicate.
3. Run the smallest instance that *should* violate it: confirm the
   checker finds the trace (a checker that never fails proves nothing).
4. Fix the protocol (or the model) and rerun: `No error`.
5. Flip one constant (`Dedupe = FALSE`) and keep the trace that violates
   it as a regression witness in the config comments.
6. Port the final discipline to Lean (the testme law) for the real code.

## Limits to state in the report

- Model checking is bounded: a pass is "no violation up to these
  constants", never a proof.
- The model abstracts the code: keep the abstraction list explicit
  (what a step ignores: time, bytes, partial failures).
