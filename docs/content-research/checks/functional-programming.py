"""Run the example and practice checks for 函数式编程基础."""

from functools import reduce
from itertools import product
from operator import add, sub


def compose(first, second):
    return lambda x: second(first(x))


def make_offset(k):
    return lambda x: x + k


def square(x):
    return x * x


def fold_right(function, initial, xs):
    if not xs:
        return initial
    return function(xs[0], fold_right(function, initial, xs[1:]))


def sum_nonnegative(xs):
    if not xs:
        return 0
    current = xs[0] if xs[0] >= 0 else 0
    return current + sum_nonnegative(xs[1:])


def main():
    original = (-3, 2, 4)
    offset = make_offset(2)
    intermediate = tuple(map(offset, original))
    separate = tuple(map(square, intermediate))
    fused = tuple(map(compose(offset, square), original))
    reverse = tuple(map(compose(square, offset), original))
    assert intermediate == (-1, 4, 6)
    assert separate == fused == (1, 16, 36) and reverse == (11, 6, 18)
    for length in range(5):
        for xs in product(range(-2, 3), repeat=length):
            assert tuple(map(square, tuple(map(offset, xs)))) == tuple((x + 2) ** 2 for x in xs)
    assert original == (-3, 2, 4)
    print('Example: (-1,4,6) -> (1,16,36); fused matches; reverse (11,6,18); 781 fusion fixtures passed')

    a = [2, 4]
    alias = a
    a.append(6)
    assert a == alias == [2, 4, 6] and alias is a
    a = [2, 4]
    alias = a
    copy = (*a, 6)
    assert a == alias == [2, 4] and copy == (2, 4, 6)
    print('FP-E01: aliases see mutation, new tuple leaves [2,4] unchanged')

    first, second = make_offset(3), make_offset(-2)
    assert [tuple(map(function, (-1, 2))) for function in (first, second, first)] == [(2, 5), (-3, 0), (2, 5)]
    print('FP-E02: (2,5), (-3,0), (2,5)')

    def square_minus_one(x):
        return x * x - 1

    assert tuple(map(square_minus_one, (-2, 0, 3))) == (3, -1, 8)
    assert tuple(map(square_minus_one, ())) == ()
    print('FP-E03: (3,-1,8); empty maps to ()')

    def keep(x):
        return abs(x) < 5 and x % 2 == 0

    assert tuple(filter(keep, (-6, -4, -2, 0, 3, 4, 6, 5, -5))) == (-4, -2, 0, 4)
    print('FP-E04: (-4,-2,0,4); boundaries 5 and -5 excluded')

    steps = [reduce(sub, (2, 5, 6)[:i], 10) for i in range(1, 4)]
    assert steps == [8, 3, -3]
    tail_steps = [fold_right(sub, 10, (2, 5, 6)[i:]) for i in (2, 1, 0)]
    assert tail_steps == [-4, 9, -7]
    assert reduce(sub, (), 10) == fold_right(sub, 10, ()) == 10
    print('FP-E05: left partial results', steps, '; right partial results', tail_steps)

    assert sum_nonnegative((3, -4, 2, -1, 0)) == 5
    assert sum_nonnegative(()) == sum_nonnegative((-2, -1)) == 0
    print('FP-E06: 5 on mixed input, 0 on both empty and negative-only input')

    q = [1, 2]
    t = (q, 9)
    snapshot = (tuple(q), 9)
    q.append(3)
    assert t == ([1, 2, 3], 9) and snapshot == ((1, 2), 9)
    print('FP-E07: live', t, '; snapshot', snapshot)

    xs = (-3, 2)
    nonnegative = lambda x: x >= 0
    assert tuple(filter(nonnegative, map(abs, xs))) == (3, 2)
    assert tuple(map(abs, filter(nonnegative, xs))) == (2,)
    print('FP-E08: map then filter (3,2), filter then map (2,)')

    assert reduce(add, map(lambda x: -3 * x, (2, -1, 4)), 0) == -3 * sum((2, -1, 4)) == -15
    assert reduce(add, map(lambda x: 3 * x, ()), 0) == 3 * sum(()) == 0
    print('FP-E09: both sides -15; zero on empty input')

    subtract_two = make_offset(-2)
    assert tuple(map(compose(subtract_two, square), (5, 2))) == (9, 0)
    assert tuple(map(compose(square, subtract_two), (5, 2))) == (23, 2)
    print('FP-E10: (9,0) versus (23,2)')

    def summarize(rows):
        valid = tuple(filter(lambda row: row[1] >= 0, rows))
        return tuple(map(lambda row: row[0], valid)), sum(map(lambda row: row[1], valid))

    assert summarize((('A', 3), ('B', -2), ('A', 1), ('C', 5))) == (('A', 'A', 'C'), 9)
    assert summarize((('N', -3),)) == summarize(()) == ((), 0)
    print('FP-E11: ((A,A,C),9); empty/negative-only -> ((),0)')

    stream = map(square, (1, 2, 3))
    stored = tuple(stream)
    assert stored == (1, 4, 9) and tuple(stream) == ()
    assert tuple(stored) == tuple(stored) == tuple(map(square, (1, 2, 3)))
    print('FP-E12: first consumption (1,4,9), second (), cached and rebuilt both (1,4,9)')


if __name__ == '__main__':
    main()
