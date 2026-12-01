"""Exact orbit and stability checks for the original Dynamical Systems page."""

from fractions import Fraction as Q
from math import isclose, pi, tau


def orbit(f, x, steps):
    values = [x]
    for _ in range(steps):
        x = f(x)
        values.append(x)
    return values


def doubling(x):
    return (2 * x) % 1


def circle_distance(a, b):
    separation = (a - b) % 1
    return min(separation, 1 - separation)


def display(identifier, value):
    print(f"{identifier}: {value}")


def example(x):
    return -2 * x / 5 + x * x / 10


def example_derivative(x):
    return -Q(2, 5) + x / 5


trajectory = orbit(example, Q(1, 2), 2)
q = max(abs(example_derivative(x)) for x in (Q(-1), Q(1)))
assert trajectory == [Q(1, 2), -Q(7, 40), Q(1169, 16000)] and q == Q(3, 5)
assert abs(trajectory[2]) <= q ** 2 / 2 == Q(9, 50)
for value in range(-40, 41):
    x = Q(value, 40)
    assert abs(example(x)) <= q * abs(x)
    assert x == 0 or x * example(x) < 0
display("worked orbit, derivative bound, and step-two bound", (trajectory, q, q ** 2 / 2))

# Check the two branches of the proof on maps with known exact behaviour.
assert all(abs(value) <= Q(2, 3) ** i for i, value in enumerate(orbit(lambda x: -2 * x / 3, Q(1), 4)))
assert orbit(lambda x: -3 * x / 2, Q(1, 16), 7)[7] == -Q(2187, 2048)
display("proof checks", "geometric contraction and eventual exit from [-1,1] for a repelling map")

reflect = lambda x: 1 - x
trajectory = orbit(reflect, Q(1, 5), 2)
fixed = Q(1, 2)
assert trajectory == [Q(1, 5), Q(4, 5), Q(1, 5)] and reflect(fixed) == fixed
images = [tuple(sorted(reflect(x) for x in ends)) for ends in [(Q(1, 4), Q(3, 4)), (Q(0), Q(1, 4))]]
assert images == [(Q(1, 4), Q(3, 4)), (Q(3, 4), Q(1))]
assert all(abs(x - fixed) == abs(trajectory[0] - fixed) for x in trajectory)
display("DY-E01 orbit, fixed point, and image intervals", (trajectory, fixed, images))

contract = lambda x: 3 * x / 4 + x * x / 8
derivative = [Q(3, 4) + x / 4 for x in (-Q(1, 2), Q(1, 2))]
images = [contract(x) for x in (-Q(1, 2), Q(1, 2))]
bound = max(derivative) ** 3 / 2
assert derivative == [Q(5, 8), Q(7, 8)]
assert images == [-Q(11, 32), Q(13, 32)] and bound == Q(343, 1024)
for k in range(-10, 11):
    assert abs(orbit(contract, Q(k, 20), 3)[-1]) <= bound
display("DY-E02 derivative endpoints, image endpoints, three-step bound", (derivative, images, bound))

attract = lambda x: x - x ** 3
repel = lambda x: x + x ** 3
x0 = Q(1, 2)
assert (attract(x0), repel(x0)) == (Q(3, 8), Q(5, 8))
attracting = orbit(attract, x0, 4)
repelling = orbit(repel, x0, 3)
assert all(0 < next_value < value for value, next_value in zip(attracting, attracting[1:]))
assert all(next_value >= Q(5, 4) * value for value, next_value in zip(repelling, repelling[1:]))
display("DY-E03 first steps and first derivative at zero", (attracting[1], repelling[1], 1))

cubic_flow = lambda x: x - x ** 3
speeds = [cubic_flow(x) for x in (Q(-2), -Q(1, 2), Q(1, 2), Q(2))]
roots = [-1, 0, 1]
slopes = [1 - 3 * x * x for x in roots]
assert all(cubic_flow(x) == 0 for x in roots)
assert speeds == [6, -Q(3, 8), Q(3, 8), -6] and slopes == [-2, 1, -2]
display("DY-E04 sampled velocities, equilibria, and linear slopes", (speeds, roots, slopes))

def two_dimensional(x, y):
    return -2 * x + y * y, cubic_flow(y)


equilibria = [(Q(1, 2), -1), (Q(0), 0), (Q(1, 2), 1)]
eigenvalue_pairs = []
for x, y in equilibria:
    assert two_dimensional(x, y) == (0, 0)
    a, d = -2, 1 - 3 * y * y
    trace, determinant = a + d, a * d
    assert all(value * value - trace * value + determinant == 0 for value in (a, d))
    eigenvalue_pairs.append((a, d))
assert eigenvalue_pairs == [(-2, -2), (-2, 1), (-2, -2)]
display("DY-E05 equilibrium points and eigenvalues", list(zip(equilibria, eigenvalue_pairs)))


