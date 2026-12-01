from itertools import combinations, product


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def pullback(modulus, left, right):
    arrows = [(x, (x+b-a)%modulus, a, b) for x,a,b in product(range(modulus),left,right)]
    parts = {frozenset(target for source,target,_,_ in arrows if source==x) for x in range(modulus)}
    autos = [sum(source==target==x for source,target,_,_ in arrows) for x in range(modulus)]
    return len(parts), sorted(map(len,parts)), autos, len(arrows)


def main():
    show('主例', pullback(5,[0],[0]),(5,[1]*5,[1]*5,5))
    print('HC-E01: 分量顺序 F(x)→G(x)→H(x)')
    print('HC-E02: 对 αₓ 使用 η 的自然性')
    show('HC-E03',[len(list(combinations(range(4),i))) for i in range(1,5)],[4,6,4,1])
    faces = [tuple(x for x in range(4) if x!=i) for i in range(4)]
    show('HC-E04',(faces[1],faces[:1]+faces[2:]),((0,2,3),[(1,2,3),(0,1,3),(0,1,2)]))
    print('HC-E05: 由函子性检查 0→2 为 g∘f')
    arrows = [(a,b) for a,b in product(range(2),repeat=2) if a<=b]
    show('HC-E06',[(a,b) for a,b in arrows if (a,b)==(1,0)],[])
    print('HC-E07: ⋆ 和 S¹ 的 π₀ 均为单元素，π₁ 分别平凡和 ℤ')
    show('HC-E08',len(list(product(*[]))),1)
    show('HC-E09',pullback(6,[0,2,4],[0,3]),(1,[6],[1]*6,36))
    show('HC-E10',pullback(6,[0,2,4],[0,2,4]),(2,[3,3],[3]*6,54))
    show('HC-E11',pullback(1,[0],[0]),(1,[1],[1],1))
    print('HC-E12: 检查是否保留连接数据与相关等价假设')


if __name__ == '__main__':
    main()
