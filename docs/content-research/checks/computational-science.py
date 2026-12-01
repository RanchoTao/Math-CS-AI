"""Run independently calculated checks for the computational-science page."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from json import dumps
from math import isclose, log2, sqrt


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def exchange(temperatures, capacities, conductivity, window, implicit=False):
    a, b = temperatures
    ca, cb = capacities
    ratio = window * conductivity * (1 / ca + 1 / cb)
    amount = window * conductivity * (a - b)
    if implicit:
        amount /= 1 + ratio
    temperatures = a - amount / ca, b + amount / cb
    energy = sum(c * t for c, t in zip(capacities, temperatures))
    return temperatures, amount, energy


def map_totals(source, targets):
    return tuple(
        sum(max(0, min(right, end) - max(left, start)) * density
            for start, end, density in source)
        for left, right in targets
    )


def solve_poisson(n):
    """Solve the interior system with the Thomas tridiagonal algorithm."""
    h = F(1, n)
    points = [i * h for i in range(n + 1)]
    diagonal = [F(2)] * (n - 1)
    rhs = [-12 * x**2 * h**2 for x in points[1:-1]]
    rhs[-1] += 1
    for i in range(1, len(diagonal)):
        multiplier = -1 / diagonal[i - 1]
        diagonal[i] += multiplier
        rhs[i] -= multiplier * rhs[i - 1]
    solution = [F(0)] * (n + 1)
    solution[-1] = F(1)
    solution[-2] = rhs[-1] / diagonal[-1]
    for i in range(len(rhs) - 2, -1, -1):
        solution[i + 1] = (rhs[i] + solution[i + 2]) / diagonal[i]
    return max(abs(value - point**4) for value, point in zip(solution, points))


def run_key(parameters, solver_version, input_bytes):
    manifest = {
        "parameters": parameters,
        "solver": solver_version,
        "input": sha256(input_bytes).hexdigest(),
    }
    payload = dumps(manifest, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256(payload).hexdigest()


start, capacity = (F(9), F(3)), (F(2), F(1))
explicit = exchange(start, capacity, 1, F(1, 2))
implicit = exchange(start, capacity, 1, F(1, 2), implicit=True)
record("example explicit temperatures, heat, energy", explicit, ((F(15, 2), 6), 3, 21))
record("example implicit temperatures, heat, energy", implicit, ((F(57, 7), F(33, 7)), F(12, 7), 21))
record("example old, explicit, implicit temperature gaps", (start[0] - start[1], explicit[0][0] - explicit[0][1], implicit[0][0] - implicit[0][1]), (6, F(3, 2), F(24, 7)))
record("example lambda and h*lambda", (1 / capacity[0] + 1 / capacity[1], F(1, 2) * (1 / capacity[0] + 1 / capacity[1])), (F(3, 2), F(3, 4)))

rate = 12 * F(1, 2)
heat = rate * F(1, 4)
record("CC-E01 watts and energy changes", (rate, -heat, heat), (6, F(-3, 2), F(3, 2)))
new_a = 8 - F(5, 4) / 2
new_b = 4 + F(6, 5)
total_after = 2 * new_a + new_b
total_before = 2 * 8 + 4
record("CC-E02 new temperatures, total energy, and defect", (new_a, new_b, total_before, total_after, total_after - total_before), (F(59, 8), F(26, 5), 20, F(399, 20), F(-1, 20)))

for is_implicit, expected in [(False, ((1, 5), -4, 6, -2)), (True, ((F(13, 4), F(11, 4)), F(1, 2), 6, F(1, 4)))]:
    values, _, total = exchange((F(4), F(2)), (F(1), F(1)), 1, F(3, 2), implicit=is_implicit)
    gap = values[0] - values[1]
    record(f"CC-E03 implicit={is_implicit} temperatures, gap, energy, signed factor", (values, gap, total, gap / 2), expected)

areas, rates = [1, 3], [8, 4]
integrated_rates = [area * value for area, value in zip(areas, rates)]
integrated = sum(integrated_rates)
naive = F(sum(rates), len(rates))
record("CC-E04 face rates, total rate, density, heat, naive counterparts", (integrated_rates, integrated, F(integrated, sum(areas)), F(integrated, 2), naive, naive * sum(areas), naive * sum(areas) / 2), ([8, 12], 20, 5, 10, 6, 24, 12))

targets = [(0, 2), (2, 3)]
for source, expected in [([(0, 1, 6), (1, 3, 4)], ((10, 4), (5, 4), 14)), ([(0, 1, 7), (1, 3, 7)], ((14, 7), (7, 7), 21))]:
    totals = map_totals(source, targets)
    densities = tuple(F(amount, b - a) for amount, (a, b) in zip(totals, targets))
    assert sum(totals) == sum((b - a) * density for a, b, density in source)
    record("CC-E05 remapped totals, averages, total", (totals, densities, sum(totals)), expected)

sample_rates = [2, 6]
substep = F(1, 4)
real_heat = sum(r * substep for r in sample_rates)
endpoint_heat = sample_rates[-1] * len(sample_rates) * substep
record("CC-E06 integrated, endpoint, defect", (real_heat, endpoint_heat, endpoint_heat - real_heat), (2, 3, 1))

x, t = F(1, 4), F(1, 2)
time_term = 2 * t * x * (1 - x)
space_term = -F(1, 2) * (-2 * (1 + t**2))
record("CC-E07 source components and value", (time_term, space_term, time_term + space_term), (F(3, 16), F(5, 4), F(23, 16)))
errors = [solve_poisson(n) for n in (4, 8, 16)]
record("CC-E08 errors and order", (errors, [log2(a / b) for a, b in zip(errors, errors[1:])]), ([F(1, 64), F(1, 256), F(1, 1024)], [2.0, 2.0]))
mixed_errors = [F(17, 1000), F(5, 1000), F(2, 1000), F(125, 100000)]
orders = [log2(a / b) for a, b in zip(mixed_errors, mixed_errors[1:])]
record("CC-E09 rounded observed orders", [round(order, 3) for order in orders], [1.766, 1.322, 0.678])
residual = F("5.30") - F("5.0")
uncertainty = sqrt(F("0.20")**2 + F("0.15")**2)
assert residual == F(3, 10) and isclose(uncertainty, 0.25)
assert isclose(float(residual) / uncertainty, 1.2)
print("CC-E10 residual, combined uncertainty, standardized residual:", float(residual), uncertainty, float(residual) / uncertainty)

grids = [f"grid{i}" for i in range(3)]
windows = ["long", "short"]
solve_tasks = list(product(grids, windows))
score_tasks = [("score", grid, window) for grid, window in solve_tasks]
rerun = [job for job in solve_tasks if job[-1] == "short"]
rescore = [job for job in score_tasks if job[-1] == "short"]
record("CC-E11 task and rerun counts", (len(grids) + len(solve_tasks) + len(score_tasks) + 1, len(rerun) + len(rescore) + 1), (16, 7))

parameters = {"steps": 32, "seed": 9}
key = run_key(parameters, "solver-v1", b"fixture A")
reordered_key = run_key({"seed": 9, "steps": 32}, "solver-v1", b"fixture A")
changed_seed_key = run_key({"steps": 32, "seed": 10}, "solver-v1", b"fixture A")
changed_input_key = run_key(parameters, "solver-v1", b"fixture B")
changed_solver_key = run_key(parameters, "solver-v2", b"fixture A")
record("CC-E12 key equality on reorder, seed, input, solver changes", tuple(key == value for value in (reordered_key, changed_seed_key, changed_input_key, changed_solver_key)), (True, False, False, False))
print("CC-E12 sample run key:", key)
