"""Recompute the kernel-method examples and exercises with the Python standard library."""

from fractions import Fraction
from math import sqrt


def dot(x, z):
    return sum(a * b for a, b in zip(x, z))


def multiply(matrix, vector):
    return [dot(row, vector) for row in matrix]


def gram(points, kernel):
    return [[kernel(a, b) for b in points] for a in points]


def diagonal_shift(matrix, shift):
    return [[value + (shift if i == j else 0) for j, value in enumerate(row)]
            for i, row in enumerate(matrix)]


def solve(matrix, target):
    n = len(target)
    rows = [[Fraction(v) for v in row] + [Fraction(y)] for row, y in zip(matrix, target)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i] != 0)
        rows[i], rows[pivot] = rows[pivot], rows[i]
        denominator = rows[i][i]
        rows[i] = [value / denominator for value in rows[i]]
        for j in range(n):
            if i != j:
                coefficient = rows[j][i]
                rows[j] = [a - coefficient * b for a, b in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def polynomial(x, z):
    return (1 + x * z)**2


def fit(points, target, kernel, ridge):
    k = gram(points, kernel)
    alpha = solve(diagonal_shift(k, ridge), target)
    return k, alpha


def predict(points, alpha, kernel, x):
    return dot(alpha, [kernel(value, x) for value in points])


def residual(k, alpha, target):
    return [y - fit_y for y, fit_y in zip(target, multiply(k, alpha))]


def centered_training(k):
    n = len(k)
    row_mean = [sum(row) / Fraction(n) for row in k]
    grand_mean = sum(row_mean) / n
    return [[k[i][j] - row_mean[i] - row_mean[j] + grand_mean for j in range(n)]
            for i in range(n)], row_mean, grand_mean


def centered_test(points, kernel, x, row_mean, grand_mean):
    raw = [kernel(value, x) for value in points]
    test_mean = sum(raw) / Fraction(len(raw))
    return [value - train_mean - test_mean + grand_mean
            for value, train_mean in zip(raw, row_mean)]


def close(actual, expected):
    assert abs(actual - expected) < 1e-12, (actual, expected)


def report(label, values):
    print(f"{label}: {values}")


def main():
    points, target = [-1, 1], [2, 4]
    lesson_gram, lesson_alpha = fit(points, target, polynomial, 1)
    assert lesson_gram == [[4, 0], [0, 4]]
    assert lesson_alpha == [Fraction(2, 5), Fraction(4, 5)]
    predictions = [predict(points, lesson_alpha, polynomial, x) for x in (0, 2)]
    assert predictions == [Fraction(6, 5), Fraction(38, 5)]
    assert residual(lesson_gram, lesson_alpha, target) == lesson_alpha
    # Equivalent primal problem in unscaled (1, x, x**2) coordinates.
    columns = list(zip(*[(1, x, x*x) for x in points]))
    penalty = [1, Fraction(1, 2), 1]
    normal_matrix = [[dot(a, b) + (penalty[i] if i == j else 0)
                      for j, b in enumerate(columns)] for i, a in enumerate(columns)]
    weights = solve(normal_matrix, [dot(column, target) for column in columns])
    assert weights == [Fraction(6, 5), Fraction(4, 5), Fraction(6, 5)]
    assert [dot(weights, (1, x, x*x)) for x in (0, 2)] == predictions
    report("Lesson", f"alpha={lesson_alpha}; predictions={predictions}; primal={weights}")

    def square_map(x):
        a, b = x
        return (a*a, sqrt(2)*a*b, b*b)

    points_2d = [(1, 2), (2, 1)]
    k = gram(points_2d, lambda x, z: dot(x, z)**2)
    assert k == [[25, 16], [16, 25]]
    for x in points_2d:
        for z in points_2d:
            close(dot(square_map(x), square_map(z)), dot(x, z)**2)
    report("KM-E01", f"explicit maps={list(map(square_map, points_2d))}; Gram={k}")

    k = gram([0, 2], lambda x, z: 1 + (x - z)**2)
    assert k == [[1, 5], [5, 1]]
    direction = (1, -1)
    assert multiply(k, direction) == [-4, 4]
    assert dot(direction, multiply(k, direction)) == -8
    assert multiply(k, (1, 1)) == [6, 6]
    report("KM-E02", "quadratic form=-8; eigenvalues=6,-4")

    points = [1, 1, 2]
    k = gram(points, lambda x, z: x*z)
    assert k == [[1, 1, 2], [1, 1, 2], [2, 2, 4]]
    basis = (points, (1, -1, 0), (1, 1, -1))
    for vector, eig in zip(basis, (6, 0, 0)):
        assert multiply(k, vector) == [eig*value for value in vector]
        assert multiply(diagonal_shift(k, Fraction(1, 2)), vector) == [
            (eig + Fraction(1, 2)) * value for value in vector]
    report("KM-E03", "spectra=(6,0,0) and (13/2,1/2,1/2)")

    def combined_kernel(x, z):
        return (1 + x*z) * (1 + (x*z)**2)

    for x in (-2, 0, 1):
        for z in (-2, 0, 1):
            assert combined_kernel(x, z) == dot([x**i for i in range(4)], [z**i for i in range(4)])
    k = gram([-2, 1], combined_kernel)
    assert k == [[85, -5], [-5, 4]]
    assert k[0][0]*k[1][1] - k[0][1]*k[1][0] == 315
    report("KM-E04", f"Gram={k}; determinant=315")

    points, target = [0, 2], [1, 3]
    k, alpha = fit(points, target, polynomial, 1)
    assert k == [[1, 1], [1, 25]]
    assert alpha == [Fraction(23, 51), Fraction(5, 51)]
    assert multiply(k, alpha) == [Fraction(28, 51), Fraction(148, 51)]
    assert residual(k, alpha, target) == alpha
    assert predict(points, alpha, polynomial, 1) == Fraction(4, 3)
    _, adjusted = fit(points, target, polynomial, 2)
    assert adjusted == [Fraction(3, 10), Fraction(1, 10)]
    assert residual(k, adjusted, target) == [Fraction(3, 5), Fraction(1, 5)]
    assert predict(points, adjusted, polynomial, 1) == Fraction(6, 5)
    report("KM-E05", f"ridge 1 alpha={alpha}, f(1)=4/3; ridge 2 alpha={adjusted}, f(1)=6/5")

    points, target = [-1, 1], [2, 4]
    checks = []
    for ridge in (1, 4):
        k, alpha = fit(points, target, polynomial, ridge)
        errors = residual(k, alpha, target)
        validation = predict(points, alpha, polynomial, 0)
        checks.append((dot(errors, errors), validation, (validation - Fraction(3, 4))**2))
    assert checks == [(Fraction(4, 5), Fraction(6, 5), Fraction(81, 400)),
                      (5, Fraction(3, 4), 0)]
    report("KM-E06", f"train SSE, valid prediction, valid squared error={checks}")

    x, y = [-3, -1, 2, 5], [-1, -1, 1, 1]
    w, bias = solve([[-1, 1], [2, 1]], [-1, 1])
    assert (w, bias) == (Fraction(2, 3), -Fraction(1, 3))
    scores = [w*value + bias for value in x]
    assert scores == [-Fraction(7, 3), -1, 1, 3]
    margins = [label*score for label, score in zip(y, scores)]
    assert min(margins) == 1
    assert [value for value, margin in zip(x, margins) if margin == 1] == [-1, 2]
    assert -bias/w == Fraction(1, 2) and 1/abs(w) == Fraction(3, 2)
    report("KM-E07", f"w={w}, b={bias}; scores={scores}; boundary=1/2; one-sided margin=3/2")

    x, y, c = [-1, 2], [-1, 1], Fraction(1, 4)
    k = gram(x, polynomial)
    contrast = dot(y, multiply(k, y))
    assert k == [[4, 1], [1, 25]] and contrast == 27
    a = Fraction(2, contrast)
    assert a == Fraction(2, 27) and 0 < a < c
    coeff = [a*label for label in y]
    biases = [label - predict(x, coeff, polynomial, point) for point, label in zip(x, y)]
    assert biases == [-Fraction(7, 9)] * 2
    score = biases[0] + predict(x, coeff, polynomial, 0)
    assert score == -Fraction(7, 9)
    report("KM-E08", f"dual curvature={contrast}; alpha={a}; b={biases[0]}; f(0)={score}")

    samples = [(-2, -1), (Fraction(1, 4), 1), (1, -1)]
    losses = []
    for w in (1, 0):
        losses.append([max(0, 1 - y*(w*x)) for x, y in samples])
    assert losses == [[0, Fraction(3, 4), 2], [1, 1, 1]]
    objectives = [(Fraction(1, 2) + c*sum(losses[0]), c*sum(losses[1])) for c in (1, 3)]
    assert objectives == [(Fraction(13, 4), 3), (Fraction(35, 4), 9)]
    report("KM-E09", f"losses={losses}; objectives by C={objectives}")

    points = [-1, 0, 1]
    k = gram(points, polynomial)
    k_centered, means, grand = centered_training(k)
    assert k == [[4, 1, 0], [1, 1, 1], [0, 1, 4]]
    assert means == [Fraction(5, 3), 1, Fraction(5, 3)] and grand == Fraction(13, 9)
    assert k_centered == [[Fraction(v, 9) for v in row] for row in (
        [19, -2, -17], [-2, 4, -2], [-17, -2, 19])]
    assert all(sum(row) == 0 for row in k_centered)
    for vector, eig in (((-1, 0, 1), 4), ((1, -2, 1), Fraction(2, 3)), ((1, 1, 1), 0)):
        assert multiply(k_centered, vector) == [eig*value for value in vector]
    q = [value/sqrt(2) for value in (-1, 0, 1)]
    projection = multiply(k_centered, q)
    for value, expected in zip(projection, (-2*sqrt(2), 0, 2*sqrt(2))):
        close(value, expected)
    report("KM-E10", f"Gram spectrum=4,2/3,0; normalized training scores={list(v/2 for v in projection)}")

    transformed = centered_test(points, polynomial, 2, means, grand)
    assert transformed == [Fraction(k, 9) for k in (-26, -20, 46)]
    projected = dot(q, transformed)/2
    close(projected, 2*sqrt(2))
    explicit_features = [(1, sqrt(2)*x, x*x) for x in points]
    explicit_mean = [sum(column)/len(points) for column in zip(*explicit_features)]
    feature_residuals = [[v - m for v, m in zip(row, explicit_mean)] for row in explicit_features]
    principal_direction = [dot(q, column)/2 for column in zip(*feature_residuals)]
    for value, expected in zip(principal_direction, (0, 1, 0)):
        close(value, expected)
    explicit_test = [v - m for v, m in zip((1, 2*sqrt(2), 4), explicit_mean)]
    close(dot(principal_direction, explicit_test), projected)
    check_train_point = centered_test(points, polynomial, 1, means, grand)
    close(dot(q, check_train_point)/2, sqrt(2))
    assert [line[2] for line in k_centered] == check_train_point
    report("KM-E11", f"test-centered vector={transformed}; z=2 score={projected:.12f}")

    points, target = [-1, 1], [-1, 1]
    observed = Fraction(1, 4)
    predictions = []
    for beta in (1, 2):
        def rbf(x, z):
            return Fraction(2)**(-beta*(x-z)**2)

        k, alpha = fit(points, target, rbf, 1)
        assert k[0][0] == k[1][1] == 1
        assert k[0][1] == Fraction(2)**(-4*beta)
        assert alpha == [Fraction(value, 1)/(2-k[0][1]) for value in target]
        predicted = predict(points, alpha, rbf, 2)
        predictions.append((predicted, abs(predicted - observed)))
    assert predictions == [(Fraction(255, 992), Fraction(7, 992)),
                           (Fraction(65535, 523264), Fraction(65281, 523264))]
    report("KM-E12", f"validation predictions and absolute errors={predictions}; beta=1 wins")


if __name__ == "__main__":
    main()
