from fractions import Fraction
from itertools import product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def multiply(left, right, modulus=None, square_of_generator=-1):
    a, b = left
    c, d = right
    result = (a * c + square_of_generator * b * d, a * d + b * c)
    return tuple(value % modulus for value in result) if modulus else result


def norm_poly(roots):
    # Compute the ascending coefficients of the product of (1 - root*T).
    coefficients = [(1, 0)]
    for root in roots:
        result = [(0, 0)] * (len(coefficients) + 1)
        for index, value in enumerate(coefficients):
            result[index] = tuple(a + b for a, b in zip(result[index], value))
            next_value = multiply(value, root)
            result[index + 1] = tuple(a - b for a, b in zip(result[index + 1], next_value))
        coefficients = result
    assert all(imaginary == 0 for _, imaginary in coefficients)
    return tuple(real for real, _ in coefficients)


def prime_field_count(prime):
    return 1 + sum((y * y - x * x * x + x) % prime == 0 for x, y in product(range(prime), repeat=2))


def extension_count():
    # F25 = F5[u]/(u^2 - 2), where 2 is not a square modulo 5.
    field = tuple(product(range(5), repeat=2))

    def times(left, right):
        return multiply(left, right, modulus=5, square_of_generator=2)

    count = 1
    for x in field:
        cube = times(times(x, x), x)
        rhs = tuple((a - b) % 5 for a, b in zip(cube, x))
        count += sum(times(y, y) == rhs for y in field)
    return count


def main():
    point_counts = tuple(prime_field_count(p) for p in (3, 5, 7))
    traces = tuple(p + 1 - count for p, count in zip((3, 5, 7), point_counts))
    alpha, beta = (-1, 2), (-1, -2)
    roots2 = (multiply(alpha, alpha), multiply(alpha, beta), multiply(beta, beta))
    check('主例，模 5 点数与迹', (point_counts[1], traces[1]), (8, -2))
    check('主例，标准与对称平方分母', (norm_poly((alpha, beta)), norm_poly(roots2)), ((1, 2, 5), (1, 1, -5, -125)))
    square_classes = {x * x % 5 for x in range(1, 5)}
    check('LG-E01，二次特征', tuple(1 if p % 5 in square_classes else -1 for p in (2, 11)), (-1, 1))
    powers_of_two = {pow(2, exp, 5): exp for exp in range(4)}
    powers_of_i = ((1, 0), (0, 1), (-1, 0), (0, -1))
    check('LG-E02，四次特征', tuple(powers_of_i[powers_of_two[g]] for g in (2, pow(2, -1, 5))), ((0, 1), (0, -1)))
    inverse_roots = tuple((Fraction(re, 5), Fraction(-im, 5)) for re, im in (alpha, beta))
    check('LG-E03，逆矩阵的分母', norm_poly(inverse_roots), (1, Fraction(2, 5), Fraction(1, 5)))
    reciprocal = [1, 3]
    for _ in range(2):
        reciprocal.append(3 * reciprocal[-1] - 7 * reciprocal[-2])
    check('LG-E04，倒数到三次', tuple(reciprocal), (1, 3, 2, -15))
    check('LG-E05，二次扩域点数', (extension_count(), 25 + 1 - (roots2[0][0] + roots2[2][0])), (32, 32))
    check('LG-E06，点数与迹', (point_counts, traces), ((4, 8, 8), (0, -2, 0)))
    print('LG-E07: 比较前对齐地点、Frobenius、Tate 扭曲与变量')
    check('LG-E08，不同分母', (norm_poly(((1, 0), (2, 0))), norm_poly(((-1, 0), (4, 0)))), ((1, -3, 2), (1, -3, -4)))
    negative = (tuple(-value for value in alpha), tuple(-value for value in beta))
    first, second = negative
    twisted_square = norm_poly((multiply(first, first), multiply(first, second), multiply(second, second)))
    check('LG-E09，二次扭曲', (norm_poly(negative), norm_poly((multiply(first, second),)), twisted_square), ((1, -2, 5), (1, -5), (1, 1, -5, -125)))
    cubes = [multiply(x, y) for x, y in zip(roots2 + (roots2[2],), (alpha, alpha, alpha, beta))]
    check('LG-E10，对称立方的迹', tuple(sum(root[i] for root in cubes) for i in (0, 1)), (12, 0))
    print('LG-E11: 依底域、群、局部或整体分别表述')
    print('LG-E12: 有限素数样本仅核对对应地点')


if __name__ == '__main__':
    main()
