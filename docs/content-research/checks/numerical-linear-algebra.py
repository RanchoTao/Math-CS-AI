from decimal import Decimal, localcontext
from fractions import Fraction as Q
from struct import pack, unpack


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def matmul(left, right):
    cols = tuple(zip(*right))
    return tuple(tuple(dot(row, col) for col in cols) for row in left)


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def add_scaled(x, factor, d):
    return tuple(a + factor * b for a, b in zip(x, d))


def gram(matrix):
    return matmul(tuple(zip(*matrix)), matrix)


def det(matrix):
    (a, b), (c, d) = matrix
    return a * d - b * c


def triangular_qr_example(epsilon, b):
    x2 = b[1] / epsilon
    return (b[0] - x2, x2), (0, 0, b[2])


def binary32(value):
    return unpack("<f", pack("<f", float(value)))[0]


def report(name, got, expected):
    assert got == expected, (name, got, expected)
    print(f"{name}: {got}")


def tridiagonal_csr(n):
    offset = [0]
    column, value = [], []
    for i in range(n):
        for j in range(max(i - 1, 0), min(i + 2, n)):
            column.append(j)
            value.append(2 if j == i else -1)
        offset.append(len(value))
    return offset, column, value


def csr_product(offset, columns, values, x):
    return tuple(sum(values[k] * x[columns[k]] for k in range(lo, hi))
                 for lo, hi in zip(offset, offset[1:]))


