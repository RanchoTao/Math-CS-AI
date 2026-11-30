"""Exact numerical checks for the Calculus of Variations page."""
from fractions import Fraction as F


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(label, result, flush=True)


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def diff(p):
    return [i * c for i, c in enumerate(p) if i]


def val(p, x):
    return sum(c*x**i for i, c in enumerate(p))


def integral(p, start=0, end=1):
    return sum(F(c, j+1) * (end**(j+1) - start**(j+1)) for j, c in enumerate(p))


def norm_sq(p):
    return integral(mul(p, p))


def linear_solve(matrix, rhs):
    rows = [list(map(F, [*row, b])) for row, b in zip(matrix, rhs)]
    for i in range(len(rows)):
        pivot = rows[i][i]
        rows[i] = [x / pivot for x in rows[i]]
        for j in range(len(rows)):
            if i != j:
                factor = rows[j][i]
                rows[j] = [x - factor*y for x, y in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def main():
    force = [1, 2]
    minimizer = [0, F(5, 6), F(-1, 2), F(-1, 3)]
    kinetic, load = norm_sq(diff(minimizer)), integral(mul(force, minimizer))
    check("Example (boundary, force, derivative squared, load, energy)",
          (val(minimizer, 0), val(minimizer, 1), [-x for x in diff(diff(minimizer))],
           kinetic, load, kinetic/2-load),
          (0, 0, force, F(61, 180), F(61, 180), F(-61, 360)))

    v, eta = [0, 1, -1], [0, 0, 1, -1]
    terms = [integral(mul(diff(v), diff(eta))), integral(mul(v, eta))]
    check("CV-E01", (val(eta, 0), val(eta, 1), terms, sum(terms)),
          (0, 0, [F(1, 6), F(1, 60)], F(11, 60)))
    line = [1, 2]
    check("CV-E02", (val(line, 0), val(line, 2), integral(mul(diff(line), diff(line)), 0, 2)/2),
          (1, 5, 4))
    w = [0, 3, -3]
    force_work = 6 * integral(w)
    check("CV-E03", (-diff(diff(w))[0], norm_sq(diff(w)), force_work, norm_sq(diff(w))/2-force_work),
          (6, 3, 3, F(-3, 2)))
    w = [0, 2, -1]
    kinetic, load = norm_sq(diff(w)), 2*integral(w)
    check("CV-E04", (val(w, 1), val(diff(w), 1), kinetic, load, kinetic/2-load),
          (1, 0, F(4, 3), F(4, 3), F(-2, 3)))
    w = [0, 6, -6]
    check("CV-E05", (-diff(diff(w))[0], integral(w), norm_sq(diff(w)), norm_sq(diff(w))/2),
          (12, 1, 12, 6))
    a, b = norm_sq(diff(v)), norm_sq(v)
    piece = a/2 - 6*b
    check("CV-E06", (a, b, piece, 2*piece), (F(1, 3), F(1, 30), F(-1, 30), F(-1, 15)))
    check("CV-E07 (squared load norm)", norm_sq(force), F(13, 3))
    bound = integral([0, 1], 0, F(1, 2)) + integral([1, -1], F(1, 2), 1)
    check("CV-E08 (Poincare bound and observed ratio)", (bound, b/a), (F(1, 4), F(1, 10)))
    for n in (2, 5, 13):
        cutoff = 1 - F(1, n)
        ramp = [1-n, n]
        check(f"CV-E09 n={n}", (integral(mul(ramp, ramp), cutoff, 1),
                               integral(mul(diff(ramp), diff(ramp)), cutoff, 1)),
              (F(1, 3*n), n))

    degenerate = lambda t: sum(F(1, 2) * (s**2 - 1)**2 for s in (t, -t))
    check("CV-E10 (zero, tent, scaled tent)", (degenerate(0), degenerate(1), degenerate(F(1, 2))),
          (1, 0, F(9, 16)))

    h = F(1, 4)
    system = [[2 if i == j else -1 if abs(i-j) == 1 else 0 for j in range(3)] for i in range(3)]
    rhs = [2*h*h] * 3
    interior = linear_solve(system, rhs)
    all_nodes = [0, *interior, 0]
    residual = [sum(a*b for a, b in zip(row, interior))-f for row, f in zip(system, rhs)]
    discrete = sum((b-a)**2/(2*h) for a,b in zip(all_nodes, all_nodes[1:])) - 2*h*sum(interior)
    continuous = norm_sq(diff(v))/2 - 2*integral(v)
    check("CV-E11 (interior, residual, discrete energy, continuous energy, difference)",
          (interior, residual, discrete, continuous, discrete - continuous),
          ([F(3, 16), F(1, 4), F(3, 16)], [0, 0, 0], F(-5, 32), F(-1, 6), F(1, 96)))
    halves = (integral(diff(v), 0, F(1, 2)), -integral(diff(v), F(1, 2), 1))
    check("CV-E12", (halves, sum(halves), 2*val(v, F(1, 2))),
          ((F(1, 4), F(1, 4)), F(1, 2), F(1, 2)))


if __name__ == "__main__":
    main()
