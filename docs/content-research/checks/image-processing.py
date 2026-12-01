"""Recompute the image-processing examples with Python and its standard library."""

import cmath
from fractions import Fraction
from math import atan2, degrees, floor, pi, sqrt
from statistics import median


def close(actual, expected, tolerance=1e-9):
    assert abs(actual - expected) < tolerance, (actual, expected)


def convolve(image, kernel, origin, boundary):
    rows, cols = len(image), len(image[0])

    def sample(row, col):
        if boundary == "periodic":
            return image[row % rows][col % cols]
        if boundary == "replicate":
            row = min(max(row, 0), rows - 1)
            col = min(max(col, 0), cols - 1)
        if 0 <= row < rows and 0 <= col < cols:
            return image[row][col]
        return 0

    return [[
        sum(weight * sample(m + origin[0] - a, n + origin[1] - b)
            for a, kernel_row in enumerate(kernel)
            for b, weight in enumerate(kernel_row))
        for n in range(cols)] for m in range(rows)]


def pad(image, rows, cols):
    padded = [[0] * cols for _ in range(rows)]
    for m, line in enumerate(image):
        padded[m][:len(line)] = line
    return padded


def dft(image, inverse=False):
    rows, cols = len(image), len(image[0])
    factor = 2j * pi if inverse else -2j * pi
    divisor = rows * cols if inverse else 1
    return [[sum(
        value * cmath.exp(factor * (u * m / rows + v * n / cols))
        for m, line in enumerate(image)
        for n, value in enumerate(line)
    ) / divisor for v in range(cols)] for u in range(rows)]


def spectral_filter(image, kernel):
    image_dft, kernel_dft = dft(image), dft(kernel)
    product = [[a * b for a, b in zip(line_a, line_b)]
               for line_a, line_b in zip(image_dft, kernel_dft)]
    return dft(product, inverse=True)


def max_grid_error(actual, expected):
    assert len(actual) == len(expected)
    assert all(len(line_a) == len(line_b) for line_a, line_b in zip(actual, expected))
    return max(abs(a - b) for row_a, row_b in zip(actual, expected)
               for a, b in zip(row_a, row_b))


def edge_indices(values, threshold):
    return {i for i, (a, b) in enumerate(zip(values, values[1:]))
            if abs(a - b) > threshold}


def median_three(values):
    extended = [values[0], *values, values[-1]]
    return [median(extended[i:i + 3]) for i in range(len(values))]


def report(label, result):
    print(f"{label}: {result}")


