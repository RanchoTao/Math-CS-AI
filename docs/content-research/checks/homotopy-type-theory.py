from itertools import permutations


def compose(after, before):
    return tuple(after[index] for index in before)


def inverse(permutation):
    return tuple(permutation.index(index) for index in range(len(permutation)))


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def main():
    e, f = (1, 2, 0), (2, 1, 0)
    identity = tuple(range(len(e)))
    check('主例', compose(f, e), (1, 0, 2))
    check('主例逆向', compose(compose(inverse(e), inverse(f)), compose(f, e)), identity)
    print('HT-E01: 运输后的元素与目标纤维中的 v 同型')
    print('HT-E02: 常值族中对 p 归纳，refl 分支化为 b=b')
    check('HT-E03, Fin3 回程', compose(inverse(e), e), identity)
    print('HT-E04: 对 p 归纳，ap_f(refl) 为 refl')
    square = compose(e, e)
    check('HT-E05', (inverse(e), square, compose(e, square)), ((2, 0, 1), (2, 0, 1), identity))
    reversed_order = compose(e, f)
    check('HT-E06', (reversed_order, next(i for i in identity if reversed_order[i] != compose(f, e)[i])), ((0, 2, 1), 0))
    check('HT-E07, Bool 自等价', list(permutations(range(2))), [(0, 1), (1, 0)])
    permutations_of_four = list(permutations(range(4)))
    two_fixed = [p for p in permutations_of_four if sum(i == v for i, v in enumerate(p)) == 2]
    check('HT-E08', (len(permutations_of_four), len(two_fixed)), (24, 6))
    print('HT-E09: 选 false 和 refl_false 作为递归数据')
    print('HT-E10: 两次取逆给回原路径')
    print('HT-E11: recPropTrunc 要求目标为命题')
    print('HT-E12: 等式项由逆等价的截面等式产生')


if __name__ == '__main__':
    main()
