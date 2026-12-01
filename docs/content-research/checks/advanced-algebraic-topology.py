"""Reproduce the integer calculations, filtration and degree checks on the page."""
from math import lcm


def multiplication(d):
    """Return the free rank of the kernel and a label for the cokernel."""
    if d == 0:
        return 1,'Z'
    quotient = '0' if abs(d) == 1 else f'Z/{abs(d)}'
    return 0,quotient


def circle_bundle(d):
    kernel_rank,cokernel = multiplication(d)
    return ('Z',cokernel,'Z' if kernel_rank else '0','Z')


def outgoing(p, q, r):
    return p-r,q+r-1


def incoming(p, q, r):
    return p+r,q-r+1


def cyclic_order(value, modulus):
    return next(k for k in range(1,modulus+1) if k*value % modulus == 0)


def label(n,*items):
    print(f'AT-E{n:02d}',*items)


def main():
    homology = circle_bundle(5)
    pi2,pi1 = multiplication(5)
    assert homology == ('Z','Z/5','0','Z') and (pi2,pi1) == (0,'Z/5')
    print('Example',homology,'pi_2 rank',pi2,'pi_1',pi1)
    homology_ranks = [{0:1,2:1},{0:1,3:1}]
    pi2_ranks = [entry.get(2,0) for entry in homology_ranks]
    assert pi2_ranks == [1,0] and sum(pi2_ranks)==1
    label(1,pi2_ranks,sum(pi2_ranks),'Z')
    hopf_boundary = multiplication(1)
    pi3 = ('0','Z','Z','0')
    assert hopf_boundary == (0,'0')
    label(2,'boundary is an isomorphism',hopf_boundary,pi3)
    kernel_rank,cokernel = multiplication(3)
    assert kernel_rank == 0 and cokernel == 'Z/3'
    label(3,cokernel,kernel_rank,cokernel)
    degrees = (-1,2)
    homology_isos = [abs(d)==1 for d in degrees]
    assert homology_isos == [True,False]
    label(4,degrees,homology_isos)
    cell_dimensions = [0,1,3]
    rank_3 = cell_dimensions.count(3)
    element = (3+2)%4
    assert rank_3 == 1 and element == 1
    label(5,'Z/4',element)
    factors = [(2,'Z'),(1,'Z/5')]
    truncation = {n:g for n,g in factors if n<=2}
    assert truncation == {1:'Z/5',2:'Z'}
    label(6,sorted(truncation.items()),'product action is trivial')
    bidegrees = [(outgoing(4,1,r),incoming(4,1,r)) for r in (2,3)]
    assert bidegrees == [((2,2),(6,0)),((1,3),(7,-1))]
    label(7,bidegrees,'negative q in d3 source')
    b,a = (2,2),(1,0)
    source,target = (b[1],b[0]-b[1]),(a[1],a[0]-a[1])
    earliest = b[1]-a[1]
    assert earliest == 2 and outgoing(*source,earliest) == target
    kernel,cokernel = multiplication(4)
    assert kernel == 0 and cokernel == 'Z/4'
    label(8,earliest,source,target,cokernel,kernel)
    cyclic_max = max(cyclic_order(x,4) for x in range(4))
    product_max = max(lcm(cyclic_order(a,2),cyclic_order(b,2)) for a in range(2) for b in range(2))
    quotient_sizes = 4//2,4//2
    assert cyclic_max == 4 and product_max == 2 and quotient_sizes == (2,2)
    label(9,quotient_sizes,cyclic_max,product_max)
    outcomes = [circle_bundle(d)[1:] for d in (0,-3,3)]
    assert outcomes == [('Z','Z','Z'),('Z/3','0','Z'),('Z/3','0','Z')]
    label(10,outcomes)
    sphere_degree = 2
    ordinary = ['Z/3' if grade-sphere_degree==0 else '0' for grade in (0,2)]
    complex_k = 'Z' if (0-sphere_degree)%2==0 else '0'
    assert ordinary == ['0','Z/3'] and complex_k == 'Z'
    label(11,ordinary,complex_k)
    n,i = 3,4
    stable_max = 2*n-2
    surjective_max = stable_max+1
    margins = [2*(n+step)-2-(i+step) for step in range(6)]
    assert (stable_max,surjective_max) == (4,5) and margins == list(range(6))
    label(12,stable_max,surjective_max,margins)


if __name__ == '__main__':
    main()