def main():
    rows = [[5, 1, 5, 1], [7, 3, 7, 3]]
    kernel = [[Fraction(1, 2), Fraction(1, 2)]]
    expected = [[3] * 4, [5] * 4]
    direct = convolve(rows, kernel, (0, 0), "periodic")
    assert direct == expected and sum(map(sum, direct)) == 32
    expected_spectrum = [[32, 0, 16, 0], [-8, 0, 0, 0]]
    assert max_grid_error(dft(rows), expected_spectrum) < 1e-9
    h = pad(kernel, 2, 4)
    spectrum = dft(h)
    for line in spectrum:
        close(line[0], 1)
        close(line[2], 0)
    spectral = spectral_filter(rows, h)
    error = max_grid_error(spectral, expected)
    assert error < 1e-9
    report("Lesson", f"spatial spectrum={expected_spectrum}; output={expected}; error={error:.3g}")

    source = [[1, 3, 1], [4, 2, 6], [0, 5, 9]]
    asymmetry = [[2, 1], [0, -1]]
    hidden = pad(asymmetry, 3, 3)
    circular = convolve(source, asymmetry, (0, 0), "periodic")
    assert max_grid_error(spectral_filter(source, hidden), circular) < 1e-9
    full = pad(source, 4, 4)
    linear = convolve(full, asymmetry, (0, 0), "zero")
    full_error = max_grid_error(spectral_filter(full, pad(asymmetry, 4, 4)), linear)
    assert full_error < 1e-9
    report("Two-axis checks", f"full zero-padded filtering error={full_error:.3g}")

    intensities = [Fraction(-1, 10), Fraction(1, 5), Fraction(1, 2), Fraction(6, 5)]
    clipped = [min(max(0, x), 1) for x in intensities]
    levels = [floor(x * 255 + Fraction(1, 2)) for x in clipped]
    assert levels == [0, 51, 128, 255]
    rounding_error = Fraction(levels[2], 255) - intensities[2]
    assert rounding_error == Fraction(1, 510)
    report("IP-E01", f"levels={levels}; code 128 error={rounding_error}")

    asymmetric = [-1, 0, 2]
    line = [2, 4, 9]
    correlation = sum(a * b for a, b in zip(line, asymmetric))
    convolution = convolve([line], [asymmetric], (0, 1), "zero")[0][1]
    assert (correlation, convolution) == (16, -5)
    report("IP-E02", f"correlation={correlation}; convolution={convolution}")

    pixels = [[8, 4], [2, 6]]
    average = [[Fraction(1, 9)] * 3 for _ in range(3)]
    zero = convolve(pixels, average, (1, 1), "zero")
    replicate = convolve(pixels, average, (1, 1), "replicate")
    assert zero == [[Fraction(20, 9)] * 2] * 2
    assert replicate == [[Fraction(50, 9), Fraction(46, 9)],
                         [Fraction(40, 9), Fraction(44, 9)]]
    assert convolve([[1, 1], [1, 1]], average, (1, 1), "replicate") == [[1, 1], [1, 1]]
    assert convolve([[1, 1], [1, 1]], average, (1, 1), "zero") == [[Fraction(4, 9)] * 2] * 2
    report("IP-E03", f"zero={zero}; replicate={replicate}; constant checks passed")

    patch = [9, 10, 255, 11, 10]
    a, b = [1, 0, 0], [0, 1, 0]
    combined = [x + y for x, y in zip(a, b)]
    assert (sum(patch), Fraction(sum(patch), len(patch)), median(patch)) == (295, 59, 10)
    assert (median(a), median(b), median(combined)) == (0, 0, 1)
    report("IP-E04", "mean=59; median=10; median(a),median(b),median(a+b)=0,0,1")

    separable = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    outer = [[a * b for a in separable] for b in separable]
    image = [[0, 1, 2], [3, 8, 5], [6, 7, 8]]
    center = convolve(image, outer, (1, 1), "zero")[1][1]
    first = convolve(image, [separable], (0, 1), "zero")
    second = convolve(first, [[weight] for weight in separable], (1, 0), "zero")
    assert [line[1] for line in first] == [1, 6, 7]
    assert center == second[1][1] == 5
    report("IP-E05", "direct=5; intermediate line values=[1,6,7]; separated=5")

    image = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    sobel = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
    gx = sum(value * weight for line, weights in zip(image, sobel)
             for value, weight in zip(line, weights))
    gy = sum(image[r][c] * sobel[c][r] for r in range(3) for c in range(3))
    assert (gx, gy, gx**2 + gy**2) == (24, 8, 640)
    angle = degrees(atan2(gy, gx))
    close(sqrt(gx**2 + gy**2), 8 * sqrt(10))
    close(angle, 18.43494882292201)
    close((angle + 90) % 180, 108.43494882292201)
    report("IP-E06", f"gradient={(gx, gy)}; magnitude={sqrt(640):.9f}; angles={angle:.6f}, {angle+90:.6f}")

    scores = [[0, 0, 0, 0, 0], [0, 9, 2, 5, 0], [0, 6, 1, 4, 0], [0, 0, 0, 0, 0]]
    retained = {(m, n): row[n] for m, row in enumerate(scores)
                for n in range(1, len(row) - 1)
                if row[n] > max(row[n - 1], row[n + 1])}
    assert retained == {(1, 1): 9, (1, 3): 5, (2, 1): 6, (2, 3): 4}
    linked = {position for position, score in retained.items() if score >= 7}
    work = list(linked)
    while work:
        row, col = work.pop()
        for neighbor in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
            if neighbor not in linked and retained.get(neighbor, 0) >= 4:
                linked.add(neighbor)
                work.append(neighbor)
    assert linked == {(1, 1), (2, 1)}
    report("IP-E07", f"NMS={retained}; linked={sorted(linked)}")

    impulse = [[2, 0, 0, 0], [0, 0, 0, 0]]
    shifted = [[0, 0, 0, 0], [0, 2, 0, 0]]
    original_dft, shifted_dft = dft(impulse), dft(shifted)
    assert max_grid_error(original_dft, [[2] * 4] * 2) < 1e-9
    close(shifted_dft[0][1], -2j)
    close(shifted_dft[1][1], 2j)
    assert max_grid_error([[abs(value) for value in row] for row in shifted_dft], [[2] * 4] * 2) < 1e-9
    assert max_grid_error(dft(shifted_dft, inverse=True), shifted) < 1e-9
    report("IP-E08", "unit shift: F[0,1]=-2i, F[1,1]=2i; all magnitudes=2")

    suffixes = (
        ([[1, 2]], [[2, 4, 1, 2]], [[4, 4, 1]]),
        ([[2, 1]], [[4, 2, 2, 1]], [[5, 2, 2]]),
    )
    for kernel, full_values, periodic_values in suffixes:
        image = [[2, 0, 1]]
        full_image = pad(image, 1, 4)
        assert convolve(full_image, kernel, (0, 0), "zero") == full_values
        assert convolve(image, kernel, (0, 0), "periodic") == periodic_values
        for source, target in ((full_image, full_values), (image, periodic_values)):
            estimate = spectral_filter(source, pad(kernel, 1, len(source[0])))
            assert max_grid_error(estimate, target) < 1e-9
        report("IP-E09", f"kernel={kernel[0]}; linear={full_values[0]}; periodic={periodic_values[0]}")

    striped = [8, 0] * 4
    smoothed = convolve([striped], [[Fraction(1, 2)] * 2], (0, 0), "periodic")[0]
    assert (striped[::2], striped[1::2]) == ([8] * 4, [0] * 4)
    assert smoothed[::2] == smoothed[1::2] == [4] * 4
    stride_three = list(range(0, len(striped), 3))
    assert stride_three == [0, 3, 6]
    assert striped[::3] == [8, 0, 8] and smoothed[::3] == [4, 4, 4]
    report("IP-E10", "stride 2: even=8, odd=0, filtered both=4; stride 3: [8,0,8] -> [4,4,4]")

    pixels = [2, 2, 6, 6]
    blur = convolve([pixels], [separable], (0, 1), "periodic")[0]
    detail = [a - b for a, b in zip(pixels, blur)]
    sharpened = [value + 2 * residue for value, residue in zip(pixels, detail)]
    assert blur == [3, 3, 5, 5] and detail == [-1, -1, 1, 1] and sharpened == [0, 0, 8, 8]
    assert sum(detail) == 0 and sum(pixels) == sum(sharpened) == 16
    assert max(pixels) - min(pixels) == 4 and max(sharpened) - min(sharpened) == 8
    report("IP-E11", "blur=[3,3,5,5]; residual=[-1,-1,1,1]; sharpened=[0,0,8,8]; mean=4")

    clean = [2, 2, 2, 8, 8, 8, 8]
    noisy = [2, 2, 2, 8, 11, 8, 8]
    assert [abs(a - b) for a, b in zip(noisy, noisy[1:])] == [0, 0, 6, 3, 3, 0]
    target = edge_indices(clean, 2)
    assert target == {2} and median_three(noisy) == clean
    raw_edges, filtered_edges = edge_indices(noisy, 2), edge_indices(median_three(noisy), 2)
    assert (raw_edges, filtered_edges) == ({2, 3, 4}, {2})
    metrics = [(Fraction(len(edges & target), len(edges)), Fraction(len(edges & target), len(target)))
               for edges in (raw_edges, filtered_edges)]
    assert metrics == [(Fraction(1, 3), 1), (1, 1)]
    thin = [2, 2, 8, 2, 2]
    assert edge_indices(thin, 2) == {1, 2}
    assert median_three(thin) == [2] * 5 and edge_indices(median_three(thin), 2) == set()
    report("IP-E12", f"precision/recall before and after={metrics}; median removed the thin line")


if __name__ == "__main__":
    main()