def main():
    eps = Q(1, 2**13)
    A = ((1, 1), (0, eps), (0, 0))
    b = (2, eps, 3)
    x, r = triangular_qr_example(eps, b)
    assert r == sub(b, matvec(A, x)) and matvec(tuple(zip(*A)), r) == (0, 0)
    matrix = gram(A)
    matrix_single = tuple(tuple(binary32(x) for x in row) for row in matrix)
    report("Example exact x, r, Gram determinant, binary32 Gram and determinant",
           (x, r, det(matrix), matrix_single, det(matrix_single)),
           ((1, 1), (0, 0, 3), Q(1, 2**26), ((1.0, 1.0), (1.0, 1.0)), 0))
    assert binary32(eps) == eps and binary32(1 + Q(1, 2**23)) > 1
    with localcontext() as context:
        context.prec = 45
        e = Decimal(eps.numerator) / eps.denominator
        diagonal_sum = 2 + e**2
        lambda_max = (diagonal_sum + (diagonal_sum**2 - 4 * e**2).sqrt()) / 2
        condition = lambda_max / e
        assert abs(condition - Decimal(16384)) < Decimal("0.0001")
        print(f"Example spectral condition of A: {condition:.8f}; of Gram: {condition**2:.4f}")

    scaled = ((1, 0), (0, Q(1, 1000)))
    b1, x1, xhat = (1, Q(1, 1000)), (1, 1), (1, 0)
    maxabs = lambda vector: max(abs(a) for a in vector)
    relative_residual = Q(maxabs(sub(b1, matvec(scaled, xhat)))) / maxabs(b1)
    forward = Q(maxabs(sub(x1, xhat)), maxabs(x1))
    condition_1 = max(scaled[0][0], scaled[1][1]) / scaled[1][1]
    report("NL-E01 relative residual, forward error, condition, bound",
           (relative_residual, forward, condition_1, condition_1 * relative_residual), (Q(1, 1000), 1, 1000, 1))

    A2, b2 = ((1, 3), (4, 2)), (7, 8)
    P2 = ((0, 1), (1, 0))
    swapped = matmul(P2, A2)
    multiplier = Q(swapped[1][0], swapped[0][0])
    L2 = ((1, 0), (multiplier, 1))
    U2 = (swapped[0], add_scaled(swapped[1], -multiplier, swapped[0]))
    y = (b2[1], b2[0] - multiplier * b2[1])
    xsecond = y[1] / U2[1][1]
    solution = ((y[0] - U2[0][1] * xsecond) / U2[0][0], xsecond)
    assert matmul(L2, U2) == swapped and matvec(A2, solution) == b2
    report("NL-E02 L, U, intermediate and solution", (L2, U2, y, solution),
           (((1, 0), (Q(1, 4), 1)), ((4, 2), (0, Q(5, 2))), (8, 5), (1, 2)))

    lower = ((3, 0), (2, 3))
    rhs3 = (21, 32)
    yf = (Q(rhs3[0], 3), (rhs3[1] - Q(rhs3[0], 3) * 2) / 3)
    x_next = yf[1] / 3
    xf = ((yf[0] - 2 * x_next) / 3, x_next)
    check3 = matmul(lower, tuple(zip(*lower)))
    report("NL-E03 L L^T, determinant, triangular solution and final solution",
           (check3, det(check3), yf, xf), (((9, 6), (6, 13)), 81, (7, 6), (1, 2)))
    assert matvec(check3, xf) == rhs3

    A4 = ((1, 2), (2, 1), (2, -2))
    Q4 = tuple(tuple(Q(a, 3) for a in row) for row in A4)
    assert gram(Q4) == ((1, 0), (0, 1))
    Qtb = matvec(tuple(zip(*Q4)), (1, 1, 1))
    cx = tuple(q / 3 for q in Qtb)
    r4 = sub((1, 1, 1), matvec(A4, cx))
    assert matvec(tuple(zip(*A4)), r4) == (0, 0)
    report("NL-E04 projection coefficients, residual and squared norm",
           (cx, r4, dot(r4, r4)), ((Q(5, 9), Q(1, 9)), (Q(2, 9), Q(-2, 9), Q(1, 9)), Q(1, 9)))

    A5 = ((3, 0), (0, Q(1, 5)))
    b5 = (6, 1)
    exact5 = tuple(Q(target) / scale for target, scale in zip(b5, (3, Q(1, 5))))
    truncated = (Q(6, 3), 0)
    error5 = sub(b5, matvec(A5, truncated))
    report("NL-E05 exact, truncated, original residual and approximation norm",
           (exact5, truncated, error5, A5[1][1]), ((2, 5), (2, 0), (0, 1), Q(1, 5)))

    A6 = ((2, 0), (0, Q(1, 4)), (0, 0))
    gram6 = gram(A6)
    ratio6 = Q(2) / Q(1, 4)
    report("NL-E06 Gram and spectral condition numbers",
           (gram6, ratio6, gram6[0][0] / gram6[1][1], ratio6),
           (((4, 0), (0, Q(1, 16))), 8, 64, 8))

    projected = tuple(Q(3, 5) * a for a in (1, 2))
    family = [(3 - 2*t, t) for t in (Q(-2), Q(0), Q(6, 5), Q(2))]
    assert [dot(row, (1, 2)) for row in family] == [3] * len(family)
    assert all(dot(row, row) >= dot(projected, projected) for row in family)
    report("NL-E07 minimum-norm solution and squared norm", (projected, dot(projected, projected)),
           ((Q(3, 5), Q(6, 5)), Q(9, 5)))

    large, small = float(2**54), 0.75
    report("NL-E08 exact sum and both binary64 orders",
           (2**54 + Q(3, 4) - 2**54, (large + small) - large, (large - large) + small),
           (Q(3, 4), 0.0, 0.75))

    power = ((5, 0), (0, 2))
    v = matvec(power, matvec(power, (1, 1)))
    other = matvec(power, matvec(power, (0, 1)))
    rayleigh = lambda v: Q(dot(v, matvec(power, v)), dot(v, v))
    report("NL-E09 vector, ratio, Rayleigh, alternate estimate",
           (v, Q(v[1], v[0]), rayleigh(v), rayleigh(other)), ((25, 4), Q(4, 25), Q(3157, 641), 2))

    A10, rhs10 = ((4, 1), (1, 3)), (1, 2)
    x10, residual, d = (0, 0), rhs10, rhs10
    traces = []
    for step in range(2):
        Ap = matvec(A10, d)
        rs = dot(residual, residual)
        alpha = Q(rs, dot(d, Ap))
        x10 = add_scaled(x10, alpha, d)
        r_new = add_scaled(residual, -alpha, Ap)
        assert r_new == sub(rhs10, matvec(A10, x10))
        assert dot(r_new, residual) == 0
        beta = Q(dot(r_new, r_new), rs)
        traces.append((alpha, x10, r_new, beta))
        d = add_scaled(r_new, beta, d)
        residual = r_new
    report("NL-E10 first alpha, x, residual, beta", traces[0],
           (Q(1, 4), (Q(1, 4), Q(1, 2)), (Q(-1, 2), Q(1, 4)), Q(1, 16)))
    report("NL-E10 second solution and residual", (traces[1][1], traces[1][2]),
           ((Q(1, 11), Q(7, 11)), (0, 0)))

    change11 = eps / 64
    new_x, new_r = triangular_qr_example(eps, (2, eps + change11, 3))
    delta = sub(new_x, x)
    report("NL-E11 perturbed solution, maximum change ratio and residual",
           (new_x, maxabs(delta) / change11, new_r),
           ((Q(63, 64), Q(65, 64)), 8192, (0, 0, 3)))
    assert triangular_qr_example(eps / 2, (2, eps / 2 + change11 / 2, 3))[0] == new_x

    n = 6
    offset, indices, values = tridiagonal_csr(n)
    x12 = (1, 0, 2, 0, 3, 0)
    sparse = csr_product(offset, indices, values, x12)
    dense = tuple(tuple(2 if i == j else -1 if abs(i-j) == 1 else 0 for j in range(n)) for i in range(n))
    assert sparse == matvec(dense, x12)
    report("NL-E12 row offsets, nnz, dense slots and product",
           (offset, len(values), n*n, sparse),
           ([0, 2, 5, 8, 11, 14, 16], 16, 36, (2, -3, 4, -5, 6, -3)))

    ranks = []
    for k in (8, 11, 12, 13, 16):
        e = Q(1, 2**k)
        raw = ((1, 1), (0, e), (0, 0))
        rounded = tuple(tuple(binary32(z) for z in row) for row in gram(raw))
        assert triangular_qr_example(e, (2, e, 3)) == ((1, 1), (0, 0, 3))
        ranks.append((k, 2 if det(rounded) else 1))
    report("Project exponents and rounded-Gram ranks",
           ranks, [(8, 2), (11, 2), (12, 1), (13, 1), (16, 1)])
    formats = []
    for n in (6, 24):
        offset, col, values = tridiagonal_csr(n)
        formats.append((n, len(values), len(col), len(offset), n*n))
    report("Project dimensions and value/index/offset/dense slots",
           formats, [(6, 16, 16, 7, 36), (24, 70, 70, 25, 576)])


if __name__ == "__main__":
    main()
