from testme import law


def total():
    s = 0
    for x in [1, 2, 3]:
        s = s + x
    return s


@law(requires="True", ensures="total() == 6", proof="simp [«test_total:ensures/0», total, Value.add, Value.beq]")
def test_total():
    assert total() == 6


def sum_all(xs):
    s = 0
    for x in xs:
        s = s + x
    return s


@law(
    requires="True",
    ensures="sum_all([1, 2, 3]) == 6",
    proof="simp [«test_sum_all:ensures/0», sum_all, sum_all.«sum_all:loop0», Value.add, Value.beq]",
)
def test_sum_all():
    assert sum_all([1, 2, 3]) == 6


def countdown(n):
    while n > 0:
        n = n - 1
    return n


@law(
    requires="True",
    ensures="countdown(3) == 0",
    proof="simp [«test_countdown:ensures/0», countdown, countdown.«countdown:loop0», Value.gt, Value.sub, Value.truthy, Value.beq]",
)
def test_countdown():
    assert countdown(3) == 0
