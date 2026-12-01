"""Recompute the lesson, all exercises and a project budget grid."""

from fractions import Fraction as Q
from itertools import product
from math import isclose, sqrt
from statistics import mean, pstdev


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def allocation(ratio_budget, a, b, alpha, beta):
    alpha = Q(alpha)
    beta = Q(beta)
    scale = (alpha * a / (beta * b)) ** (1 / (alpha + beta))
    parameters = scale * ratio_budget ** (beta / (alpha + beta))
    return parameters, ratio_budget / parameters


def verify_allocation(budget, loss_a, loss_b, alpha, beta, expected):
    parameters, tokens = allocation(budget, loss_a, loss_b, alpha, beta)
    assert isclose(parameters, expected[0], abs_tol=1e-10)
    assert isclose(tokens, expected[1], abs_tol=1e-10)
    assert isclose(parameters * tokens, budget, abs_tol=1e-10)
    assert isclose(alpha * loss_a / parameters**alpha, beta * loss_b / tokens**beta)
    return parameters, tokens


def count_duplicates(rows):
    training_hashes = {signature for _, signature, split in rows if split == 'train'}
    seen_in_test = set()
    conflicts = []
    repeats = []
    kept = []
    for document, signature, split in rows:
        if split != 'test':
            continue
        if signature in training_hashes:
            conflicts.append(document)
        elif signature in seen_in_test:
            repeats.append(document)
        else:
            kept.append(document)
            seen_in_test.add(signature)
    return conflicts, repeats, kept


def feasible_grid(candidates, budget, require_full):
    pairs = [(n, d) for n, d in product(candidates, repeat=2) if n * d <= budget]
    if require_full:
        pairs = [(n, d) for n, d in pairs if n * d == budget]
    return [(n, d, Q(2, n) + Q(1, d)) for n, d in pairs]


def minimum_model(rows):
    return min(rows, key=lambda item: (item[2], item[0], item[1]), default=None)


def matrix_vector(matrix, x):
    return tuple(sum(a*b for a, b in zip(row, x, strict=True)) for row in matrix)


def pairs_of_outcomes(first, second):
    pairs = list(zip(first, second, strict=True))
    count = len(pairs)
    improvement = sum(old == 0 and new == 1 for old, new in pairs)
    decline = sum(old == 1 and new == 0 for old, new in pairs)
    first_rate = Q(sum(first), count)
    second_rate = Q(sum(second), count)
    return first_rate, second_rate, second_rate-first_rate, improvement, decline


