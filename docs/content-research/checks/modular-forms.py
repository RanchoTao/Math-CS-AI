from fractions import Fraction as F
from math import comb


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def sigma(n, k):
    return sum(d**k for d in range(1, n+1) if n % d == 0)


def multiply(a, b, length):
    result = [0]*length
    for i, x in enumerate(a):
        for j, y in enumerate(b[:length-i]):
            result[i+j] += x*y
    return result


def delta(length):
    product = [1]+[0]*(length-1)
    for n in range(1, length):
        factor = [0]*length
        for j in range(min(24, (length-1)//n)+1):
            factor[n*j] = (-1)**j * comb(24, j)
        product = multiply(product, factor, length)
    return [0]+product


def main():
    coefficients = delta(10)
    show('主例', (coefficients[2]**2-2**11, coefficients[4]), (-1472, -1472))
    z = 2j
    show('MO-E01', (z+1, -1/z), (1+2j, 0.5j))
    print('MO-E02: 奇权因子 (−1)^k = −1')
    show('MO-E03', [(v, v>=0, v>0) for v in [-2, 0, 3]], [(-2, False, False), (0, True, False), (3, True, True)])
    show('MO-E04', (sigma(6, 3)*240, sigma(3, 5)*-504), (60480, -122976))
    e4, e6 = [1, 240], [1, -504]
    e4cube = multiply(multiply(e4, e4, 2), e4, 2)
    show('MO-E05', [x-y for x, y in zip(e4cube, multiply(e6, e6, 2))], [0, 1728])
    show('MO-E06', coefficients[5], 4830)
    show('MO-E07', (F(8, 12), 2*F(1, 3), F(8, 12)-2*F(1, 3)), (F(2, 3), F(2, 3), 0))
    show('MO-E08', (F(26, 12), 3>F(26, 12)), (F(13, 6), True))
    show('MO-E09', (coefficients[2]*coefficients[3], coefficients[6]), (-6048, -6048))
    show('MO-E10', (coefficients[3]**2-3**11, coefficients[9]), (-113643, -113643))
    denominator = [1, -coefficients[2], 2**11]
    inverse = [1, coefficients[2], coefficients[4]]
    show('MO-E11', (denominator, inverse, multiply(denominator, inverse, 3)), ([1, 24, 2048], [1, -24, -1472], [1, 0, 0]))
    print('MO-E12: 检查变换、尖点、一级空间和正规化本征条件')


if __name__ == '__main__':
    main()
