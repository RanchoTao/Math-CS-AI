"""Run from the repository root with Python 3. Requires only the standard library."""

import cmath
from fractions import Fraction
from math import cos, factorial, fsum, pi, sin


def close(actual, expected, tolerance=1e-10):
    assert abs(actual - expected) <= tolerance, (actual, expected)


def circle_integral(function, center, radius, *, steps=4096, direction=1):
    step = direction * 2 * pi / steps
    samples = []
    for k in range(steps):
        offset = radius * cmath.exp(1j * step * (k + 0.5))
        samples.append(function(center + offset) * 1j * offset)
    return step * complex(fsum(z.real for z in samples), fsum(z.imag for z in samples))


def report(label, values):
    print(f"{label}: {values}")


def main():
    tail = Fraction(1, 2) ** 3 / (1 - Fraction(1, 2))
    entry_integral = tuple(Fraction(1, degree + 1) for degree in (1, 2))
    assert tail == Fraction(1, 4)
    assert entry_integral == (Fraction(1, 2), Fraction(1, 3))
    report("Readiness", f"geometric tail={tail}, integral=1/2+i/3")

    # Independent partial fractions for the lesson function.
    at_double = Fraction(3, 4)
    residue_at_one = Fraction(1, 16)
    residue_at_minus_three = -Fraction(1, 16)
    for x in map(Fraction, (0, 2, 4)):
        actual = (x + 2) / ((x - 1) ** 2 * (x + 3))
        reconstructed = at_double / (x - 1) ** 2
        reconstructed += residue_at_one / (x - 1) + residue_at_minus_three / (x + 3)
        assert actual == reconstructed

    def f(z):
        return (z + 2) / ((z - 1) ** 2 * (z + 3))

    expected_at_2 = 2j * pi * float(residue_at_one)
    expected_at_4 = 2j * pi * float(residue_at_one + residue_at_minus_three)
    values = [circle_integral(f, 0, radius) for radius in (2, 4)]
    close(values[0], expected_at_2)
    close(values[1], expected_at_4)
    report("Lesson", f"residues={residue_at_one}, {residue_at_minus_three}; integrals={values}")

    cases = [(0, 0.5, 0j), (0, 2, expected_at_2), (0, 4, expected_at_4),
             (0, 2.5, expected_at_2), (-3, 0.5, -expected_at_2)]
    errors = [abs(circle_integral(f, center, radius) - expected)
              for center, radius, expected in cases]
    assert max(errors) < 1e-10
    assert [r for r in (1, 3) if any(abs(p) == r for p in (1, -3))] == [1, 3]
    report("Project and completion", f"absolute errors={errors}; radii 1 and 3 hit poles")

    def nonholomorphic(z):
        return z * z + 2 * z.conjugate()

    a = 1 + 1j
    for t in (2 ** -4, 2 ** -8, 2 ** -12):
        horizontal = (nonholomorphic(a + t) - nonholomorphic(a)) / t
        vertical = (nonholomorphic(a + 1j * t) - nonholomorphic(a)) / (1j * t)
        close(horizontal - t, 4 + 2j)
        close(vertical - 1j * t, 2j)
    report("CX-E01", "horizontal and vertical limits are 4+2i and 2i")

    def from_uv(x, y):
        return x * x - y * y + 2 * x + 1j * ((2 * x + 2) * y + 3)

    for x, y in ((0, 0), (1, 1), (-2, 3)):
        z = complex(x, y)
        assert from_uv(x, y) == z * z + 2 * z + 3j
    h = 0.125
    derivative = (from_uv(1 + h, 1) - from_uv(1 - h, 1)) / (2 * h)
    assert from_uv(0, 0) == 3j and derivative == 4 + 2j
    report("CX-E02", f"v(0,0)=3, derivative={derivative}")

    def segment(start, end):
        delta = end - start
        return start.conjugate() * delta + (delta.real**2 + delta.imag**2) / 2

    direct = segment(0j, 2 + 1j)
    broken = segment(0j, 2 + 0j) + segment(2 + 0j, 2 + 1j)
    assert (direct, broken, broken - direct) == (2.5 + 0j, 2.5 + 2j, 2j)
    report("CX-E03", f"straight={direct}, broken={broken}")

    def cauchy_kernel(z):
        return (z**3 + 2 * z) / (z - 1) ** 3

    positive = circle_integral(cauchy_kernel, 1, 2)
    negative = circle_integral(cauchy_kernel, 1, 2, direction=-1)
    close(positive, 6j * pi)
    close(negative, -6j * pi)
    report("CX-E04", (positive, negative))

    coeffs = [Fraction(1, 2) ** (n + 1) for n in range(4)]
    w = Fraction(1, 2)
    true_value = 1 / (2 - w)
    partial = sum(coeff * w**n for n, coeff in enumerate(coeffs[:3]))
    bound = w**3 / (1 - w)
    assert coeffs == [Fraction(1, n) for n in (2, 4, 8, 16)]
    assert (true_value, partial, true_value - partial, bound) == (
        Fraction(2, 3), Fraction(21, 32), Fraction(1, 96), Fraction(1, 4))
    report("CX-E05", f"Taylor={coeffs}, radius=2, error={true_value - partial}, bound={bound}")

    inner = Fraction(1, 2)
    outer = Fraction(5, 2)
    for w, prefactor, ratio in (
        (inner, -1 / (2 * inner), inner / 2),
        (outer, 1 / outer**2, 2 / outer),
    ):
        partial = sum(prefactor * ratio**k for k in range(3))
        tail = prefactor * ratio**3 / (1 - ratio)
        assert partial + tail == 1 / (w * (w - 2))

    def ring_function(z):
        return 1 / ((z - 1) * (z - 3))

    ring_coefficients = [circle_integral(ring_function, 1, r) / (2j * pi)
                         for r in (1, 3)]
    close(ring_coefficients[0], -0.5)
    close(ring_coefficients[1], 0)
    report("CX-E06", f"inner/outer Laurent coefficients at exponent -1={ring_coefficients}")

    pole_terms = {n - 4: Fraction(1, factorial(n)) for n in range(2, 5)}
    essential_terms = {2 - n: Fraction(1, factorial(n)) for n in range(3, 12)}
    assert pole_terms[-2] == Fraction(1, 2)
    assert pole_terms[-1] == essential_terms[-1] == Fraction(1, 6)
    assert min(pole_terms) == -2 and len(essential_terms) == 9
    close(cmath.sin(2e-6) / 1e-6, 2)
    residues = [circle_integral(function, 0, 0.5) / (2j * pi) for function in (
        lambda z: (cmath.exp(z) - 1 - z) / z**4,
        lambda z: z**2 * cmath.exp(1 / z),
    )]
    for value in residues:
        close(value, 1 / 6)
    report("CX-E07", f"extension=2; pole order=2; residues={residues}")

    def two_poles(z):
        return (2 * z + 1) / (z * (z - 2))

    residue_0, residue_2 = Fraction(1, -2), Fraction(5, 2)
    for z in (Fraction(1), Fraction(3)):
        assert two_poles(z) == residue_0 / z + residue_2 / (z - 2)
    small = circle_integral(two_poles, 0, 1, direction=-1)
    large = circle_integral(two_poles, 0, 3)
    close(small, 1j * pi)
    close(large, 4j * pi)
    assert all(abs(z - 1) == 1 for z in (0, 2))
    report("CX-E08", f"residues={residue_0}, {residue_2}; integrals={small}, {large}")

    residue_imag = -Fraction(1, 2) + Fraction(7, 32)
    assert residue_imag == -Fraction(9, 32)
    step = pi / 4096
    angles = [-pi / 2 + (n + 0.5) * step for n in range(4096)]
    quadrature = step * fsum((8 * sin(t)**2 + cos(t)**2) / 8 for t in angles)
    close(quadrature, 9 * pi / 16)
    for radius in (4, 16, 64):
        arc_bound = pi * radius * (2 * radius**2 + 1) / (radius**2 - 4)**2
        assert arc_bound < 5 * pi / radius
    report("CX-E09", f"residue={residue_imag}i, real quadrature={quadrature}")

    def cayley(z):
        return (z - 2j) / (z + 2j)

    def inverse(w):
        return 2j * (1 + w) / (1 - w)

    assert cayley(2j) == 0j
    image = cayley(2 + 2j)
    close(image, complex(1 / 5, -2 / 5))
    for z in (2j, 1 + 1j, 2 + 2j):
        close(inverse(cayley(z)), z)
        close(abs(z + 2j)**2 - abs(z - 2j)**2, 8 * z.imag)
    for w in (0j, 0.5j, 0.3 - 0.4j):
        close(cayley(inverse(w)), w)
        close(inverse(w).imag, 2 * (1 - abs(w)**2) / abs(1 - w)**2)
    step = 1e-4
    cayley_derivative = (cayley(2j + step) - cayley(2j - step)) / (2 * step)
    close(cayley_derivative, -0.25j, tolerance=1e-8)
    report("CX-E10", f"images=0, {image}; derivative near 2i={cayley_derivative}")

    initial_angle = cmath.phase(cmath.exp(1j * pi / 6))
    image_angle = cmath.phase(cmath.exp(1j * pi / 6)**3)
    close(initial_angle, pi / 6)
    close(image_angle, pi / 2)
    step = 2 ** -20
    direction_1, direction_i = [
        ((1 + step * direction)**3 - (1 - step * direction)**3) / (2 * step)
        for direction in (1, 1j)
    ]
    close(direction_1, 3)
    close(direction_i, 3j)
    close(cmath.phase(direction_i / direction_1), pi / 2)
    report("CX-E11", f"angles={initial_angle}, {image_angle}; tangents={direction_1}, {direction_i}")

    radii = (10, 100, 1000)
    second_bounds = [Fraction(5 + 2 * r, r * r) for r in radii]
    assert second_bounds == [Fraction(1, 4), Fraction(41, 2000), Fraction(401, 200000)]
    assert (1 + 1j) * 2j + 3 == 1 + 2j
    for z in (0j, 1 + 0j, 2j, 10 + 10j):
        assert abs(3 + (1 + 1j) * z) <= 5 + 2 * abs(z)
    report("CX-E12", f"second coefficient bounds={second_bounds}; f(2i)=1+2i")


if __name__ == "__main__":
    main()
