"""Run arithmetic and metric/connection cross-checks for differential geometry."""
from fractions import Fraction as F
from math import cos, exp, isclose, log, pi, sin, sqrt


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def near(label, actual, expected, tolerance=1e-10):
    assert isclose(actual, expected, abs_tol=tolerance, rel_tol=tolerance), (label, actual, expected)
    print(f"{label}: {actual:.12g}")


def dot(matrix, a, b):
    return sum(a[i] * matrix[i][j] * b[j] for i in range(2) for j in range(2))


def christoffel(diagonal, x_derivatives):
    """First coordinate is x, and all metric coefficients are y-independent."""
    derivative = [
        [[x_derivatives[0], 0], [0, x_derivatives[1]]],
        [[0, 0], [0, 0]],
    ]
    return {
        (k, i, j): (derivative[i][j][k] + derivative[j][i][k] - derivative[k][i][j]) / (2 * diagonal[k])
        for k in range(2) for i in range(2) for j in range(2)
    }


def acceleration(connection, velocity, second_derivative):
    return tuple(
        second_derivative[k] + sum(connection[k, i, j] * velocity[i] * velocity[j]
                                   for i in range(2) for j in range(2))
        for k in range(2)
    )


def warped_sectional(f, fp, fpp):
    """Assemble R(U,V)V from directional coordinate derivatives."""
    diagonal = (F(1), f**2)
    connection = christoffel(diagonal, (0, 2 * f * fp))
    directional = -(fp**2 + f * fpp)
    product = sum(connection[m, 1, 1] * connection[0, 0, m] - connection[m, 0, 1] * connection[0, 1, m]
                  for m in range(2))
    curvature_component = directional + product
    return curvature_component, curvature_component / (diagonal[0] * diagonal[1])


def sphere(radius, theta):
    radius_squared = radius**2
    metric = (radius_squared, radius_squared * sin(theta)**2)
    derivative = (0, 2 * radius_squared * sin(theta) * cos(theta))
    return metric, christoffel(metric, derivative)


def transport_radial(radius, vector_at_one):
    return vector_at_one[0], vector_at_one[1] / radius


exp_u = F(2)
f = (exp_u + 1 / exp_u) / 2
fp = (exp_u - 1 / exp_u) / 2
g = [[1, 0], [0, f**2]]
connection = christoffel((1, f**2), (0, 2 * f * fp))
record("example f, f-prime, f-double-prime", (f, fp, f), (F(5, 4), F(3, 4), F(5, 4)))
record("example connection, K and norm squared", (connection[0, 1, 1], connection[1, 0, 1], warped_sectional(f, fp, f)[1], dot(g, (2, 4), (2, 4))), (F(-15, 16), F(3, 5), -1, 29))

g_old = [[4, 1], [1, 2]]
scale = [2, 3]
vector = (1, -2)
g_new = [[g_old[i][j] * scale[i] * scale[j] for j in range(2)] for i in range(2)]
components = tuple(F(v, s) for v, s in zip(vector, scale))
determinant = g_old[0][0] * g_old[1][1] - g_old[0][1]**2
record("DG-E01 new metric, vector, old determinant and norms", (g_new, components, determinant, dot(g_old, vector, vector), dot(g_new, components, components)), ([[16, 6], [6, 18]], (F(1, 2), F(-2, 3)), 7, 8, 8))

radius = 3
g = [[radius**2, 0], [0, 1]]
speed_squared = dot(g, (2, 1), (2, 1))
record("DG-E02 speed squared and patch area", (speed_squared, 2 * 1 * radius), (37, 6))
print("DG-E02 length:", sqrt(speed_squared))

radius = F(2)
connection = christoffel((1, radius**2), (0, 2 * radius))
record("DG-E03 connection and curvature component", (connection[0, 1, 1], connection[1, 0, 1], connection[1, 1, 0], warped_sectional(radius, 1, 0)[0]), (-2, F(1, 2), F(1, 2), 0))
metric, connection = sphere(3, pi / 3)
near("DG-E04 latitude arc", sqrt(metric[1]) * pi / 2, 3 * sqrt(3) * pi / 4)
near("DG-E04 theta acceleration", acceleration(connection, (0, 1), (0, 0))[0], -sqrt(3) / 4)
for t in (pi / 3, pi / 2, pi):
    metric, connection = sphere(3, t / 3)
    near("DG-E05 meridian speed squared", metric[0] * (1 / 3)**2, 1)
    record("DG-E05 affine equation residual at theta=" + str(t / 3), acceleration(connection, (1 / 3, 0), (0, 0)), (0, 0))

connection = christoffel((F(1), F(1)), (2, 2))
radius = F(2)
record("DG-E06 conformal connection and polar-space curvature", (connection[0, 0, 0], connection[0, 1, 1], connection[1, 0, 1], warped_sectional(radius, 1, 0)[1]), (1, -1, 1, 0))
near("DG-E06 metric factor from r=exp(x)", exp(2 * log(2)), 2**2)
near("DG-E06 coordinate test r=exp(log(2))", exp(log(2)), 2.0)

a = (F(3), F(2))
b = transport_radial(F(4), a)
record("DG-E07 endpoint and old/new metric norms", (b, dot([[1, 0], [0, 1]], a, a), dot([[1, 0], [0, 16]], b, b)), ((3, F(1, 2)), 13, 13))
ks = [warped_sectional(F(1 + u**2), 2 * u, 2)[1] for u in (1, 2)]
record("DG-E08 curvatures", ks, [-1, F(-2, 5)])

old_radius, new_radius = 3, 6
theta = pi / 3
old_metric, old_connection = sphere(old_radius, theta)
new_metric, new_connection = sphere(new_radius, theta)
for key in old_connection:
    assert isclose(old_connection[key], new_connection[key], abs_tol=1e-12)
old_k = warped_sectional(old_radius * sin(theta), cos(theta), -sin(theta) / old_radius)[1]
new_k = warped_sectional(new_radius * sin(theta), cos(theta), -sin(theta) / new_radius)[1]
near("DG-E09 original curvature", old_k, 1 / 9)
near("DG-E09 scaled curvature", new_k, 1 / 36)
near("DG-E09 length ratio", sqrt(new_metric[1] / old_metric[1]), 2)

flat = christoffel((F(1), F(1)), (0, 0))
record("DG-E10 original and reparameterized acceleration at t=1", (acceleration(flat, (2, 2), (2, 2)), acceleration(flat, (1, 1), (0, 0))), ((2, 2), (0, 0)))
w_at_one = (F(2), F(5))
w_at_four = transport_radial(F(4), w_at_one)
record("DG-E11 inner product at radial points r=1 and r=4", (dot([[1, 0], [0, 1]], a, w_at_one), dot([[1, 0], [0, 16]], b, w_at_four)), (16, 16))

metric, connection = sphere(2, pi / 2)
a_theta, a_phi = acceleration(connection, (0, 1), (0, 0))
near("DG-E12 theta residual", a_theta, 0)
near("DG-E12 phi residual", a_phi, 0)
near("DG-E12 long arc", sqrt(metric[1]) * 3 * pi / 2, 3 * pi)
near("DG-E12 short arc", sqrt(metric[1]) * pi / 2, pi)
near("DG-E12 signed longitude difference", (3 * pi / 2 - (-pi / 2)) % (2 * pi), 0)
