"""Verify the representation matrices, D4 conjugacy classes and all exercise values."""
from fractions import Fraction as F
from itertools import product
from cmath import exp
from math import pi


I = ((1, 0), (0, 1))
R = ((0, -1), (1, 0))
S = ((1, 0), (0, -1))


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def act(a, v):
    return tuple(sum(x*y for x, y in zip(row, v)) for row in a)


def power(a, n):
    out = I
    for _ in range(n):
        out = multiply(out, a)
    return out


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def norm_average(a, b):
    return tuple(tuple(F(x+y, 2) for x, y in zip(row_a, row_b)) for row_a, row_b in zip(a, b))


def group_product(g, h):
    a, b = g
    c, d = h
    return (a+(-1)**b*c) % 4, (b+d) % 2


def left_action(g, j):
    return (g[0]+(-1)**g[1]*j) % 4


def diagonal_character(r_sign, s_sign, reps):
    return tuple(r_sign**a*s_sign**b for a, b in reps)


def label(n, *items):
    print(f'RPT-E{n:02d}', *items)


def main():
    group = list(product(range(4), range(2)))
    identity = (0, 0)
    classes = [
        {identity}, {(2, 0)}, {(1, 0), (3, 0)}, {(0, 1), (2, 1)}, {(1, 1), (3, 1)}
    ]
    reps = [min(c) for c in classes]
    sizes = [len(c) for c in classes]

    def class_inner(a, b):
        return sum(F(weight*x*y, 8) for weight, x, y in zip(sizes, a, b))

    for g, cls in zip(reps, classes):
        inverses = {h: next(k for k in group if group_product(h, k) == identity) for h in group}
        assert {group_product(group_product(h, g), inverses[h]) for h in group} == cls

    full = tuple(sum(left_action(g, j) == j for j in range(4)) for g in reps)
    trivial = diagonal_character(1, 1, reps)
    alternating = diagonal_character(-1, 1, reps)
    plane = tuple(trace(multiply(power(R, a), power(S, b))) for a, b in reps)
    u, v = (1, 0, -1, 0), (0, 1, 0, -1)

    def permute(g, vector):
        return tuple(vector[next(k for k in range(4) if left_action(g, k) == j)] for j in range(4))

    assert permute((1, 0), u) == v and permute((1, 0), v) == tuple(-x for x in u)
    assert permute((0, 1), u) == u and permute((0, 1), v) == tuple(-x for x in v)
    assert full == (4, 0, 0, 2, 0) == tuple(sum(row) for row in zip(trivial, alternating, plane))
    assert alternating == (1, 1, -1, 1, -1) and plane == (2, -2, 0, 0, 0)
    assert class_inner(plane, plane) == 1
    print('Example', sizes, full, trivial, alternating, plane)

    omega = exp(2j*pi/3)
    a = ((-1, 0), (0, omega))
    kernel = [k for k in range(6) if all(abs(x-y) < 1e-12 for row, identity_row in zip(power(a, k), I)
                                         for x, y in zip(row, identity_row))]
    assert kernel == [0] and abs(trace(power(a, 3))) < 1e-12
    label(1, kernel, trace(power(a, 3)))

    a = ((0, -1), (1, -1))
    square = power(a, 2)
    discriminant = trace(a)**2-4*(a[0][0]*a[1][1]-a[0][1]*a[1][0])
    assert square == ((-1, 1), (-1, 0)) and power(a, 3) == I
    assert trace(a) == trace(square) == -1 and discriminant == -3
    assert abs(omega**2+omega+1) < 1e-12 and abs(omega**4+omega**2+1) < 1e-12
    label(2, square, trace(a), trace(square), discriminant)

    a, q = ((1, 2), (0, -1)), ((1, 0), (0, 0))
    conjugate = multiply(multiply(a, q), a)
    p = norm_average(q, conjugate)
    assert power(a, 2) == I and conjugate == ((1, 2), (0, 0)) and p == ((1, 1), (0, 0))
    assert multiply(p, p) == p and multiply(p, a) == multiply(a, p)
    assert act(p, (1, -1)) == (0, 0) and act(a, (1, -1)) == (-1, 1)
    label(3, conjugate, p, act(a, (1, -1)))

    t = ((1, 1), (0, 1))

    def mod3(matrix):
        return tuple(tuple(x % 3 for x in row) for row in matrix)

    assert mod3(power(t, 2)) == ((1, 2), (0, 1)) and mod3(power(t, 3)) == I
    possible = []
    for a in range(3):
        line = {(k*a % 3, k) for k in range(3)}
        image = tuple(value % 3 for value in act(t, (a, 1)))
        if image in line:
            possible.append(a)
    assert not possible
    label(4, mod3(power(t, 2)), mod3(power(t, 3)), 'no invariant complements')

    commuters = [row for row in product(range(-1, 2), repeat=4)
                 if all(multiply((row[:2], row[2:]), g) == multiply(g, (row[:2], row[2:])) for g in (R, S))]
    assert commuters == [(c, 0, 0, c) for c in (-1, 0, 1)]
    label(5, 'scalar commutant', commuters)

    row = (3, -1, -1, 1, -1)
    relevant = tuple(class_inner(row, chi) for chi in (trivial, alternating, plane, row))
    assert relevant == (0, 1, 1, 2) and row == tuple(a+b for a, b in zip(alternating, plane))
    label(6, relevant)

    regular = tuple(sum(group_product(g, h) == h for h in group) for g in reps)
    linear = [diagonal_character(a, b, reps) for a, b in product((1, -1), repeat=2)]
    rows = linear+[plane]
    for i, a in enumerate(rows):
        assert all(class_inner(a, b) == int(i == j) for j, b in enumerate(rows))
    mult = [class_inner(regular, row) for row in rows]
    assert regular == (8, 0, 0, 0, 0) and mult == [1, 1, 1, 1, 2]
    assert sum(row[0]**2 for row in rows) == sum(m*row[0] for m, row in zip(mult, rows)) == 8
    label(7, regular, mult)

    cosets = [tuple(g for g in group if g[1] == side) for side in (0, 1)]
    induced = tuple(sum(all(group_product(g, h) in coset for h in coset) for coset in cosets) for g in reps)
    assert induced == (2, 2, 2, 0, 0) and induced == tuple(a+b for a, b in zip(trivial, diagonal_character(1, -1, reps)))
    label(8, induced, [class_inner(induced, row) for row in rows])

    tensor = tuple(x*x for x in plane)
    mult = [class_inner(tensor, row) for row in rows]
    assert tensor == (4, 4, 0, 0, 0) and mult == [1, 1, 1, 1, 0]
    label(9, tensor, mult)

    a, b = [tuple(1j**(n*k) for k in range(4)) for n in (1, 3)]

    def inner(x, y, conjugate=True):
        return sum(u*(v.conjugate() if conjugate else v) for u, v in zip(x, y))/4

    vals = inner(a, a), inner(a, b), inner(a, a, False), inner(a, b, False)
    assert vals == (1, 0, 0, 1)
    label(10, vals)

    def shift(seq, offset):
        return tuple(seq[(i-offset) % 4] for i in range(4))

    def operator(seq):
        return tuple(2*x+p+q for x, p, q in zip(seq, shift(seq, 1), shift(seq, -1)))

    roots = (1, -1, 1j, -1j)
    theoretical = tuple(2+z+1/z for z in roots)
    assert theoretical == (4, 0, 2, 2)
    for root, value in zip(roots, theoretical):
        vec = tuple(root**i for i in range(4))
        assert operator(vec) == tuple(x*value for x in vec)
    seq = (1, 0, -1, 0)
    output = operator(seq)
    assert output == (2, 0, -2, 0) and operator(shift(seq, 1)) == shift(output, 1)
    label(11, theoretical, output)

    character = tuple(1+(-1)**(a+b) for a, b in reps)
    kernel = {(a, b) for a, b in group if ((1, 0), (0, (-1)**(a+b))) == I}
    via_character = set().union(*(cls for value, cls in zip(character, classes) if value == character[0]))
    assert character == (2, 2, 0, 0, 2) and kernel == via_character == {(0, 0), (2, 0), (1, 1), (3, 1)}
    label(12, character, sorted(kernel), len(kernel))


if __name__ == '__main__':
    main()
