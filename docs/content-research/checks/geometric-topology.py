"""Check the original Euler, slope, gluing and group examples (requires SymPy)."""
from math import gcd
from sympy import Matrix, ZZ, diag, hessian, symbols
from sympy.matrices.normalforms import smith_normal_form


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def h1_signature(relations):
    """Return (free rank, nontrivial finite invariant factors)."""
    snf = smith_normal_form(relations, domain=ZZ)
    d = [abs(snf[i,i]) for i in range(min(snf.shape))]
    return relations.rows-sum(x != 0 for x in d), tuple(x for x in d if x > 1)


def compose(a,b):
    return tuple(a[i] for i in b)


def main():
    gluing = Matrix([[7,2],[3,1]])
    relation = Matrix([[7,2],[0,-1]])
    check('主例 粘合矩阵行列式、H1 的自由秩与扭元阶', (gluing.det(),h1_signature(relation)), (1,(0,(7,))))
    x,y,z = symbols('x y z')
    h = hessian(-2*x*x+3*y*y-z*z,(x,y,z))
    check('TO-E01 Hessian 和指标', (h,sum(v < 0 for v in map(int,h.eigenvals()))), (diag(-4,6,-2),2))
    n,i = 3,2
    check('TO-E02 附着区和新边界各因子的维数', ((i-1,n-i),(i,n-i-1)), ((1,1),(2,0)))
    handles = [1,4,1]
    chi = sum((-1)**i*c for i,c in enumerate(handles))
    check('TO-E03 Euler 与属数', (chi,(2-chi)//2), (-2,2))
    handles = 3
    check('TO-E04 图第一 Betti 数与边界 Euler', (handles-1+1,2-2*handles), (3,-4))
    check('TO-E05 连通和的 H1 签名', h1_signature(Matrix([[5],[0]])), (1,(5,)))
    cycle = {i:{(i+1)%5,(i-1)%5} for i in range(5)}
    del cycle[0]
    reachable = {1}
    for _ in range(len(cycle)):
        reachable |= {v for u in reachable for v in cycle[u] if v in cycle}
    check('TO-E06 环因子删一点后的有限模型连通示意', (sorted(reachable),len(cycle)), ([1,2,3,4],4))
    signs = (1,1,-1,1,-1)
    check('TO-E07 有向链结数及反向', (sum(signs),sum(-x for x in signs)), (1,-1))
    a,b = (1,0,2),(0,2,1)
    lhs,rhs = compose(a,compose(b,a)),compose(b,compose(a,b))
    elements = {(0,1,2)}
    for _ in range(6):
        elements |= {compose(g,s) for g in elements for s in (a,b)}
    check('TO-E08 交换化和非交换商',
          (h1_signature(Matrix([[1],[-1]])),lhs,rhs,len(elements),compose(a,b) != compose(b,a)),
          ((1,()),(2,1,0),(2,1,0),6,True))
    check('TO-E09 非本原的公因数与合法补列', (gcd(6,4),Matrix([[5,2],[2,1]]).det()), (2,1))
    check('TO-E10 两个 H1 签名', tuple(h1_signature(Matrix([[p,0],[0,-1]])) for p in (0,1)),
          ((1,()),(0,())))
    twist = Matrix([[1,0],[2,1]])
    check('TO-E11 扭转后斜率、行列式与 λ 是否固定',
          (tuple(twist*Matrix([7,3])),twist.det(),tuple(twist*Matrix([0,1]))), ((7,17),1,(0,1)))
    maps = (Matrix([[1,0],[0,1]]),Matrix([[0,-1],[1,0]]))
    relations = [Matrix([[m[1,0],m[1,1]],[0,-1]]) for m in maps]
    check('TO-E12 A、B 两块粘合的 H1 签名', tuple(map(h1_signature,relations)), ((1,()),(0,())))


if __name__ == '__main__':
    main()
