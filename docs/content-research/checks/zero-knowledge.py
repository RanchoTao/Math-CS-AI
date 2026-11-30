from collections import Counter
from fractions import Fraction
from itertools import product


P, Q, G, A = 23, 11, 2, 16


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def group_rhs(challenge, response):
    return pow(G, response, P) * pow(A, challenge, P) % P


def validate(first, challenge, response):
    if not (0 <= challenge < Q and 0 <= response < Q):
        return 'scalar domain'
    if not (1 <= first < P and pow(first, Q, P) == 1):
        return 'group domain'
    return 'accept' if first == group_rhs(challenge, response) else 'equation'


def framed(*fields):
    return b''.join(bytes([len(field)]) + field for field in fields)


def main():
    witness, nonce, challenge = 4, 7, 3
    first, response = pow(G, nonce, P), (nonce - witness * challenge) % Q
    show('主例', (pow(G, witness, P), first, challenge, response, pow(G, response, P), pow(A, challenge, P), group_rhs(challenge, response)), (16, 13, 3, 6, 18, 2, 13))
    show('ZK-E01', ([a for a in range(Q) if pow(G, a, P) == 8], pow(0, Q, P)), ([3], 0))
    show('ZK-E02', Fraction(1, 8) ** 4, Fraction(1, 4096))
    show('ZK-E03', (next(k for k in range(1, P) if pow(G, k, P) == 1), pow(5, Q, P)), (11, 22))
    show('ZK-E04', (group_rhs(3, 5), validate(13, 3, 5)), (18, 'equation'))
    real = Counter((pow(G, v, P), c, (v - witness * c) % Q) for v, c in product(range(Q), repeat=2))
    show('ZK-E05', (sum(validate(*view) == 'accept' for view in real), validate(13, 11, 7)), (121, 'scalar domain'))
    simulated = Counter((group_rhs(c, r), c, r) for c, r in product(range(Q), repeat=2))
    show('ZK-E06', (group_rhs(7, 2), (2 + witness * 7) % Q, len(real), len(simulated), real == simulated), (3, 8, 121, 121, True))
    pair_count = 0
    for v, c1, c2 in product(range(Q), repeat=3):
        if c1 == c2:
            continue
        r1, r2 = (v - witness * c1) % Q, (v - witness * c2) % Q
        assert (r1 - r2) * pow(c2 - c1, -1, Q) % Q == witness
        pair_count += 1
    show('ZK-E07', pair_count, 1210)
    print('ZK-E08: 按挑战独立性和模拟量词检查，无数值输入')
    show('ZK-E09', ((b'ab' + b'c').hex(), (b'a' + b'bc').hex(), framed(b'ab', b'c').hex(), framed(b'a', b'bc').hex()), ('616263', '616263', '0261620163', '0161026263'))
    show('ZK-E10', [(w, t) for w, t in product(range(Q), repeat=2) if w*w % Q == t == 4], [(2, 4), (9, 4)])
    show('ZK-E11', len(bytes(32) * 3 + bytes(7)), 103)
    show('ZK-E12', [validate(*view) for view in [(13, 3, 6), (13, 3, 5), (13, 11, 7)]], ['accept', 'equation', 'scalar domain'])


if __name__ == '__main__':
    main()