def radial_flow(x, y):
    radius_squared = x * x + y * y
    drift = 4 - radius_squared
    return drift * x - 3 * y, 3 * x + drift * y


for x, y, radius in ((Q(1), Q(0), Q(1)), (Q(0), Q(2), Q(2)), (Q(3), Q(0), Q(3)), (Q(6, 5), Q(8, 5), Q(2))):
    dx, dy = radial_flow(x, y)
    assert (x * dx + y * dy) / radius == radius * (4 - radius * radius)
    assert (x * dy - y * dx) / (radius * radius) == 3
radial_speeds = [r * (4 - r * r) for r in (1, 2, 3)]
period_multiple_of_pi = Q(2, 3)
assert radial_speeds == [3, 0, -15] and isclose(3 * float(period_multiple_of_pi) * pi, tau)
display("DY-E06 radial speeds at 1,2,3, angular speed and period / pi", (radial_speeds, 3, period_multiple_of_pi))

def saddle_field(mu, x):
    return mu - (x - 1) ** 2


roots = {
    mu: [x for x in range(-5, 7) if saddle_field(mu, x) == 0]
    for mu in (-4, 0, 4)
}
assert roots == {-4: [], 0: [1], 4: [-1, 3]}
assert [saddle_field(0, x) for x in (-Q(1, 2) + 1, Q(1, 2) + 1)] == [-Q(1, 4), -Q(1, 4)]
assert [-2 * (x - 1) for x in roots[4]] == [4, -4]
display("DY-E07 equilibria and slopes at parameter four", (roots, [4, -4]))

def flip_map(a, x):
    return -a * x + x ** 3


parameters = [Q(3, 4), Q(5, 4)]
c = Q(1, 2)
a = parameters[-1]
assert flip_map(a, c) == -c and flip_map(a, -c) == c and c * c == a - 1
multipliers = [-(x) for x in parameters]
cycle_one = (-a + 3 * c * c) * (-a + 3 * (-c) ** 2)
assert multipliers == [-Q(3, 4), -Q(5, 4)] and cycle_one == Q(1, 4)
display("DY-E08 origin multipliers, two-cycle, and cycle multiplier", (multipliers, [c, -c], cycle_one))

cycle_points = [Q(j, 7) for j in range(7)]
periods = []
for x in cycle_points:
    xs = orbit(doubling, x, 3)
    assert xs[-1] == x
    periods.append(xs[1:].index(x) + 1)
assert periods == [1] + [3] * 6
trace = orbit(doubling, Q(3, 7), 3)
assert trace == [Q(3, 7), Q(6, 7), Q(5, 7), Q(3, 7)]
for steps in range(1, 7):
    grid = [Q(j, 2 ** steps - 1) for j in range(2 ** steps - 1)]
    assert all(orbit(doubling, x, steps)[-1] == x for x in grid)
display("DY-E09 complete D^3 grid, least periods, and 3/7 orbit", (cycle_points, periods, trace))

for point in (Q(0), Q(3, 7), Q(97, 100)):
    for n in range(1, 9):
        y = (point + Q(1, 2 ** (n + 2))) % 1
        assert circle_distance(orbit(doubling, point, n)[-1], orbit(doubling, y, n)[-1]) == Q(1, 4)
lengths = [Q(3, 40) * (2 ** n) for n in range(5)]
assert lengths[3:] == [Q(3, 5), Q(6, 5)] and next(n for n, length in enumerate(lengths) if length > 1) == 4
display("DY-E10 test separation, arc lengths at step three and four, first full cover", (Q(1, 4), lengths[3:], 4))

x, y = Q(1, 7), Q(1, 7) + Q(1, 4096)
exact = [circle_distance(a, b) for a, b in zip(orbit(doubling, x, 12), orbit(doubling, y, 12))]
assert exact[:10] == [Q(2 ** n, 4096) for n in range(10)]
reach = next(n for n, distance in enumerate(exact) if distance >= Q(1, 8))
quantized = [Q(value * 1024 // 1, 1024) for value in (x, y)]
assert quantized == [Q(73, 512)] * 2 and reach == 9
a, b = [orbit(doubling, start, 12) for start in quantized]
assert a == b and a.index(0) == 9
display("DY-E11 first separation step, quantized initial pair, first joint zero", (reach, quantized, a.index(0)))

step_sizes = [Q(1, 3), Q(1, 2), Q(1), Q(2, 3)]
factors = [1 - 3 * h for h in step_sizes]
fourth = [value ** 4 for value in factors]
assert factors == [0, -Q(1, 2), -2, -1]
assert fourth == [0, Q(1, 16), 16, 1]
assert [h for h in step_sizes if abs(1 - 3 * h) < 1] == step_sizes[:2]
display("DY-E12 Euler factors and fourth iterates", (factors, fourth))
