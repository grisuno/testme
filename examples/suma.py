from testme import law


def suma(xs):
    return sum(xs)


@law(
    requires="is_int_list(l) and is_int_list(r)",
    ensures="suma(l) + suma(r) == suma(l + r)",
    proof="""simp only [«test_suma_append:requires/2», Outcome.ok.injEq] at requires
obtain ⟨hl, hr⟩ := Value.and_true requires
have hl := Value.isIntList_eq_true_of_truthy hl
obtain ⟨xs, rfl⟩ := Value.isIntList_list hl
obtain ⟨ys, rfl⟩ := Value.isIntList_list hr
simp [«test_suma_append:ensures/2», suma, Value.sum, Value.sumList_append,
  Value.add, Value.beq_refl]""",
)
def test_suma_append(l, r):
    assert suma(l) + suma(r) == suma(l + r)


@law(requires="True", ensures="suma([]) == 0", proof="rfl")
def test_sum_empty():
    assert suma([]) == 0
