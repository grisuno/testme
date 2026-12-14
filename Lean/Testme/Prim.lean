import Testme.Value

namespace Testme

-- The operations emitted TIR uses. Every operation is total: a value of a
-- kind the operation does not model answers a documented default (false, none),
-- the way a failed dynamic check would be visible as an exception in Python
-- once the emitter gains the full exception model.
namespace Value

def truthy : Value → Bool
  | none => false
  | bool b => b
  | int i => i != 0
  | str cs => cs != []
  | bytes bs => bs != []
  | tuple xs => xs != []
  | list xs => xs != []
  | dict kvs => kvs != []
  | fset xs => xs != []

/-- Structural equality (derived). Two `fset`s holding the same items in a
different order compare unequal until the canonical sorted form of PLAN.md is
modeled. -/
def eq (a b : Value) : Value := bool (a == b)

def lt : Value → Value → Value
  | int a, int b => bool (a < b)
  | _, _ => bool false

def le : Value → Value → Value
  | int a, int b => bool (a ≤ b)
  | _, _ => bool false

def gt : Value → Value → Value
  | int a, int b => bool (a > b)
  | _, _ => bool false

def ge : Value → Value → Value
  | int a, int b => bool (a ≥ b)
  | _, _ => bool false

def add : Value → Value → Value
  | int a, int b => int (a + b)
  | str a, str b => str (a ++ b)
  | list a, list b => list (a ++ b)
  | _, _ => none

def sub : Value → Value → Value
  | int a, int b => int (a - b)
  | _, _ => none

def mul : Value → Value → Value
  | int a, int b => int (a * b)
  | _, _ => none

/-- Python's `//`: rounds toward negative infinity. -/
def floordiv : Value → Value → Value
  | int a, int b => if b == 0 then none else int (a.fdiv b)
  | _, _ => none

/-- Python's `%`: the sign of the divisor. -/
def mod : Value → Value → Value
  | int a, int b => if b == 0 then none else int (a.fmod b)
  | _, _ => none

/-- C's `/` on signed integers: truncates toward zero. -/
def truncdiv : Value → Value → Value
  | int a, int b => if b == 0 then none else int (a.tdiv b)
  | _, _ => none

/-- C's `%`: the sign of the dividend. -/
def truncmod : Value → Value → Value
  | int a, int b => if b == 0 then none else int (a.tmod b)
  | _, _ => none

def len : Value → Value
  | str cs => int cs.length
  | bytes bs => int bs.length
  | tuple xs => int xs.length
  | list xs => int xs.length
  | dict kvs => int (kvs.length / 2)
  | fset xs => int xs.length
  | _ => none

def neg : Value → Value
  | int a => int (-a)
  | _ => none

def not : Value → Value
  | bool b => bool (!b)
  | v => bool (!truthy v)

/-- `needle in haystack`: a substring of a string, an item of a list. -/
def contains : Value → Value → Value
  | str cs, str sub => bool (isInfix cs sub)
  | list xs, v => bool (xs.any (fun x => truthy (eq x v)))
  | _, _ => bool false
where
  isInfix : List Char → List Char → Bool
    | [], sub => sub == []
    | c :: rest, sub => sub.isPrefixOf (c :: rest) || isInfix rest sub

/-- C integer conversion: wrap an integer to `bits` two's-complement bits. -/
def wrap (bits : Nat) (signed : Bool) : Value → Value
  | Value.int i =>
    let m := Int.emod i ((2 : Int) ^ bits)
    if signed && m ≥ (2 : Int) ^ (bits - 1) then Value.int (m - (2 : Int) ^ bits)
    else Value.int m
  | v => v

end Value

-- Structural equality that the kernel reduces: the derived `BEq` instance
-- does not reduce under `decide`, so proofs that compare two concrete values
-- use this one instead.
mutual
def Value.beq : Value → Value → Bool
  | .none, .none => true
  | .bool a, .bool b => a == b
  | .int a, .int b => a == b
  | .str a, .str b => a == b
  | .bytes a, .bytes b => a == b
  | .tuple a, .tuple b => beqList a b
  | .list a, .list b => beqList a b
  | .dict a, .dict b => beqList a b
  | .fset a, .fset b => beqList a b
  | _, _ => false
def beqList : List Value → List Value → Bool
  | [], [] => true
  | x :: xs, y :: ys => Value.beq x y && beqList xs ys
  | _, _ => false
end

mutual
/-- Structural equality is reflexive, so proofs can close `beq x x = true`. -/
theorem Value.beq_refl : ∀ v : Value, Value.beq v v = true
  | .none => rfl
  | .bool _ => by simp [Value.beq]
  | .int _ => by simp [Value.beq]
  | .str _ => by simp [Value.beq]
  | .bytes _ => by simp [Value.beq]
  | .tuple xs => by simpa [Value.beq] using beqList_refl xs
  | .list xs => by simpa [Value.beq] using beqList_refl xs
  | .dict xs => by simpa [Value.beq] using beqList_refl xs
  | .fset xs => by simpa [Value.beq] using beqList_refl xs
theorem beqList_refl : ∀ xs : List Value, beqList xs xs = true
  | [] => rfl
  | x :: xs => by simp [beqList, Value.beq_refl x, beqList_refl xs]
end

/-- The class of a Python exception, as a number (its constructor). -/
def PyExc.tag : PyExc → Nat
  | typeError _ => 0
  | valueError _ => 1
  | indexError _ => 2
  | keyError _ => 3
  | zeroDivisionError _ => 4
  | recursionError _ => 5

/-- The same answer, compared the way `diff` compares by default: a value
structurally, an error by its class, an exhausted run as itself. -/
def Outcome.same : Outcome → Outcome → Bool
  | ok a, ok b => Value.beq a b
  | exc a, exc b => a.tag == b.tag
  | exhausted, exhausted => true
  | _, _ => false

/-- The value a `return` without an expression gives. -/
def Outcome.unit : Outcome := .ok .none

/-- Runs `body` for each item of a list, threading the result; stops at the
first exception. -/
def forLoop (items : List Value) (body : Value → Outcome) : Outcome :=
  match items with
  | [] => .ok .none
  | x :: rest =>
    match body x with
    | .ok _ => forLoop rest body
    | .exc e => .exc e
    | .exhausted => .exhausted

end Testme
