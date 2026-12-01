from itertools import product
from math import gcd, lcm


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def matvec(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def matmul(left, right):
    return tuple(tuple(sum(a * b for a, b in zip(row, col))
                       for col in zip(*right)) for row in left)


def report(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    print(f"{name}: {actual}")


def lattice_member(matrix, vector):
    x, y = vector
    (a, b), (c, d) = matrix
    determinant = det(matrix)
    return (d * x - b * y) % determinant == 0 and (a * y - c * x) % determinant == 0


def main():
    initial = ((6, 4), (10, 8))
    steps = (((1, 0), (-1, 1)), ((1, -1), (0, 1)), ((1, 0), (-2, 1)))
    current = initial
    change = ((1, 0), (0, 1))
    traces = []
    for operation in steps:
        assert det(operation) == 1
        current = matmul(operation, current)
        change = matmul(operation, change)
        traces.append(current)
    report("Example row stages and U", (traces, change, det(change)),
           ([((6, 4), (4, 4)), ((2, 0), (4, 4)), ((2, 0), (0, 4))], ((2, -1), (-5, 3)), 1))
    coord = matvec(change, (3, 1))
    roots = (current[0][0], current[1][1])
    report("Example moduli, index, changed vector, residues",
           (roots, abs(det(initial)), coord, tuple(x % d for x, d in zip(coord, roots))),
           ((2, 4), 8, (5, -12), (1, 0)))

    values = [5 * n % 14 for n in range(14)]
    report("MO-E01 image cardinality, inverse of 5, preimage of 3, failing equivalent representative",
           (len(set(values)), values.index(1), values.index(3), (5 * 0 % 14, 5 * 7 % 14)),
           (14, 3, 9, (0, 7)))
    assert [n for n in range(-28, 29) if (5 * n) % 14 == 0] == [-28, -14, 0, 14, 28]

    lattice = ((4, 0), (2, 6))
    f = ((8, 10), (4, 7))
    representatives = list(product(range(4), range(6)))
    assert all(not lattice_member(lattice, (a - c, b - d))
               for (a, b), (c, d) in product(representatives, repeat=2) if (a, b) != (c, d))
    for x, y in product(range(-8, 9), repeat=2):
        q, r = divmod(x, 4)
        residual_y = (y - 2 * q) % 6
        assert lattice_member(lattice, (x - r, y - residual_y))
    report("MO-E02 membership and coset count",
           (tuple(lattice_member(lattice, v) for v in f), len(representatives)), ((True, False), 24))

    order_pair = (next(k for k in range(1, 19) if (k * 6) % 18 == 0),
                  next(k for k in range(1, 13) if (k * 3) % 12 == 0))
    group_elements = list(product(range(18), range(12)))
    all_annihilator = next(k for k in range(1, 37) if all((k*x) % 18 == (k*y) % 12 == 0
                                                        for x, y in group_elements))
    report("MO-E03 component orders, vector order, whole annihilator generator",
           (order_pair, lcm(*order_pair), all_annihilator), ((3, 4), 12, 36))

    hom = [a for a in range(18) if 12 * a % 18 == 0]
    image = sorted({6 * a % 18 for a in range(12)})
    kernel = [a for a in range(12) if 6 * a % 18 == 0]
    assert sorted({3 * k % 18 for k in range(6)}) == hom
    report("MO-E04 homomorphism values, kernel and image",
           (hom, kernel, image), ([0, 3, 6, 9, 12, 15], [0, 3, 6, 9], [0, 6, 12]))

    rank_one_change = ((1, 0), (-2, 1))
    t = matvec(rank_one_change, (5, 12))
    report("MO-E05 diagonalized relation, change determinant and final coordinates",
           (matvec(rank_one_change, (2, 4)), det(rank_one_change), (t[0] % 2, t[1])),
           ((2, 0), 1, (1, 2)))

    sections = [(a, 1) for a in range(10)]
    p = (3, 4)
    chosen = ((2 * p[1]) % 10, p[1])
    kernel_coord = ((p[0] - chosen[0]) % 10, 0)
    for a, m, n in product(range(10), range(-3, 4), range(-3, 4)):
        assert (a * (m + n)) % 10 == ((a * m) % 10 + (a * n) % 10) % 10
    report("MO-E06 section choices, chosen lift, kernel difference",
           (len(sections), chosen, kernel_coord), (10, (8, 4), (5, 0)))

    cover = [(v % 6) for v in range(12)]
    lifts = [v for v in range(12) if cover[v] == 1]
    report("MO-E07 image of i, kernel of p, lifts and their 6 multiples",
           ([0, 6], [v for v in range(12) if cover[v] == 0], lifts, [6 * v % 12 for v in lifts]),
           ([0, 6], [0, 6], [1, 7], [6, 6]))
    assert set(cover) == set(range(6))

    ideal = sorted({2 * a % 8 for a in range(8)})
    ann = [r for r in range(8) if all(r * x % 8 == 0 for x in ideal)]
    report("MO-E08 principal ideal and annihilator", (ideal, ann), ([0, 2, 4, 6], [0, 4]))
    assert len(ideal) not in {8**n for n in (0, 1, 2)}

    t_matrix = ((0, 2), (1, 0))
    orbit = [(1, 0)]
    for _ in range(3):
        orbit.append(tuple(x % 3 for x in matvec(t_matrix, orbit[-1])))
    polys = [((a, b), tuple((a * x + b * y) % 3 for x, y in zip(*orbit[:2])))
             for a, b in product(range(3), repeat=2)]
    assert len({v for _, v in polys}) == 9
    assert tuple((a + b) % 3 for a, b in zip(orbit[0], orbit[2])) == (0, 0)
    report("MO-E09 orbit, distinct residues, polynomial values", (orbit, len(polys), [(x*x+1) % 3 for x in range(3)]),
           ([(1, 0), (0, 1), (2, 0), (0, 2)], 9, [1, 2, 2]))

    a10 = ((3, 6), (5, 6))
    left10 = ((2, -1), (5, -3))
    right10 = ((1, -6), (0, 1))
    diag10 = matmul(matmul(left10, a10), right10)
    report("MO-E10 transformations, Smith form, determinant magnitude",
           ((det(left10), det(right10)), diag10, abs(det(a10))), ((-1, 1), ((1, 0), (0, 12)), 12))

    modulus = gcd(10, 15)
    bilinear = lambda a, b: a * b % modulus
    for a, b in product(range(10), range(15)):
        assert bilinear(a + 10, b + 15) == bilinear(a, b)
        assert all(bilinear((a + x) % 10, b) == (bilinear(a, b) + bilinear(x, b)) % modulus
                   for x in range(10))
        assert all(bilinear(a, (b + x) % 15) == (bilinear(a, b) + bilinear(a, x)) % modulus
                   for x in range(15))
    report("MO-E11 cyclic order, multiplication sample", (modulus, bilinear(3, 7)), (5, 1))

    tensor_image = {4 * x % 6 for x in range(6)}
    tensor_kernel = {x for x in range(6) if 4 * x % 6 == 0}
    follow = {x % 2 for x in range(6)}
    follow_kernel = {x for x in range(6) if x % 2 == 0}
    report("MO-E12 first kernel and image, second image and kernel",
           (tensor_kernel, tensor_image, follow, follow_kernel), ({0, 3}, {0, 2, 4}, {0, 1}, {0, 2, 4}))

    count = 0
    for point in product(range(-8, 9), repeat=2):
        u, v = matvec(change, point)
        assert lattice_member(initial, point) == (u % 2 == v % 4 == 0)
        u, v = matvec(left10, point)
        assert lattice_member(a10, point) == (v % 12 == 0)
        u, v = matvec(rank_one_change, point)
        assert (point[0] % 2 == 0 and point[1] == 2*point[0]) == (u % 2 == 0 and v == 0)
        count += 3
    report("Project cross-checks on three original lattices", count, 867)


if __name__ == "__main__":
    main()