def main():
    n, d = verify_allocation(1024, 4, 2, 0.5, 0.5, (64, 16))
    model_loss = Q(3, 20) + Q(4, 8) + Q(2, 4)
    balanced_loss = Q(3, 20) + 6 / sqrt(32)
    check('Lesson | allocation, predicted loss, first-order terms',
          (n, d, model_loss, Q(1, 2) * Q(4, 8), Q(1, 2) * Q(2, 4)),
          (64, 16, Q(23, 20), Q(1, 4), Q(1, 4)))
    assert balanced_loss > model_loss
    check('Lesson | balanced loss and difference rounded to 6 places',
          (round(balanced_loss, 6), round(balanced_loss - float(model_loss), 6)),
          (1.210660, 0.060660))
    check('Lesson | alternative AM-GM product and minimizing u',
          (Q(4, 8) * Q(8, 16), 8**2), (Q(1, 4), 64))
    check('Misconception | budget ratio if both factors double',
          Q((2 * 64) * (2 * 16), 64 * 16), 4)

    cases = [(False, False, 1), (True, True, 3), (None, None, None)]
    decisions = []
    for broad, reusable, tasks in cases:
        if broad is None or reusable is None or tasks is None:
            decisions.append('needs evidence')
        else:
            decisions.append('supported' if broad and reusable and tasks > 1 else 'one task')
    check('FM-E01 | classifications on declared scope evidence', decisions,
          ['one task', 'supported', 'needs evidence'])

    rows = [('A', 'h1', 'train'), ('B', 'h1', 'test'), ('C', 'h2', 'train'),
            ('D', 'h3', 'test'), ('E', 'h3', 'test'), ('F', 'h4', 'test')]
    check('FM-E02 | original test rows, conflicts, same-split duplicates, kept',
          (sum(split == 'test' for _, _, split in rows), *count_duplicates(rows)),
          (4, ['B'], ['E'], ['D', 'F']))

    lengths = [min(size, 384) for size in (320, 512, 128, 640)]
    effective = sum(lengths)
    positions = 2 * len(lengths) * 384
    check('FM-E03 | lengths, per-epoch tokens, total effective, padded positions, difference',
          (lengths, effective, 2*effective, positions, positions - 2*effective),
          ([320, 384, 128, 384], 1216, 2432, 3072, 640))

    before = verify_allocation(64, 2, 1, 1, 2, (16, 4))
    after = verify_allocation(512, 2, 1, 1, 2, (64, 8))
    check('FM-E04 | initial and scaled allocations, ratios, initial marginal terms',
          (tuple(map(round, before)), tuple(map(round, after)),
           tuple(round(y/x) for x, y in zip(before, after)), (Q(2, 16), Q(2, 4**2))),
          ((16, 4), (64, 8), (4, 2), (Q(1, 8), Q(1, 8))))

    candidates = (2, 4, 8, 16)
    rows = feasible_grid(candidates, 32, require_full=True)
    check('FM-E05 | all feasible rows and winner', (rows, minimum_model(rows)),
          ([(2, 16, Q(17, 16)), (4, 8, Q(5, 8)), (8, 4, Q(1, 2)), (16, 2, Q(5, 8))],
           (8, 4, Q(1, 2))))
    check('FM-E05 | no pair at exactly 7', minimum_model(feasible_grid(candidates, 7, True)), None)

    measured = tuple(map(Q, ('1.35', '1.13', '0.96')))
    predictions = [('1.40', '1.10', '0.90'), ('1.33', '1.20', '0.97')]
    residuals = [[abs(Q(y) - truth) for y, truth in zip(predicted, measured)]
                 for predicted in predictions]
    check('FM-E06 | absolute errors and mean errors',
          (residuals, list(map(mean, residuals))),
          ([[Q(5, 100), Q(3, 100), Q(6, 100)], [Q(2, 100), Q(7, 100), Q(1, 100)]],
           [Q(7, 150), Q(1, 30)]))

    weights = ((1, 0), (0, 1), (1, 1))
    factor_b = ((2,), (-1,), (1,))
    factor_a = ((1, -2),)
    x = (3, 1)
    ax = matrix_vector(factor_a, x)
    delta = matrix_vector(factor_b, ax)
    old = matrix_vector(weights, x)
    updated = tuple(a + b for a, b in zip(old, delta))
    combined = tuple(tuple(value + b_row[0]*a for value, a in zip(row, factor_a[0]))
                     for row, b_row in zip(weights, factor_b))
    check('FM-E07 | Ax, BAx, base output, combined output in both forms',
          (ax, delta, old, updated, matrix_vector(combined, x)),
          ((1,), (2, -1, 1), (3, 1, 4), (5, 0, 5), (5, 0, 5)))

    m, n, rank = 128, 64, 4
    check('FM-E08 | dense parameters, trainable low-rank parameters, ratio',
          (m*n, rank*(m+n), Q(rank*(m+n), m*n)), (8192, 768, Q(3, 32)))

    options = [('frozen', (74, 82), 2), ('low rank', (78, 83), 5), ('full', (79, 80), 18)]
    averages = [Q(sum(task_acc), len(task_acc)) for _, task_acc, _ in options]
    winner = max((avg, label) for (label, _, cost), avg in zip(options, averages) if cost <= 6)
    check('FM-E09 | average validation and budget-constrained choice',
          (averages, winner), ([78, Q(161, 2), Q(159, 2)], (Q(161, 2), 'low rank')))

    base = [1, 1, 1, 1, 0, 0, 0, 0]
    adapted = [1, 0, 1, 1, 1, 1, 0, 0]
    check('FM-E10 | baseline, adapted, paired gain, improved, worsened',
          pairs_of_outcomes(base, adapted), (Q(1, 2), Q(5, 8), Q(1, 8), 2, 1))

    sizes = (100, 20)
    scores = []
    for actual in [(94, 4), (88, 9)]:
        scores.append((Q(sum(actual), sum(sizes)), mean(Q(a, b) for a, b in zip(actual, sizes))))
    check('FM-E11 | micro and macro accuracies of the two models', scores,
          [(Q(49, 60), Q(57, 100)), (Q(97, 120), Q(133, 200))])

    experiment = [(121, 119, 120), (115, 116, 114), (122, 123, 121)]
    experiment = [tuple(Q(value, 100) for value in group) for group in experiment]
    check('FM-E12 | controlled-run average losses', list(map(mean, experiment)),
          [Q(6, 5), Q(23, 20), Q(61, 50)])
    check('FM-E12 | run ranges', [max(group) - min(group) for group in experiment], [Q(1, 50)]*3)
    print('FM-E12 | population standard deviations:', list(map(pstdev, experiment)))

    project_results = []
    for budget in (8, 16, 32, 64):
        grid = feasible_grid(candidates, budget, False)
        winner = minimum_model(grid)
        selected_n, selected_d, selected_loss = winner
        alternative = next(row for row in grid if row[0]*row[1] == budget and row[2] > selected_loss)
        project_results.append((budget, winner, budget - selected_n*selected_d))
        print(f'Project | R={budget}, winner {winner}, comparison {alternative}')
    check('Project | budgets, allocation, unspent budget', project_results,
          [(8, (4, 2, Q(1)), 0), (16, (4, 4, Q(3, 4)), 0),
           (32, (8, 4, Q(1, 2)), 0), (64, (8, 8, Q(3, 8)), 0)])
    print('PASS: worked example, all 12 exercises and the project grid')


if __name__ == '__main__':
    main()
