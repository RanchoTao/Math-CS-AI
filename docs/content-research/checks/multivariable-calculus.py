"""Recompute the multivariable lesson and its worked cases with exact fractions."""

from fractions import Fraction as Q
from math import isqrt, prod


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def vector_difference(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def derivative_cubic(fn, x):
    """Centered finite difference with cubic error cancellation, exact up to degree four."""
    x = Q(x)
    step = Q(1, 8)

    def centered(h):
        return (fn(x + h) - fn(x - h)) / (2 * h)

    return (4 * centered(step / 2) - centered(step)) / 3


def partial(fn, p, coordinate):
    return derivative_cubic(lambda t: fn(*(p[:coordinate] + (t,) + p[coordinate + 1:])), p[coordinate])


def gradient(fn, p):
    return tuple(partial(fn, p, i) for i in range(len(p)))


def integrate_cubic(fn, lower, upper):
    """Single-panel Simpson integration, exact for polynomials up to degree three."""
    lower, upper = Q(lower), Q(upper)
    middle = (lower + upper) / 2
    return (upper - lower) * (fn(lower) + 4 * fn(middle) + fn(upper)) / 6


def segment_work(field, start, finish):
    direction = vector_difference(finish, start)

    def body(t):
        point = tuple(x + t * v for x, v in zip(start, direction, strict=True))
        return dot(field(*point), direction)

    return integrate_cubic(body, 0, 1)


def temperature(x, y):
    return x**2 + x*y - 2*y**2


point = (1, 2)
speed = (5, 12)
speed_norm = isqrt(dot(speed, speed))
unit = tuple(Q(v, speed_norm) for v in speed)
base_gradient = gradient(temperature, point)
assert base_gradient == (4, -7) and dot(unit, unit) == 1 and speed_norm == 13
assert dot(base_gradient, speed) == -64


def along_unit(t):
    return temperature(*(a + t * u for a, u in zip(point, unit, strict=True)))


expected = -Q(64, 13)
assert derivative_cubic(along_unit, 0) == dot(base_gradient, unit) == expected
assert along_unit(Q(0)) == -5
assert (along_unit(Q(1)) + along_unit(Q(-1))) / 2 - along_unit(Q(0)) == -Q(203, 169)
print(f"Lesson derivation and example: gradient {base_gradient}, unit direction {unit}, limit {expected}, remainder coefficient -203/169")

components = (lambda x, y: x*x*y, lambda x, y: x - 3*y*y, lambda x, y: x*y + y)
jacobian = tuple(gradient(fn, (2, -1)) for fn in components)
delta = tuple(dot(row, (1, -2)) for row in jacobian)
assert jacobian == ((-4, 4), (1, 6), (-1, 3)) and delta == (-12, -11, -7)
print(f"MV-E01: Jacobian {jacobian}, linear increment {delta}")

diagonal = (Q(3, 5), Q(4, 5))
assert dot(diagonal, diagonal) == 1


def origin_quotient(t, u):
    a, b = (t * entry for entry in u)
    assert dot((a, b), (a, b)) == t*t
    return a * b / abs(t) / t


assert origin_quotient(Q(1, 4), (1, 0)) == origin_quotient(Q(-1, 4), (0, 1)) == 0
for step in (Q(1, 5), Q(1, 13), Q(1, 101)):
    assert origin_quotient(step, diagonal) == Q(12, 25)
    assert origin_quotient(-step, diagonal) == -Q(12, 25)
print("MV-E02: axis partials 0, diagonal quotients +12/25 and -12/25, no two-sided directional derivative")


def outer(u, v):
    return u*u*v + v


def inner_first(x, y):
    return x + y


def inner_second(x, y):
    return x*y


point = (1, 2)
inner_value = (inner_first(*point), inner_second(*point))
outer_grad = gradient(outer, inner_value)
inner_jac = (gradient(inner_first, point), gradient(inner_second, point))
composed_grad = tuple(dot(outer_grad, col) for col in zip(*inner_jac, strict=True))
direct = gradient(lambda x, y: x*y*((x + y)**2 + 1), point)
assert inner_value == (3, 2) and outer_grad == (12, 10)
assert composed_grad == direct == (32, 22)
print(f"MV-E03: composite gradient {composed_grad}, confirmed by direct substitution")


def objective(x, y):
    return 2*x*x + 2*x*y + 3*y*y - 10*x - 14*y + 18


stationary = (Q(8, 5), Q(9, 5))
first_row = gradient(lambda x, y: partial(objective, (x, y), 0), stationary)
second_row = gradient(lambda x, y: partial(objective, (x, y), 1), stationary)
assert (first_row, second_row) == ((4, 2), (2, 6))
determinant = first_row[0] * second_row[1] - first_row[1] * second_row[0]
minimum = objective(*stationary)
assert gradient(objective, stationary) == (0, 0) and determinant == 20 and minimum == -Q(13, 5)
for x, y in ((Q(1, 7), -Q(2, 3)), (0, 0), (2, 3)):
    assert objective(stationary[0] + x, stationary[1] + y) - minimum == 2 * (x + Q(y, 2))**2 + Q(5, 2) * y*y
print(f"MV-E04: stationary point {stationary}, Hessian determinant {determinant}, minimum {minimum}")

# Represent (6,2)/sqrt(13) exactly as numerator and common squared denominator.
candidate = (6, 2)
denominator_squared = 13
assert candidate[0] == 3 * candidate[1]
assert Q(candidate[0]**2 + 4 * candidate[1]**2, denominator_squared) == 4
value_numerator = dot((3, 4), candidate)
assert value_numerator == 26 and Q(value_numerator**2, denominator_squared) == 4 * dot((3, 2), (3, 2)) == 52
assert dot((3, 4), tuple(-x for x in candidate)) == -value_numerator
print("MV-E05: +/- (6, 2)/sqrt(13) lie on the ellipse and achieve the bounds +/- 2 sqrt(13)")

vertical = integrate_cubic(lambda x: integrate_cubic(lambda y: x + 3*y, 0, x/2), 0, 2)
horizontal = integrate_cubic(lambda y: integrate_cubic(lambda x: x + 3*y, 2*y, 2), 0, 1)
assert vertical == horizontal == Q(7, 3)
print(f"MV-E06: integral {vertical} in both orders")

def slice_area(x):
    return integrate_cubic(lambda y: integrate_cubic(lambda z: 1, 0, 3-x-y), 0, 3-x)


volume = integrate_cubic(slice_area, 0, 3)
moment_x = integrate_cubic(lambda x: x * slice_area(x), 0, 3)
assert (volume, moment_x, moment_x/volume) == (Q(9, 2), Q(27, 8), Q(3, 4))
print(f"MV-E07: volume {volume}, moment {moment_x}, centroid x-coordinate {moment_x/volume}")

determinant = 2 * 3 - 1 * 1
area = integrate_cubic(lambda u: integrate_cubic(lambda v: determinant, 0, 2), 0, 1)
value = integrate_cubic(lambda u: integrate_cubic(lambda v: (4*u + 7*v) * determinant, 0, 2), 0, 1)
center = (2 * Q(1, 2) + 1, Q(1, 2) + 3)
assert (determinant, area, value) == (5, 10, 90)
assert (center[0] + 2 * center[1]) * area == value
print(f"MV-E08: Jacobian factor {determinant}, area {area}, integral {value}, center {center}")

start, finish = (0, 0), (6, 8)
field = lambda x, y: (-y, x + 1)
work, reverse_work = segment_work(field, start, finish), segment_work(field, finish, start)
scalar = integrate_cubic(lambda t: 5 * (3*t + 4*t), 0, 2)
reverse_scalar = integrate_cubic(lambda t: 5 * (6 - 3*t + 8 - 4*t), 0, 2)
assert (scalar, reverse_scalar, work, reverse_work) == (70, 70, 8, -8)
print(f"MV-E09: scalar integrals {scalar}/{reverse_scalar}, work {work}/{reverse_work}")

normal = cross((1, 0, 2), (0, 1, -1))
assert normal == (-2, 1, 1) and dot(normal, normal) == 6 and normal[2] > 0
parameter_area = 2
flux = integrate_cubic(lambda u: integrate_cubic(lambda v: dot((3, 1, 2), normal), 0, 1), 0, 2)
assert parameter_area**2 * dot(normal, normal) == 24 and flux == -6
print(f"MV-E10: upward normal {normal}, area 2 sqrt(6), upward flux {flux}, downward flux {-flux}")

corners = [(0, 0, 1), (2, 0, 1), (2, 3, 1), (0, 3, 1)]
field = lambda x, y, z: (-2*y, 3*x, 0)
segments = [segment_work(field, a, b) for a, b in zip(corners, corners[1:] + corners[:1], strict=True)]
curl_z = partial(lambda x, y: field(x, y, 1)[1], (1, 1), 0) - partial(lambda x, y: field(x, y, 1)[0], (1, 1), 1)
assert segments == [0, 18, 12, 0] and curl_z == 5 and sum(segments) == curl_z * 6 == 30
print(f"MV-E11: segment integrals {segments}, z-component of curl {curl_z}, circulation {sum(segments)}")

lengths, weights = (1, 2, 3), (1, 2, 3)
faces = [(0, weights[i] * lengths[i] * prod(lengths[:i] + lengths[i+1:])) for i in range(3)]
assert faces == [(0, 6), (0, 12), (0, 18)]
assert sum(map(sum, faces)) == prod(lengths) * sum(weights) == 36
print(f"MV-E12: outward face fluxes {faces}, divergence {sum(weights)}, total flux 36")

for x_intercept in (3, 6):
    slope = Q(3, x_intercept)
    direct = integrate_cubic(
        lambda x: integrate_cubic(lambda y: dot((x, 2*y, 3*(3-slope*x-y)), (slope, 1, 1)), 0, 3-slope*x),
        0, x_intercept,
    )
    solid_volume = Q(x_intercept * 3 * 3, 6)
    assert direct == 6 * solid_volume == 9*x_intercept
    print(f"Project sample: x-intercept {x_intercept}, zero coordinate-plane flux, total oblique-face flux {direct}, volume {solid_volume}")
