from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def cover(p, n):
    return 1-(1-p)**n


def main():
    c = cover(F(1, 4), 4)
    show('主例', (c, c*F(4, 5)), (F(175, 256), F(35, 64)))
    show('RM-E01', cover(F(1, 3), 3), F(19, 27))
    correlated = [(False,)*4, (True,)*4]
    show('RM-E02', sum(w for bits, w in zip(correlated, [F(2, 3), F(1, 3)]) if any(bits)), F(1, 3))
    voices = Counter(map(F, ['1/2', '0.50', '2/4', '3/4']))
    show('RM-E03', voices.most_common(), [(F(1, 2), 3), (F(3, 4), 1)])
    p = F(3, 4)
    exact = sum(comb(3, j)*p**j*(1-p)**(3-j) for j in [2, 3])
    enumerated = sum(p**sum(bits)*(1-p)**(3-sum(bits)) for bits in product([0, 1], repeat=3) if sum(bits)>=2)
    show('RM-E04', (exact, enumerated), (F(27, 32), F(27, 32)))
    show('RM-E05', (F(14, 20), F(11, 14), F(11, 20), 14-11, 20-14), (F(7, 10), F(11, 14), F(11, 20), 3, 6))
    target = Counter([2, 5, 7])
    show('RM-E06', [(value, Counter(values)==target) for value, values in [(2*7+5,[2,7,5]), (7+5+7,[7,5,7])]], [(19, True), (19, False)])
    checks = [8+4==12, 12*2==26, 26-2==24]
    show('RM-E07', (checks.index(False)+1, (8+4)*2, 26-2), (2, 24, 24))
    show('RM-E08', 3+2*2*3, 15)
    after = 12+3-2
    show('RM-E09', (F(after, 20), F(after-12, 20), F(3, 8), F(2, 12)), (F(13, 20), F(1, 20), F(3, 8), F(1, 6)))
    print('RM-E10: 正确性标签为外部反馈，配对对照另保留')
    show('RM-E11', divmod(60, 10+5), (4, 0))
    print('RM-E12: 难题固定检查器，易题固定候选池')


if __name__ == '__main__':
    main()
