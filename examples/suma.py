from testme import law


def suma(xs):
    return sum(xs)


@law(
    requires="is_int_list(l) and is_int_list(r)",
    ensures="suma(l) + suma(r) == suma(l + r)",
)
def test_suma_append(l, r):
    assert suma(l) + suma(r) == suma(l + r)
