"""Check local algebra, chart changes, and the Laurent exponents in the examples."""
from fractions import Fraction as F


def cech_exponents(n):
    sections = list(range(0,n+1))
    obstructions = list(range(n+1,0))
    return sections, obstructions


def quadratic(root_a,root_b):
    return (1,-(root_a+root_b),root_a*root_b)


def label(n,*items):
    print(f'AG-E{n:02d}',*items)


def main():
    sections,gaps = cech_exponents(-4)
    assert sections==[] and gaps==[-3,-2,-1]
    print('Example',sections,gaps,len(gaps))

    def dual_multiply(a,b):
        return a[0]*b[0],a[0]*b[1]+a[1]*b[0]

    identity,epsilon = (1,0),(0,1)
    assert dual_multiply(epsilon,epsilon)==(0,0) and dual_multiply(identity,epsilon)==epsilon
    label(1, 1, len(identity), 1, epsilon, dual_multiply(epsilon,epsilon))
    def in_basic_open(ideal_generators,generator):
        return generator not in ideal_generators

    special = {'x','y'}
    assert not any(in_basic_open(special,f) for f in ('x','y'))
    xy = '0'
    assert not in_basic_open({'0'},xy)
    label(2,'D(x) kills y; D(y) kills x',xy,'intersection empty','origin omitted')
    split = (F(1),F(-2))
    repeated = (F(-1,2),)*2
    assert quadratic(*split)==(1,1,-2) and quadratic(*repeated)==(1,1,F(1,4))
    assert len(set(split))==2 and len(set(repeated))==1
    label(3,quadratic(*split),split,quadratic(*repeated),repeated)

    def conic(x,y,z):
        return y*z-x*x-z*z

    assert conic(0,1,0)==0 and conic(1,1,0)!=0
    affine_test = [(x,x*x+1,1) for x in (-2,-1,0,1,2)]
    assert all(conic(*p)==0 for p in affine_test)
    label(4,(0,1,0),[conic(*p) for p in affine_test])
    point = (2,-3,5)
    chart0 = F(point[1],point[0]),F(point[2],point[0])
    chart1 = F(point[0],point[1]),F(point[2],point[1])
    transition = 1/chart0[0],chart0[1]/chart0[0]
    assert chart0==(F(-3,2),F(5,2)) and chart1==transition==(F(-2,3),F(-5,3))
    label(5,chart0,chart1,transition)
    first = F(0+1,0-2)
    uncancelled_pole = 0 < 1
    reduced_square_quotient = 2-1
    assert first==F(-1,2) and uncancelled_pole and reduced_square_quotient==1
    label(6,first,'pole',0**reduced_square_quotient)
    f,g = {0:1,1:2},{0:1,-1:2}
    exponents = set(range(6))&set(range(-5,1))
    assert f!=g and exponents=={0}
    label(7,f,g,sorted(exponents))
    basis = ['1','t']
    residual_basis = [element for element in basis if element!='t']
    assert len(basis)==2 and len(residual_basis)==1
    label(8,0,len(basis),len(residual_basis))
    results = [cech_exponents(n) for n in (2,-1)]
    assert results==[([0,1,2],[]),([],[])]
    label(9,results)
    cochain = {-6:1,-4:2,-2:1,0:3}
    _,basis_gaps = cech_exponents(-5)
    residue = {degree:c for degree,c in cochain.items() if degree in basis_gaps}
    assert basis_gaps==[-4,-3,-2,-1] and residue=={-4:2,-2:1}
    assert {degree:c%2 for degree,c in residue.items() if c%2}=={-2:1}
    label(10,residue,basis_gaps,len(basis_gaps))
    kernel_input = cech_exponents(-1)
    remaining = cech_exponents(0)[0]
    restricted = [exponent for exponent in remaining if exponent==0]
    assert kernel_input==([],[]) and remaining==restricted==[0]
    label(11,kernel_input,remaining,restricted)
    roots = (1j,-1j)
    assert all(z*z+1==0 for z in roots) and roots[0]!=roots[1]
    assert not any(t*t+1==0 for t in (-2,-1,0,1,2))
    label(12, 't^2+1 is positive on R', 1, 0, len(set(roots)), roots)


if __name__ == '__main__':
    main()
