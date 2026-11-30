"""Recompute the worked example and the SM exercises with Python's standard library."""

from fractions import Fraction as Q
from itertools import product
from math import cos, fsum, isclose, pi, sin


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def matmul(left, right):
    columns = tuple(zip(*right, strict=True))
    return tuple(tuple(dot(row, col) for col in columns) for row in left)


def det(matrix):
    (a, b), (c, d) = matrix
    return a * d - b * c


def central_difference(fun, x, h=Q(1, 17)):
    """Exact for quadratic polynomials, used here only at specified checks."""
    return (fun(x + h) - fun(x - h)) / (2 * h)


def exact(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f"{label}: {value}")


def numerical(label, value, expected):
    assert isclose(value, expected, rel_tol=1e-10, abs_tol=1e-10), (
        label, value, expected
    )
    print(f"{label}: {value:.12f}")


def periodic_integral(fun, panels=192):
    step = 2 * pi / panels
    return step * fsum(fun((i + 0.5) * step) for i in range(panels))


def main():
    x = lambda t: 1 + 2 * t
    y = lambda t: 2 - t
    h = lambda t: x(t)**2 + 2 * y(t)**2
    old_velocity = tuple(central_difference(fn, Q(0)) for fn in (x, y))
    new_velocity = (old_velocity[0], central_difference(lambda t: y(t) + x(t)**2, Q(0)))
    ambient_z = central_difference(h, Q(0))
    old_grad = (central_difference(lambda xx: xx**2 + 8, Q(1)),
                central_difference(lambda yy: 1 + 2 * yy**2, Q(2)))
    # From h(u,v)=u²+2(v-u²)², expand at (u,v)=(1,3).
    new_grad = (2 * 1 - 8 * 1 * (3 - 1**2), 4 * (3 - 1**2))
    exact("Example old/new velocity and d h",
          (old_velocity, new_velocity, ambient_z,
           dot(old_grad, old_velocity), dot(new_grad, new_velocity),
           matvec(((1, 0), (-2, 1)), new_velocity)),
          ((2, -1), (2, 3), -4, -4, -4, (2, -1)))
    for t in map(Q, ("-1/3", "0", "1/4")):
        exact(f"Example height polynomial at {t}", h(t), 9 - 4*t + 6*t*t)

    x0, y0 = 2, -1
    forward = ((1, 2*y0), (0, 1))
    inverse = ((1, -2*y0), (0, 1))
    exact("SM-E01 image, Jacobian, determinant and inverse composition",
          ((x0 + y0**2, y0), forward, det(forward), matmul(forward, inverse)),
          ((3, -1), ((1, -2), (0, 1)), 1, ((1, 0), (0, 1))))

    increments = tuple(Q(1, n) for n in (2, 4, 8, 16))
    quotients = tuple(h / ((1 + h**5) - 1) for h in increments)
    exact("SM-E02 inverse difference quotients", quotients, (16, 256, 4096, 65536))

    a = ((1, 2), (2, 4))
    s_inv = ((1, -1), (0, 1))
    t = ((2, 0), (1, 1))
    a_new = matmul(matmul(t, a), s_inv)
    exact("SM-E03 old determinant, new matrix and determinant",
          (det(a), a_new, det(a_new)), (0, ((2, 2), (3, 3)), 0))
    assert any(any(row) for row in a_new)

    rows = ((1, 2, 1), (1, -1, 0))
    rank_witness = det(tuple(row[:2] for row in rows))
    curve = lambda t: (t, t, 5-3*t)
    velocity = tuple(central_difference(lambda t: curve(t)[i], Q(1)) for i in range(3))
    exact("SM-E04 nonzero minor, point, null vector and dimension",
          (rank_witness, matvec(rows, curve(1)), velocity, matvec(rows, velocity), 3-2),
          (-3, (5, 0), (1, 1, -3), (0, 0), 1))

    ell = lambda x, y, z: x - 2*y + z - 3
    p = (1, 0, 2)
    v1, v2 = (2, 1, 0), (-1, 0, 1)
    ggrad = tuple(central_difference(
        lambda t: ell(*(p[j] + (t if i == j else 0) for j in range(3)))**2,
        Q(0)) for i in range(3))
    exact("SM-E05 defining value, null tests and gradient",
          (ell(*p), tuple(dot((1, -2, 1), v) for v in (v1, v2)), ggrad),
          (0, (0, 0), (0, 0, 0)))
    assert det(tuple(v[1:] for v in (v1, v2))) == 1

    f = lambda x, y: (x*y, x+3*y)
    g = lambda u, v: u*u-v
    j = ((1, 2), (1, 3))
    w = (3, -1)
    def path(t):
        return g(*f(2 + 3*t, 1 - t))
    # Recover the linear coefficient of this quartic by canceling the cubic error.
    t0 = Q(1, 5)
    quotient1 = central_difference(path, Q(0), t0)
    quotient2 = central_difference(path, Q(0), t0 / 2)
    linear = (4*quotient2-quotient1)/3
    exact("SM-E06 image, tangent and scalar derivative",
          (f(2, 1), matvec(j, w), dot((4, -1), matvec(j, w)), linear),
          ((2, 5), (1, 0), 4, 4))

    old_alpha = (2*1-(-2), 3)
    covector = matmul((old_alpha,), ((Q(1, 3), Q(1, 3)), (Q(1, 3), Q(-2, 3))))[0]
    velocity = matvec(((2, 1), (1, -1)), (3, 1))
    exact("SM-E07 new covector, new vector and readings",
          (covector, velocity, dot(old_alpha, (3, 1)), dot(covector, velocity)),
          ((Q(7, 3), Q(-2, 3)), (7, 2), 15, 15))

    j = ((1, 2), (3, -1))
    xy = matvec(j, (2, 1))
    wedge_value = dot((1, -1), xy) * det(j)
    exact("SM-E08 Jacobian determinant, image, coefficient test, swapped sign",
          (det(j), xy, wedge_value, 14*2-21*1, -wedge_value),
          (-7, (4, 5), 7, 7, -7))

    def d_omega(x, y):
        return (central_difference(lambda xx: xx**2+3*y, x)
                - central_difference(lambda yy: x*yy+2*yy, y))
    def d_df(x, y):
        return (central_difference(lambda xx: xx**2+2*y, x)
                - central_difference(lambda yy: 2*x*yy, y))
    probes = list(product(range(-3, 4), repeat=2))
    assert all(d_omega(x, y) == x - 2 and d_df(x, y) == 0 for x, y in probes)
    exact("SM-E09 prescribed value and exact stencil count",
          (d_omega(5, -1), d_df(5, -1), len(probes)), (3, 0, 49))

    f = lambda t: t**3 - 2*t
    # Simpson integration is exact for a quadratic integrand.
    df = lambda t: 3*t*t - 2
    a, b = Q(-1), Q(2)
    integrated = (b-a)/6 * (df(a)+4*df((a+b)/2)+df(b))
    exact("SM-E10 endpoint values, positive orientation and reverse",
          (f(a), f(b), integrated, f(b)-f(a), -integrated), (1, 4, 3, 3, -3))

    ellipse_area = det(((2, 0), (0, 3))) * pi
    ellipse_loop = lambda t: (2*cos(t))*(3*cos(t))-2*(3*sin(t))*(-2*sin(t))
    numerical("SM-E11 area integral", 3*ellipse_area, 18*pi)
    numerical("SM-E11 direct boundary integral", periodic_integral(ellipse_loop), 18*pi)
    numerical("SM-E11 reversed boundary", periodic_integral(lambda t: -ellipse_loop(-t)), -18*pi)

    points = [pair for pair in probes if pair != (0, 0)]
    for x, y in points:
        r2 = Q(x*x+y*y)
        qx = 1/r2 - 2*x*x/r2**2
        py = -1/r2 + 2*y*y/r2**2
        assert qx == py
    print(f"SM-E12 equality of cross derivatives at {len(points)} rational grid points")
    def punctured_loop(t):
        x, y = 2*cos(2*t), -2*sin(2*t)
        dx, dy = -4*sin(2*t), -4*cos(2*t)
        return 3*(x*dy-y*dx)/(x*x+y*y), y*dx+x*dy
    numerical("SM-E12 angular term", periodic_integral(lambda t: punctured_loop(t)[0]), -12*pi)
    numerical("SM-E12 exact term", periodic_integral(lambda t: punctured_loop(t)[1]), 0)
    numerical("SM-E12 total", periodic_integral(lambda t: sum(punctured_loop(t))), -12*pi)


if __name__ == "__main__":
    main()
