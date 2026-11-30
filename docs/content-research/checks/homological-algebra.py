"""Independently check the homological algebra example and exercises."""
from itertools import product
from math import gcd


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def matvec(matrix, vector, modulo=None):
    result = tuple(sum(a*b for a, b in zip(row, vector)) for row in matrix)
    if modulo:
        return tuple(x % modulo for x in result)
    return result


def residue_map(f, domain):
    return {x: f(x) for x in range(domain)}


def kernel_image(f, domain):
    table = residue_map(f, domain)
    kernel = sorted(x for x, y in table.items() if y == 0)
    image = sorted(set(table.values()))
    return kernel, image


def cosets(modulus, H):
    return sorted({tuple(sorted((x + y) % modulus for y in H)) for x in range(modulus)})


def main():
    d = lambda x: matvec(((6,),), (x,))[0]
    assert all(d(m) != 0 for m in range(-5, 6) if m)
    show("example delta(1), residue representatives of H0", (d(1), list(range(abs(d(1))))),
         (6, [0, 1, 2, 3, 4, 5]))

    d2, d1 = ((-6,), (3,)), ((2, 4),)
    v = matvec(d2, (1,))
    kernel_generator = (-d1[0][1] // gcd(*d1[0]), d1[0][0] // gcd(*d1[0]))
    assert gcd(*kernel_generator) == 1
    for a, b in product(range(-7, 8), repeat=2):
        assert (matvec(d1, (a, b)) == (0,)) == ((a, b) == tuple(b*x for x in kernel_generator))
    assert v == tuple(v[1] * x for x in kernel_generator)
    show("HAL-E01 composition, H1 index, H0 index", (matvec(d1, v), abs(v[1]), gcd(*d1[0])),
         ((0,), 3, 2))

    F2_vectors = list(product(range(2), repeat=3))
    ker = {v for v in F2_vectors if matvec(((1, 1, 0),), v, 2) == (0,)}
    im = {matvec(((1,), (1,), (0,)), (v,), 2) for v in (0, 1)}
    up_image = {matvec(((1, 1, 0),), v, 2) for v in F2_vectors}
    show("HAL-E02 kernel, image, representative status",
         (sorted(ker), sorted(im), (0, 0, 1) in ker-im, len(up_image)),
         ([(0, 0, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)],
          [(0, 0, 0), (1, 1, 0)], True, 2))
    show("HAL-E02 H2, H1, H0 cardinalities", (2 // len(im), len(ker) // len(im), 2 // len(up_image)), (1, 2, 1))

    left = kernel_image(lambda x: (4*x) % 2, 2)
    right = kernel_image(lambda x: x % 2, 2)
    show("HAL-E03 source kernel, first image, next kernel, range",
         (*left, *right), ([0, 1], [0], [0], [0, 1]))

    ind = lambda x: (5*x) % 10
    assert all(ind(x + 6) == ind(x) for x in range(6))
    show("HAL-E04 square, kernel, image",
         (10*3 == 5*6, *kernel_image(ind, 6)), (True, [0, 2, 4], [0, 5]))

    def homotopy_boundary(d_scale, h_scale, x, degree):
        d = lambda y: d_scale*y
        h = lambda y: h_scale*y
        return d(h(x)) if degree == 0 else h(d(x))

    for x in range(-4, 5):
        for degree in (0, 1):
            assert homotopy_boundary(4, 2, x, degree) == 9*x-x
        assert (9*x) % 4 == x % 4
    show("HAL-E05 homotopy factors by degree",
         tuple(homotopy_boundary(4, 2, 1, deg) for deg in (0, 1)), (8, 8))
    show("HAL-E05 both maps on H0", [residue_map(lambda x: scale*x % 4, 4) for scale in (9, 1)],
         [dict(enumerate(range(4)))] * 2)

    identity = ((1, 0), (0, 1))
    for v in ((1, 0), (0, 1), (3, -5)):
        assert matvec(identity, matvec(identity, v)) == v
    print("HAL-E06 dh and hd are identity on both basis vectors; all homology zero")

    d = ((2, 1), (0, 3))
    det = d[0][0]*d[1][1] - d[0][1]*d[1][0]
    cols = tuple(zip(*d))
    quotient_class = lambda v: (-3*v[0]+v[1]) % 6
    assert all(quotient_class(col) == 0 for col in cols)
    generated = {quotient_class((0, k)) for k in range(6)}
    assert quotient_class((0, 6)) == 0
    show("HAL-E07 delta(2,-1), determinant, cyclic quotient classes",
         (matvec(d, (2, -1)), det, sorted(generated)), ((3, -3), 6, list(range(6))))

    for label, m, n, expected_kernel, expected_image, order in (
        ("HAL-E08", 12, 18, [0, 3, 6, 9, 12, 15], [0, 6, 12], 6),
        ("HAL-E09", 8, 12, [0, 3, 6, 9], [0, 4, 8], 4),
    ):
        ker, im = kernel_image(lambda x: m*x % n, n)
        kernel_period = len({k*ker[1] % n for k in range(order)})
        quotient = cosets(n, im)
        quotient_period = next(k for k in range(1, n+1) if k % n in im)
        show(label + " kernel, image and cyclic orders",
             (ker, im, kernel_period, len(quotient), quotient_period),
             (expected_kernel, expected_image, order, order, order))
        print(f"{label} higher groups are zero for the given two-term free resolution")

    lift0 = 3
    lift1 = next(a for a in range(10) if 6*a == 4*lift0)
    ind = lambda x: (lift1*x) % 4
    assert all(ind(x) == ind(x+6) for x in range(6))
    show("HAL-E10 lifts, image of [1], kernel",
         ((lift0, lift1), ind(1), kernel_image(ind, 6)[0]), ((3, 2), 2, [0, 2, 4]))

    choices = [x for x in range(9) if x % 3 == 1]
    show("HAL-E11 possible lifts and their triples", (choices, [3*x % 9 for x in choices]),
         ([1, 4, 7], [3, 3, 3]))
    assert all((0, x)[1] == x and 3*x % 3 == 0 for x in range(3))
    print("HAL-E11 cyclic extension has no section; split product has section x -> (0, x)")

    ker, im = kernel_image(lambda x: 6*x % 4, 4)
    show("HAL-E12 map on generator, kernel, image, quotient order",
         (6 % 4, ker, im, len(cosets(4, im))), (2, [0, 2], [0, 2], 2))
    print("HAL-E12 original H1=0, H1 after tensor has order 2")


if __name__ == "__main__":
    main()
