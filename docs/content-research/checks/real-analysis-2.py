"""Check exact examples and finite witnesses for Real Analysis II."""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def iterate(step, start, rounds):
    values = [start]
    for _ in range(rounds):
        values.append(step(values[-1]))
    return values


def implicit_function(x, y, coefficient):
    return y + coefficient * y**2 - x


def contraction_step(x, coefficient):
    return lambda y: x - coefficient * y**2


def off_diagonal_metric(t):
    entries = ((0, 2, t), (2, 0, 3), (t, 3, 0))
    indices = range(3)
    return (
        all(entries[i][j] > 0 for i in indices for j in indices if i != j)
        and all(entries[i][j] <= entries[i][k] + entries[k][j]
                for i, j, k in product(indices, repeat=3))
    )


def check_page_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/real-analysis-2.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for number, exercise in enumerate(page["exercises"], 1):
        question, solution, check = exercise["description"].splitlines()
        assert question.startswith(f"RA2-E{number:02d}｜题目：")
        assert solution.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_page_numbering()
    coefficient, x, root = F(1, 4), F(21, 100), F(1, 5)
    ball_radius, x_max = F(1, 2), F(1, 4)
    contraction_ratio = 2 * coefficient * ball_radius
    assert contraction_ratio == F(1, 4)
    assert x_max + coefficient * ball_radius**2 == F(5, 16) < ball_radius
    y0, y1, y2 = iterate(contraction_step(x, coefficient), F(0), 2)
    assert (y0, y1, y2) == (0, F(21, 100), F(7959, 40000))
    error_bound = contraction_ratio / (1 - contraction_ratio) * abs(y2 - y1)
    assert error_bound == F(147, 40000)
    assert abs(y2 - root) == F(41, 40000) <= error_bound
    assert implicit_function(x, root, coefficient) == 0
    slope = 1 / (1 + 2 * coefficient * root)
    assert slope == F(10, 11)
    print("lesson: q=1/4, self-map bound 5/16, y2=7959/40000, error 41/40000 <= 147/40000, slope 10/11")

    assert not off_diagonal_metric(6)
    boundary_grid = [F(i, 2) for i in range(14)]
    assert all(off_diagonal_metric(t) == (1 <= t <= 5) for t in boundary_grid)
    print("RA2-E01: 6 violates triangle inequality; half-unit checks agree with [1,5]")

    vectors = tuple(product(range(-4, 5), repeat=2))
    for a, b in vectors:
        one, infinity = abs(a) + abs(b), max(abs(a), abs(b))
        assert infinity <= one <= 2 * infinity
        for radius in range(1, 5):
            assert not 2 * infinity < radius or one < radius
            assert not one < radius or infinity < radius
    assert abs(3) + abs(-4) == 7 and max(abs(3), abs(-4)) == 4
    print("RA2-E02: L1 and L-infinity distances 7,4; finite ball inclusions checked")

    samples = [F(i, 8) for i in range(-1, 26)]
    assert all((0 < x <= 2) == (0 <= x <= 2 and 0 < x < 3) for x in samples)
    assert [F(2, n) for n in range(1, 6)] == [2, 1, F(2, 3), F(1, 2), F(2, 5)]
    print("RA2-E03: relative open-set samples checked; 2/n approaches excluded endpoint 0")

    for eps in (F(1, 5), F(1, 19), F(1, 100)):
        start = eps.denominator + 1
        assert F(1, start) < eps
        assert all(abs(F(1, n) - F(1, m)) < eps
                   for n, m in product(range(start, start + 10), repeat=2))
    print("RA2-E04: 1/n Cauchy bounds checked at three rational tolerances")

    odd_reciprocals = [F(1, 2 * n + 1) for n in range(21)]
    assert odd_reciprocals[3] > F(1, 8)
    assert odd_reciprocals[4] == F(1, 9)
    assert all(term < F(1, 8) for term in odd_reciprocals[4:])
    print("RA2-E05: first index in |t|<1/8 is 4; sampled tail stays inside")

    grid = tuple(product((F(i, 4) for i in range(-8, 5)), (F(i, 4) for i in range(4, 13))))
    evaluate = lambda a, b: a**2 + 2 * b
    values = {point: evaluate(*point) for point in grid}
    assert min(values.values()) == evaluate(0, 1) == 2
    assert max(values.values()) == evaluate(-2, 3) == 10
    for a, b in product(grid, repeat=2):
        distance = max(abs(a[0] - b[0]), abs(a[1] - b[1]))
        assert abs(values[a] - values[b]) <= 6 * distance
    print("RA2-E06: exact endpoints attain 2 and 10; sampled Lipschitz bound 6")

    horizontal = [(F(i, 8), F(1)) for i in range(-8, 9)]
    vertical = [(F(0), F(i, 8)) for i in range(8, 25)]
    assert horizontal[8] == vertical[0] == (0, 1)
    h_image = [2 * a + b for a, b in horizontal]
    v_image = [2 * a + b for a, b in vertical]
    assert (min(h_image), max(h_image), min(v_image), max(v_image)) == (-1, 3, 1, 3)
    print("RA2-E07: two segments share (0,1); projected extrema -1,3 and 1,3")

    negative = [F(i, 8) for i in range(-16, -7)]
    positive = [F(i, 8) for i in range(8, 17)]
    assert all(1 <= F(1, 2) * abs(a - b) for a, b in product(negative, positive))
    assert F(1, 2) * abs(F(-1) - 1) == 1
    print("RA2-E08: sampled cross-component bound 1/2 attained on (-1,1)")

    q = F(2, 5)
    special_step = lambda t: (1 + 2 * t) / 5
    assert (special_step(F(0)), special_step(F(1))) == (F(1, 5), F(3, 5))
    x0, x1, x2 = iterate(special_step, F(1), 2)
    assert (x1, x2) == (F(3, 5), F(11, 25))
    assert q**2 * abs(x1 - x0) / (1 - q) == x2 - F(1, 3) == F(8, 75)
    assert special_step(F(1, 3)) == F(1, 3)
    print("RA2-E09: fixed point 1/3, iterates 3/5,11/25; exact error and bound 8/75")

    halves = iterate(lambda t: t / 2, F(1), 6)
    assert halves == [F(1, 2**n) for n in range(7)]
    not_self_map = lambda t: t / 2 + 1
    assert not_self_map(F(1)) == F(3, 2) > 1 and not_self_map(F(2)) == 2
    print("RA2-E10: first seven halvings agree with 2^-n; second map sends 1 to 3/2, fixes 2")

    determinant = 1 * 1 - 2 * 3
    assert determinant == -5
    first_component, second_component = F(1, determinant), F(-3, determinant)
    assert (first_component, second_component) == (F(-1, 5), F(3, 5))
    assert first_component + 2 * second_component == 1
    assert 3 * first_component + second_component == 0
    for x in (F(0), F(1, 5), F(-1, 3)):
        u, v = (-x - 2 * x**2) / 5, (3 * x + x**2) / 5
        assert u + 2 * v - x == 3 * u + v + x**2 == 0
    print("RA2-E11: determinant -5, implicit derivative (-1/5,3/5); explicit solutions replay")

    quarter = F(1, 4)
    roots = (F(-1, 2), F(1, 2))
    assert all(y**2 - quarter == 0 and y**2 + quarter > 0 for y in roots)
    assert (quarter**3 - quarter**3) == 0
    assert all(y**3 - x**3 == 0 for x, y in ((t, t) for t in samples))
    assert all(y**2 - 1 == 0 for y in (F(-1), F(1)))
    print("RA2-E12: squared roots at x=1/4 are ±1/2; cubic diagonal and other-root witness checked")

    for coefficient, y in product((F(1, 4), F(1, 2)), (F(-1, 5), F(0), F(1, 5))):
        q = coefficient
        x = y + coefficient * y**2
        assert abs(x) <= x_max and x_max + coefficient * ball_radius**2 <= F(3, 8)
        old = F(0)
        for _ in range(12):
            new = contraction_step(x, coefficient)(old)
            assert abs(new) <= ball_radius
            error = q * abs(new - old) / (1 - q)
            if error <= F(1, 100000):
                assert abs(new - y) <= error
                assert abs(implicit_function(x, new, coefficient)) <= (1 + q) * error
                break
            old = new
        else:
            raise AssertionError("project fixture did not reach the stated tolerance")
    print("project: six exact reference roots reached with certified error at most 1e-5")


if __name__ == "__main__":
    main()
