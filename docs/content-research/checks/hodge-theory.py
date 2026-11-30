from fractions import Fraction as F
from math import cos, isclose, pi


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def torus_norms(harmonic, a, b):
    sample_count = 96
    sums, cross = [0.0]*3, [0.0]*3
    for j in range(sample_count):
        c = cos(2*pi*j/sample_count)
        parts = [harmonic, (a*c, 0), (0, b*c)]
        for i, p in enumerate(parts):
            sums[i] += dot(p, p) / sample_count
            cross[i] += dot(p, parts[(i+1) % 3]) / sample_count
    assert all(isclose(result, 0, abs_tol=1e-12) for result in cross)
    return tuple(F(s).limit_denominator() for s in sums)


def star(vector):
    x, y = vector
    return -y, x


def cup(a, b):
    return a[0]*b[1] + a[1]*b[0]


def main():
    show('主例', torus_norms((2, -1), 1, 3), (5, F(1, 2), F(9, 2)))
    show('HO-E01', (star((3, -2)), star(star((3, -2)))), ((2, 3), (-3, 2)))
    form = (5, 2)
    show('HO-E02', ((dot(form, (1, 0)), dot(form, (0, 1))), dot(form, form)), ((5, 2), 29))
    print('HO-E03: ‖dβ‖²=⟨β,δdβ⟩=0')
    show('HO-E04', torus_norms((1, 4), 2, -1), (17, 2, F(1, 2)))
    print('HO-E05: 以正交性比较任意同类代表的平方范数')
    show('HO-E06', (2*3)**2, 36)
    print(f'HO-E06 特征值: {36*pi*pi}')
    print('HO-E07: 同阶 Laplacian 分别作用于两个型')
    show('HO-E08', (6//2, 6//2, 5 % 2 == 0), (3, 3, False))
    show('HO-E09', 14 - 2*3, 8)
    show('HO-E10', cup((2, 3), (2, 3)), 12)
    show('HO-E11', cup((2, 3), (2, -3)), 0)
    print('HO-E12: 比较精确有理类、复型与代数循环条件')


if __name__ == '__main__':
    main()
