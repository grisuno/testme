import Testme.Prim

namespace Testme

namespace Value

/-- Every element of a list is an integer. -/
def isIntList : Value → Value
  | list xs => bool (xs.all (fun v => match v with | int _ => true | _ => false))
  | _ => bool false

/-- Sum of the integers of a list. Non-integer elements are skipped until the
exception model lands (PLAN.md M5); under `isIntList` this is Python's `sum`. -/
def sumList : List Value → Int
  | [] => 0
  | int i :: rest => i + sumList rest
  | _ :: rest => sumList rest

/-- Python's `sum` over the modeled values. -/
def sum : Value → Value
  | list xs => int (sumList xs)
  | _ => none

def any : Value → Value
  | list xs => bool (xs.any truthy)
  | _ => none

def all : Value → Value
  | list xs => bool (xs.all truthy)
  | _ => none

def reversed : Value → Value
  | list xs => list xs.reverse
  | _ => none

def abs : Value → Value
  | int i => int (if i < 0 then -i else i)
  | _ => none

def toBool (v : Value) : Value := bool (truthy v)

def toTuple : Value → Value
  | list xs => tuple xs
  | tuple xs => tuple xs
  | _ => none

def toList : Value → Value
  | list xs => list xs
  | tuple xs => list xs
  | _ => none

/-- Render a value the way Python's `repr` does, for differential grounding. -/
partial def pyRepr : Value → String
  | none => "None"
  | bool b => if b then "True" else "False"
  | int i => toString i
  | str _ => "?"
  | bytes _ => "?"
  | tuple xs => match xs with
    | [x] => "(" ++ pyRepr x ++ ",)"
    | _ => "(" ++ pyList xs ++ ")"
  | list xs => "[" ++ pyList xs ++ "]"
  | dict kvs => "{" ++ pyList kvs ++ "}"
  | fset xs => "fset(" ++ pyList xs ++ ")"
where
  pyList : List Value → String
    | [] => ""
    | [x] => pyRepr x
    | x :: rest => pyRepr x ++ ", " ++ pyList rest

theorem sumList_append (xs ys : List Value) :
    sumList (xs ++ ys) = sumList xs + sumList ys := by
  induction xs with
  | nil => simp [sumList]
  | cons x rest ih =>
    cases x with
    | int i => simp [sumList, ih, Int.add_assoc]
    | _ => simp [sumList, ih]

/-- Python's `and` on two `Value`s: the first falsy operand, else the second. -/
theorem and_true {a b : Value} (h : (if truthy a then b else a) = .bool true) :
    truthy a = true ∧ b = .bool true := by
  by_cases ha : truthy a = true
  · simp [ha] at h
    exact ⟨ha, h⟩
  · simp [ha] at h
    subst h
    simp [truthy] at ha

theorem isIntList_eq_true_of_truthy {v : Value} (h : truthy (isIntList v) = true) :
    isIntList v = .bool true := by
  cases v with
  | list xs =>
    simp [isIntList, truthy, List.all_eq_true] at h ⊢
    exact h
  | _ => simp [isIntList, truthy] at h

theorem isIntList_list {v : Value} (h : isIntList v = .bool true) : ∃ xs, v = .list xs := by
  cases v <;> first | exact ⟨_, rfl⟩ | simp [isIntList] at h

end Value

end Testme
