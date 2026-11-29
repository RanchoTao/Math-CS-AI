"""Check the worked example, the finite cases in the proofs and the project."""

from itertools import combinations, product


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def witness(total, first, second):
    for b in range(total // second + 1):
        remaining = total - b * second
        if remaining % first == 0:
            return remaining // first, b
    return None


def consecutive_start(first, second, limit):
    return next(n for n in range(limit + 1)
                if all(witness(v, first, second) for v in range(n, n + first)))


def main():
    bases = tuple(witness(n, 6, 11) for n in range(50, 56))
    check('Lesson | six base witnesses, smallest cutoff, first extra witness',
          (bases, consecutive_start(6, 11, 60), witness(56, 6, 11)),
          (((1, 4), (3, 3), (5, 2), (7, 1), (9, 0), (0, 5)), 50, (2, 4)))
    residuals = [49 - 11*b for b in range(5)]
    check('Lesson | residuals for 49 and negative witness',
          (residuals, witness(49, 6, 11)), ([49, 38, 27, 16, 5], None))
    assert all(witness(n, 6, 11) is not None for n in range(50, 501))
    print('Lesson | independent bounded check of 451 totals from 50 to 500')

    rows = ((2, 1, 2), (4, 7, 6))
    pair_positions = [[(i+1, j+1) for i, j in combinations(range(len(row)), 2) if row[i] == row[j]]
                      for row in rows]
    check('PM-E01 | equal distinct position pairs in the two rows', pair_positions, [[(1, 3)], []])

    fixtures = list(product(range(-6, 7), repeat=2))
    for u, v in fixtures:
        a, b = 4*u+1, 4*v+3
        assert (a+b, a*b+1) == (4*(u+v+1), 4*(4*u*v+3*u+v+1))
    print('PM-E02 | both expanded equalities checked on', len(fixtures), 'pairs')

    odd_values = [3*(2*k+1)+2 for k in range(-20, 21)]
    assert all(value % 2 == 1 for value in odd_values)
    print('PM-E03 | parity of 3n+2 at odd inputs:', sorted({value % 2 for value in odd_values}))

    candidates = list(range(-50, 51))
    check('PM-E04 | remainder of 2 mod 5 and valid n in [-50,50]',
          (2 % 5, [n for n in candidates if n % 5 == (n+2) % 5 == 0]), (2, []))

    for a, b in product(range(-30, 31, 6), repeat=2):
        assert (a+b) % 6 == 0
    check('PM-E05 | converse witness remainders (first, second, sum)',
          (1 % 6, 5 % 6, (1+5) % 6), (1, 5, 0))
    assert 9 % 3 == 0 and 9 % 6 != 0  # Misconception examples.

    for m in candidates:
        u, v = 2*m+1, 2*m-1
        assert u % 2 == v % 2 == 1 and u-v == 2 and u*u-v*v == 8*m
    u, v = 2*(-3)+1, 2*(-3)-1
    check('PM-E06 | example witnesses and square difference', (u, v, u*u-v*v), (-5, -7, -24))

    for n in range(81):
        brute = [(a, b) for a, b in product(range(n+1), (0, 1)) if n == 2*a+b]
        assert brute == [divmod(n, 2)]
    check('PM-E07 | unique witness for 37', divmod(37, 2), (18, 1))

    formula = lambda n: n*(3*n+7)//2
    for n in range(50):
        assert formula(n) == sum(3*k+2 for k in range(1, n+1))
        assert formula(n+1)-formula(n) == 3*(n+1)+2
    check('PM-E08 | empty sum and five-term sum', (formula(0), formula(5)), (0, 55))

    check('PM-E09 | four bases and witness for 18',
          (tuple(witness(n, 4, 5) for n in range(14, 18)), witness(18, 4, 5)),
          (((1, 2), (0, 3), (4, 0), (3, 1)), (2, 2)))
    assert all(witness(n, 4, 5) for n in range(14, 300))

    trace = [4*k for k in range(4)]
    check('PM-E10 | first reachable values and missing 1', (trace, 1 in trace), ([0, 4, 8, 12], False))

    pairs = [(u, v) for u, v in product(range(8), repeat=2) if u+v == 7]
    fixed = [v for v in range(8) if all(u+v == 7 for u in range(8))]
    check('PM-E11 | witnesses in each row, candidates for a single witness',
          (pairs, fixed), ([(u, 7-u) for u in range(8)], []))

    for n in candidates:
        assert 2*(3*n) - 5*n == n
        assert ((3*n) % 5 == 0) == (n % 5 == 0)
    check('PM-E12 | nonzero remainders after multiplication by 3',
          [3*r % 5 for r in range(1, 5)], [3, 1, 4, 2])

    project_start = consecutive_start(5, 8, 60)
    project_bases = [witness(n, 5, 8) for n in range(project_start, project_start + 5)]
    check('Project | cutoff, consecutive witnesses and predecessor',
          (project_start, project_bases, witness(project_start-1, 5, 8)),
          (28, [(4, 1), (1, 3), (6, 0), (3, 2), (0, 4)], None))
    print('PASS: lesson, all 12 exercises, and project')


if __name__ == '__main__':
    main()
