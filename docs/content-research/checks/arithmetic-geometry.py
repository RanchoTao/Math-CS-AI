from fractions import Fraction as F
from itertools import product


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def fibers(p):
    return [sum((y*y-(x**3-x+1))%p==0 for y in range(p)) for x in range(p)]


def add(a,b):
    return ((a[0]+b[0])%5, (a[1]+b[1])%5)


def neg(a):
    return ((-a[0])%5, (-a[1])%5)


def multiply(a,b):
    return ((a[0]*b[0]+2*a[1]*b[1])%5, (a[0]*b[1]+a[1]*b[0])%5)


def main():
    delta = -16*(4*(-1)**3+27)
    n5 = 1+sum(fibers(5))
    a5 = 6-n5
    show('主例', (delta, fibers(5), n5, a5, (1, -a5, 5)), (-368, [2,2,0,1,2], 8, -2, (1,2,5)))
    points = [(x,y,0) for x,y in product(range(5), repeat=2) if (x,y)!=(0,0) and x**3%5==0]
    show('AG-E01', {(x*pow(y,-1,5),1,z) for x,y,z in points}, {(0,1,0)})
    show('AG-E02', (delta%7, delta%23), (3,0))
    candidates = [x for x in range(23) if (3*x*x-1)%23==0]
    show('AG-E03', (candidates, [(x,0) for x in candidates if (x**3-x+1)%23==0]), ([10,13], [(13,0)]))
    n7, n11 = 1+sum(fibers(7)), 1+sum(fibers(11))
    a7, a11 = 8-n7, 12-n11
    show('AG-E04', (fibers(7),n7,a7), ([2,2,1,2,0,2,2],12,-4))
    show('AG-E05', (n11,a11, a11**2<=4*11), (10,2,True))
    field = list(product(range(5),repeat=2))
    rhs = lambda x: add(add(multiply(multiply(x,x),x),neg(x)),(1,0))
    n25 = 1+sum(multiply(y,y)==rhs(x) for x,y in product(field,repeat=2))
    show('AG-E06', (n25, 25+1-(a5*a5-2*5)), (32,32))
    root = -1+2j
    show('AG-E07', (a5*a5-4*5, root*root+2*root+5, int((root*root.conjugate()).real)), (-16,0,5))
    show('AG-E08', (tuple(x%3 for x in (4,8)),tuple(x%9 for x in (13,17))), ((1,2),(4,8)))
    show('AG-E09', (a7%5,7%5), (1,2))
    denom = 1-a7*F(1,7)+7*F(1,7)**2
    show('AG-E10', (denom, 1/denom, F(7,n7)), (F(12,7),F(7,12),F(7,12)))
    print('AG-E11: 依据最小模型、约化和分裂条件选择局部因子')
    show('AG-E12', (a5, a7, a11), (-2,-4,2))


if __name__ == '__main__':
    main()
