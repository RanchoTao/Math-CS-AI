"""Run the lesson, exercise, and project checks using only Python's standard library."""

from itertools import product


class Bin:
    def __init__(self, capacity, start):
        if type(capacity) is not int or type(start) is not int:
            raise ValueError("use integer capacity and starting stock")
        if not 0 <= start <= capacity:
            raise ValueError("starting stock is outside capacity")
        self._capacity = capacity
        self._stock = start

    def put(self, quantity):
        if type(quantity) is not int or quantity <= 0:
            return False
        if quantity > self._capacity - self._stock:
            return False
        self._stock += quantity
        return True

    def take(self, quantity):
        if type(quantity) is not int or quantity <= 0:
            return False
        if quantity > self._stock:
            return False
        self._stock -= quantity
        return True

    def stock(self):
        return self._stock


class Tally:
    def __init__(self, value):
        self.value = value

    def bump(self, delta):
        self.value += delta
        return self.value


class SharedTagLog:
    tags = []

    def push(self, tag):
        self.tags.append(tag)


class TagLog:
    def __init__(self):
        self.tags = []

    def push(self, tag):
        self.tags.append(tag)


class NoteLog:
    def __init__(self):
        self._notes = []

    def add(self, text):
        self._notes.append(text)

    def snapshot(self):
        return list(self._notes)


class RoomGroup:
    def __init__(self, left, right):
        self._bins = [left, right]

    def _bin_at(self, index):
        if type(index) is not int or not 0 <= index < len(self._bins):
            raise IndexError(index)
        return self._bins[index]

    def topup(self, index, quantity):
        return self._bin_at(index).put(quantity)

    def remove(self, index, quantity):
        return self._bin_at(index).take(quantity)

    def total(self):
        return self._bins[0].stock() + self._bins[1].stock()


class Dispatch:
    def fee(self, units):
        return 4 * units


class WeekendDispatch(Dispatch):
    def fee(self, units):
        return super().fee(units) + 3


class BoxShipment:
    def __init__(self, size):
        self.size = size

    def cost(self):
        return 2 * self.size + 1


class Envelope:
    def cost(self):
        return 3


class EvenBin(Bin):
    def put(self, quantity):
        if type(quantity) is not int or quantity % 2 != 0:
            return False
        return super().put(quantity)


class Missing:
    pass


class NeedsZone:
    def cost(self, zone):
        raise AssertionError("this method body should not run")


class CounterBin:
    """The same interface implemented with available spaces."""

    def __init__(self, capacity, start):
        if type(capacity) is not int or type(start) is not int:
            raise ValueError("use integer capacity and starting stock")
        if not 0 <= start <= capacity:
            raise ValueError("starting stock is outside capacity")
        self._capacity = capacity
        self._spaces = capacity - start

    def put(self, quantity):
        if type(quantity) is not int or not 0 < quantity <= self._spaces:
            return False
        self._spaces -= quantity
        return True

    def take(self, quantity):
        if type(quantity) is not int or not 0 < quantity <= self.stock():
            return False
        self._spaces += quantity
        return True

    def stock(self):
        return self._capacity - self._spaces


def cost_all(items):
    total = 0
    for item in items:
        total += item.cost()
    return total


def run_operations(box, operations):
    returns = []
    levels = []
    for action, quantity in operations:
        if action == "put":
            accepted = box.put(quantity)
        else:
            assert action == "take"
            accepted = box.take(quantity)
        returns.append(accepted)
        levels.append(box.stock())
    return returns, levels


def model_operations(capacity, start, operations):
    returns = []
    levels = []
    level = start
    for action, quantity in operations:
        assert action in ("put", "take")
        assert type(quantity) is int
        candidate = level + quantity if action == "put" else level - quantity
        accepted = quantity > 0 and 0 <= candidate <= capacity
        if accepted:
            level = candidate
        returns.append(accepted)
        levels.append(level)
    return returns, levels


def expect_error(error_type, run, *args):
    try:
        run(*args)
    except error_type:
        return
    raise AssertionError(f"expected {error_type.__name__}")


def check_lesson():
    left, right = Bin(9, 4), Bin(8, 1)
    assert left.stock() == 4 and 9 - left.stock() == 5
    actions = (("put", 3), ("put", 4), ("take", 5), ("take", 3), ("put", 7))
    returns, levels = run_operations(left, actions)
    assert returns == [True, False, True, False, True]
    assert levels == [7, 7, 2, 2, 9]
    assert (returns, levels) == model_operations(9, 4, actions)
    assert 9 - levels[0] == 2 and 9 - levels[3] == 7
    assert left.stock() == 4 + 3 - 5 + 7 == 9
    assert right.stock() == 1
    print(f"lesson: returns={returns}, stock={[4] + levels}, other={right.stock()}")


