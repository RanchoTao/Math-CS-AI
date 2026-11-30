"""Recalculate the computational-physics worked calculation and each exercise."""
from fractions import Fraction as F
from math import comb, cos, isqrt


def verlet(q, p, h, w=1):
    half = p - h * w**2 * q / 2
    position = q + h * half
    return position, half - h * w**2 * position / 2


def euler(q, p, h, w=1):
    return q + h * p, p - h * w**2 * q


def energy(q, p, k=1):
    return (p**2 + k * q**2) / 2


def diffusion(row, r, periodic=False):
    result = list(row)
    indices = range(len(row)) if periodic else range(1, len(row) - 1)
    for i in indices:
        result[i] += r * (row[i - 1] - 2 * row[i] + row[(i + 1) % len(row)])
    return result


def walk(n, step):
    return {(2 * j - n) * step: F(comb(n, j), 2**n) for j in range(n + 1)}


def statistics(distribution):
    total = sum(distribution.values())
    assert total == 1
    mean = sum(x * p for x, p in distribution.items())
    return mean, sum((x - mean)**2 * p for x, p in distribution.items())


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


initial = (F(1), F(0))
primary_step = F(1, 2)
kappa = 1 - primary_step**2 / 4
first = verlet(*initial, primary_step)
record("example p_half", initial[1] - primary_step * initial[0] / 2, F(-1, 4))
record("example q, p", first, (F(7, 8), F(-15, 32)))
record("example H, I, H loss", (energy(*first), energy(*first, kappa), energy(*initial) - energy(*first)), (F(1009, 2048), F(15, 32), F(15, 2048)))

omega, length = isqrt(18 // 2), F(2)
record("CP-E01 omega, velocity scale, time scale", (omega, length * omega, 1 / F(omega)), (3, 6, F(1, 3)))
force = 2 * (3 - 0 - 1)
accelerations = (F(force, 2), F(-force))
velocities = tuple(a / 4 for a in accelerations)
record("CP-E02 forces, accelerations, velocities, total momentum", ((force, -force), accelerations, velocities, 2 * velocities[0] + velocities[1]), ((4, -4), (2, -4), (F(1, 2), -1), 0))
updated = euler(*initial, F(1, 4), 2)
record("CP-E03 state, energies, ratio", (updated, energy(*initial, 4), energy(*updated, 4), energy(*updated, 4) / energy(*initial, 4)), ((1, -1), 2, F(5, 2), F(5, 4)))
second = verlet(*first, primary_step)
back = verlet(*second, -primary_step)
record("CP-E04 second state, I, reverse states", (second, energy(*second, kappa), back, verlet(*back, -primary_step)), ((F(17, 32), F(-105, 128)), F(15, 32), first, initial))
r = F(1, 10) / F(1, 2)**2
row = [0, 2, 1, 0]
new_row = diffusion(row, r)
record("CP-E05 r, new row, interior sums", (r, new_row, sum(row[1:-1]), sum(new_row[1:-1])), (F(2, 5), [0, F(4, 5), 1, 0], 3, F(9, 5)))
for r, expected in [(F(3, 5), (F(-7, 5), F(2401, 625))), (F(2, 5), (F(-3, 5), F(81, 625)))]:
    row = [1, -1] * 3
    for _ in range(4):
        row = diffusion(row, r, periodic=True)
    record(f"CP-E06 r={r} gain and amplitude", (1 - 4 * r, abs(row[0])), expected)

mean, variance = statistics(walk(20, F(3, 10)))
total_time = 20 * F(1, 20)
record("CP-E07 mean, variance, total time, diffusivity", (mean, variance, total_time, variance / (2 * total_time)), (0, F(9, 5), 1, F(9, 10)))
errors = []
for n in (16, 32, 64):
    q, p = 1.0, 0.0
    for _ in range(n):
        q, p = verlet(q, p, 1 / n)
    errors.append(abs(q - cos(1)))
ratios = [a / b for a, b in zip(errors, errors[1:])]
assert [f"{err:.4e}" for err in errors] == ["1.3703e-04", "3.4244e-05", "8.5601e-06"]
assert [round(ratio, 4) for ratio in ratios] == [4.0015, 4.0004]
print("CP-E08 position errors and ratios:", errors, ratios)

slow_h, fast_h = F(2, 5), F(1, 20)
slow_n, fast_n = 4 / slow_h, 4 / fast_h
record("CP-E09 h*w, fast with macro, split steps, uniform steps", (slow_h, fast_h * 8, slow_h * 8, slow_n, fast_n, slow_n + fast_n, 2 * fast_n), (F(2, 5), F(2, 5), F(16, 5), 10, 80, 90, 160))
probabilities = walk(4, F(1, 2))
record("CP-E10 time, counts, moments, atom at zero", (4 * F(1, 8), tuple(16 * p for p in probabilities.values()), statistics(probabilities), probabilities[0]), (F(1, 2), (1, 4, 6, 4, 1), (0, 1), F(3, 8)))
epsilon = F(1, 1000)
left, center, right = -epsilon, epsilon, -epsilon
noise = [(left - 2 * center + right) / dx**2 for dx in [F(1, 10), F(1, 20)]]
record("CP-E11 changes and multiplication factor", (*noise, noise[1] / noise[0]), (F(-2, 5), F(-8, 5), 4))

h = F(1, 8)
q_e, p_e = initial
q_v, p_v = initial
physical_ratios = [F(1)]
invariant = energy(*initial, 1 - h**2 / 4)
for _ in range(160):
    q_e, p_e = euler(q_e, p_e, h)
    q_v, p_v = verlet(q_v, p_v, h)
    physical_ratios.append(energy(q_v, p_v) / energy(*initial))
    assert energy(q_v, p_v, 1 - h**2 / 4) == invariant
euler_ratio = energy(q_e, p_e) / energy(*initial)
assert euler_ratio == F(65, 64)**160 and round(euler_ratio, 4) == F(119493, 10000)
assert min(physical_ratios) >= F(255, 256) and max(physical_ratios) == 1
print("CP-E12 Euler ratio, Verlet range, I, I drift:", float(euler_ratio), [float(min(physical_ratios)), float(max(physical_ratios))], invariant, 0)
