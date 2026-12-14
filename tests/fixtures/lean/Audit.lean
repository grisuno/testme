import Testme

open Testme

theorem «audit_len_nil» : Value.len (.list []) = Value.int 0 := by rfl