def check_exercises():
    first, second = Tally(2), Tally(5)
    assert first.bump(3) == 5 and (first.value, second.value) == (5, 5)
    assert second.bump(-2) == 3 and (first.value, second.value) == (5, 3)
    print("OO-E01: returns (5, 3), states (5, 5) and (5, 3)")

    first, third = Tally(1), Tally(1)
    alias = first
    assert alias.bump(4) == 5
    assert (first.value, alias.value, third.value) == (5, 5, 1)
    assert first is alias and first is not third
    print("OO-E02: (5, 5, 1), identities True and False")

    first, second = SharedTagLog(), SharedTagLog()
    first.push("m")
    second.push("n")
    assert first.tags is second.tags and second.tags == ["m", "n"]
    first, second = TagLog(), TagLog()
    first.push("m")
    second.push("n")
    assert first.tags == ["m"] and second.tags == ["n"]
    assert first.tags is not second.tags
    first.push("extra")
    assert second.tags == ["n"]
    print("OO-E03: shared ['m', 'n']; fixed ['m'] and ['n']")

    box = Bin(5, 2)
    operations = (
        ("put", 3), ("put", 1), ("take", 0), ("take", 5),
        ("take", 1), ("put", -2), ("put", 1.5), ("put", True),
    )
    returns, levels = run_operations(box, operations)
    assert returns == [True, False, False, True, False, False, False, False]
    assert levels == [5, 5, 5, 0, 0, 0, 0, 0]
    zero = Bin(0, 0)
    assert zero.put(1) is False and zero.take(1) is False and zero.stock() == 0
    for invalid in ((2, 3), (-1, 0), (2, -1), (2, True), (2.5, 0)):
        expect_error(ValueError, Bin, *invalid)
    print(f"OO-E04: {returns}; {levels}; zero capacity and constructor checks passed")

    log = NoteLog()
    log.add("m")
    old = log.snapshot()
    old.append("ghost")
    assert log.snapshot() == ["m"]
    log.add("n")
    assert log.snapshot() == ["m", "n"] and old == ["m", "ghost"]
    print("OO-E05: ['m'], ['m', 'n']; old ['m', 'ghost']")

    left, right = Bin(4, 1), Bin(6, 3)
    group = RoomGroup(left, right)
    assert group.topup(0, 2) is True and left.stock() == 3
    assert group.topup(1, 4) is False and right.stock() == 3
    assert group.total() == 6
    for bad_index in (-1, 2, True):
        expect_error(IndexError, group.topup, bad_index, 1)
    assert group.total() == 6
    print("OO-E06: True, False, total 6; bad indices rejected")

    ordinary, weekend = Dispatch(), WeekendDispatch()
    assert (ordinary.fee(0), ordinary.fee(5)) == (0, 20)
    assert (weekend.fee(0), weekend.fee(5)) == (3, 23)
    print("OO-E07: ordinary (0, 20), weekend (3, 23)")

    shipments = [BoxShipment(3), Envelope(), BoxShipment(0)]
    assert [item.cost() for item in shipments] == [7, 3, 1]
    assert cost_all(shipments) == 11 and cost_all([]) == 0
    print("OO-E08: individual costs [7, 3, 1], totals 11 and 0")

    ordinary, even = Bin(5, 2), EvenBin(5, 2)
    assert ordinary.put(1) is True and ordinary.stock() == 3
    assert even.put(1) is False and even.stock() == 2
    print("OO-E09: base (True, 3), subclass (False, 2)")

    expect_error(AttributeError, cost_all, [Missing()])
    expect_error(TypeError, cost_all, [NeedsZone()])
    assert cost_all(shipments) == 11
    print("OO-E10: AttributeError, TypeError; valid input still produces 11")

    box = Bin(5, 2)
    assert 5 - box.stock() == 3 and box.put(4) is False and box.stock() == 2
    box._stock = 99  # Deliberate demonstration outside the interface.
    assert box.stock() == 99
    print("OO-E11: guarded call (False, 2), direct field write 99")

    fixed = (("take", 2), ("take", 1), ("put", 4), ("put", 1), ("take", 4))
    expected = [True, False, True, False, True], [0, 0, 4, 4, 0]
    assert run_operations(Bin(4, 2), fixed) == model_operations(4, 2, fixed) == expected
    possible = list(product(("put", "take"), range(4)))
    capacity_start_pairs = 0
    histories = 0
    for capacity in range(4):
        for start in range(capacity + 1):
            capacity_start_pairs += 1
            for actions in product(possible, repeat=3):
                assert run_operations(Bin(capacity, start), actions) == model_operations(capacity, start, actions)
                histories += 1
    assert capacity_start_pairs == 10 and len(possible) == 8 and histories == 5120
    print(f"OO-E12: fixed sequence {expected}; {histories} exhaustive histories passed")


def check_project():
    for left_type in (Bin, CounterBin):
        left, right = left_type(3, 1), Bin(5, 4)
        group = RoomGroup(left, right)
        assert group.topup(0, 2) is True and right.stock() == 4
        assert group.topup(0, 1) is False and left.stock() == 3
        assert group.remove(1, 4) is True and right.stock() == 0
        assert group.total() == 3
        expect_error(IndexError, group.topup, 2, 1)
        assert group.total() == 3
    print("project: both implementations return True, False, True and total 3; invalid index rejected")


if __name__ == "__main__":
    check_lesson()
    check_exercises()
    check_project()
    print("PASS: object-oriented-programming")
