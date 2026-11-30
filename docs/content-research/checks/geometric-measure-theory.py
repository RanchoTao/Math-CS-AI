"""Recompute lengths, areas, slicing and current examples (requires SymPy)."""
from collections import Counter
from sympy import Matrix, Rational, S, diff, integrate, pi, simplify, sqrt, symbols


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def main():
    offset = Matrix([3,4])
    unit = offset/offset.norm()
    check('主例 轴投影、线段长度、最优投影', (*offset,offset.norm(),unit.dot(offset)), (3,4,5,5))
    length, step = 3-(-2),Rational(1,2)
    check('GM-E01 段数、覆盖总长', (length/step,length/step*step), (10,5))
    sx = sy = 3
    check('GM-E02 二维伸缩因子', Matrix.diag(sx,sy).det(), 9)
    n = symbols('N',positive=True,integer=True)
    covering = simplify(n*pi*(Rational(6,2)/n)**2)
    check('GM-E03 覆盖和极限', (covering,covering.limit(n,S.Infinity)), (9*pi/n,0))
    lengths = [Rational(6,k) for k in (2,16,128)]
    check('GM-E04 两个示例指数的单调性',
          tuple(all(a<b for a,b in zip(vals,vals[1:]))
                for vals in ([6*sqrt(x) for x in lengths],[6/sqrt(x) for x in lengths])),
          (False,True))
    x,y = symbols('x y',real=True)
    f = Matrix([2*x,y,2*x])
    j = f.jacobian([x,y])
    gram = j.T*j
    jac = sqrt(gram.det())
    check('GM-E05 Gram、面积因子和总面积',
          (gram,jac,integrate(jac,(x,0,3),(y,0,1))), (Matrix.diag(8,1),2*sqrt(2),6*sqrt(2)))
    t = symbols('t',real=True)
    fold = abs(t)
    neg, pos = [integrate(abs(v),(t,a,b)) for v,a,b in (
        (diff(-t,t),-2,0),(diff(t,t),0,2)
    )]
    images = {fold.subs(t,i) for i in (-Rational(1),Rational(1))}
    check('GM-E06 参数长度、像长和同像测试', (neg+pos,fold.subs(t,2),len(images)), (4,2,1))
    jac_f = sqrt(Matrix([[1,0]]).dot(Matrix([[1,0]])))
    sliced = integrate(3-x,(x,0,3))
    full = integrate(1,(y,0,3-x),(x,0,3))
    check('GM-E07 余面积核验', (jac_f,sliced,full), (1,Rational(9,2),Rational(9,2)))
    segments = [(Matrix([0,0]),Matrix([2,0])),(Matrix([0,1]),Matrix([2,1]))]
    vectors = [b-a for a,b in segments]
    check('GM-E08 长度和单位切向', (sum(v.norm() for v in vectors),[tuple(v/v.norm()) for v in vectors]),
          (4,[(1,0),(1,0)]))
    ends = Counter()
    intervals = [(0,2),(2,5)]
    for a,b in intervals:
        ends[a] -= 1
        ends[b] += 1
    check('GM-E09 边界非零项、测试值、质量',
          ({x:c for x,c in ends.items() if c},sum(c*x*x for x,c in ends.items()),sum(b-a for a,b in intervals)),
          ({0:-1,5:1},25,5))
    eps = symbols('epsilon',positive=True)
    v = integrate(0-eps,(x,0,3))
    check('GM-E10 弱积分极限、代入值及总质量', (v.limit(eps,0),v.subs(eps,Rational(1,4)),abs(3)+abs(-3)),
          (0,Rational(-3,4),6))
    speed = sqrt(1+eps**2*(1-2*x)**2)
    derivatives = [integrate(diff(speed,eps,k).subs(eps,0),(x,0,1)) for k in (1,2)]
    check('GM-E11 一阶、二阶变化', derivatives, [0,Rational(1,3)])
    direction = Matrix([Rational(3,5),Rational(4,5)])
    segment = Matrix([6,8])
    check('GM-E12 线性测试的范数、质量下界和达到的长度',
          (direction.norm(),direction.dot(segment),segment.norm()), (1,10,10))


if __name__ == '__main__':
    main()
