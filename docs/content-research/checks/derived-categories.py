from math import gcd


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def cyclic_map(modulus, multiplier):
    values = [(multiplier * x) % modulus for x in range(modulus)]
    return [x for x, y in enumerate(values) if y == 0], sorted(set(values))


def main():
    kernel, image = cyclic_map(4, 6)
    show('主例', (kernel, image, {-1: len(kernel), 0: 4 // len(image)}), ([0, 2], [0, 2], {-1: 2, 0: 2}))
    show('DC-E01', {degree - 1: order for degree, order in {-2: 3, 1: 5}.items()}, {-3: 3, 0: 5})
    show('DC-E02', (gcd(7, 7), [x for x in range(-7, 8) if 7 * x == 0]), (7, [0]))
    kernel, image = cyclic_map(12, 8)
    show('DC-E03', (kernel, image, len(kernel), 12 // len(image)), ([0, 3, 6, 9], [0, 4, 8], 4, 4))
    show('DC-E04', [order for order in range(1, 31) if order % 15 == 0 and 15 % order == 0], [15])
    print('DC-E05: 用各次 H(g)=H(gf)H(f)⁻¹ 检查，再用锥判据')
    print('DC-E06: 局部化将跨度映成 f∘s⁻¹，按箭头类型检查')
    kernel, image = cyclic_map(10, 15)
    show('DC-E07', (kernel, image, len(kernel), 10 // len(image)), ([0, 2, 4, 6, 8], [0, 5], 5, 5))
    kernel, image = cyclic_map(6, 9)
    show('DC-E08', (len(kernel), 6 // len(image)), (3, 3))
    previous_kernel, previous_image = cyclic_map(8, 4)
    next_kernel, next_image = cyclic_map(8, 2)
    assert set(previous_image) <= set(next_kernel)
    show('DC-E09', (next_kernel, previous_image, len(next_kernel) // len(previous_image), 8 // len(previous_image)), ([0, 4], [0, 4], 1, 4))
    show('DC-E10', {-1: len(previous_kernel), 0: len(next_kernel) // len(previous_image), 1: 8 // len(next_image)}, {-1: 4, 0: 1, 1: 2})
    print('DC-E11: 检查两个好截断箭头的次数及逐次同构')
    three_torsion, _ = cyclic_map(9, 3)
    show('DC-E12', (three_torsion, set(x % 3 for x in three_torsion)), ([0, 3, 6], {0}))


if __name__ == '__main__':
    main()
