"""Exact coordinate, exterior algebra, and volume checks (requires SymPy)."""
from sympy import I, Matrix, Rational, diff, exp, integrate, log, pi, simplify, symbols


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def abs_sq(z):
    return simplify(z * z.conjugate())


def wedge(a, b):
    factors = a + b
    if len(factors) != len(set(factors)):
        return 0
    return (-1)**sum(i > j for k, i in enumerate(factors) for j in factors[k+1:])


def main():
    z, zbar = symbols('z zbar')
    r = symbols('r', nonnegative=True)
    hess = simplify(diff(log(1 + z*zbar), z, zbar))
    density = simplify(2*r*hess.subs({z: r, zbar: r}))
    point = 1 + I
    check('主例 复 Hessian 和圆盘归一化面积',
          (simplify(hess.subs({z: point, zbar: point.conjugate()})), integrate(density, (r, 0, 3))),
          (Rational(1, 9), Rational(9, 10)))

    a, b = (1+I)/2, simplify(2/(1+I))
    check('CG-E01 两图坐标与乘积', (a, b, simplify(a*b)), ((1+I)/2, 1-I, 1))
    p, q = symbols('z1 z2')
    f = Matrix([p+q**2, q])
    jac = f.jacobian([p,q]).subs({p: 2, q: I})
    inverse_values = Matrix([f[0]-f[1]**2, f[1]])
    check('CG-E02 Jacobian、行列式、逆复合', (jac, jac.det(), inverse_values),
          (Matrix([[1,2*I],[0,1]]), 1, Matrix([p,q])))
    c = Matrix([[1, I], [1, -I]]).det()
    check('CG-E03 外积系数与实二形式', (c, I*c/2), (-2*I, 1))
    pbar, qbar = symbols('z1bar z2bar')
    f = p**2*qbar + pbar*q**2
    check('CG-E04 Dolbeault 的两系数', tuple(diff(f, s).subs({p: 1+I, q: 2}).expand() for s in (pbar, qbar)),
          (4, 2*I))
    coeff = diff(qbar, qbar)*wedge((1,), (0,))
    check('CG-E05 二形式系数和再次求导', (coeff, tuple(diff(coeff, t) for t in (pbar, qbar))), (-1, (0,0)))
    primitive = p*qbar
    check('CG-E06 原函数的两个 Dolbeault 系数', tuple(diff(primitive, t) for t in (pbar, qbar)), (0,p))
    x, y = symbols('x y', real=True)
    g = 1+x*x+y*y
    check('CG-E07 正定矩阵的两系数与 dω 在 z1=1',
          (1, g.subs({x: 1,y: 0}), diff(g, x).subs(x,1)*wedge((0,),(2,3)), diff(g,y).subs(y,0)),
          (1,2,2,0))
    w = Rational(1,2)
    hw = hess.subs({z:w, zbar:w})
    derivative = diff(1/z,z).subs(z,2)
    check('CG-E08 两图和拉回的形式系数', (hw, derivative, hw*abs_sq(derivative)),
          (Rational(16,25), Rational(-1,4), Rational(1,25)))
    check('CG-E09 环域面积', integrate(density, (r,1,2)), Rational(3,10))
    coeffs = { (0,1): 2, (2,3): 3 }
    omega_squared = sum(a*b*wedge(i,j) for i,a in coeffs.items() for j,b in coeffs.items())
    check('CG-E10 复环面体积', Rational(omega_squared,2), 6)
    e_z = Matrix([1, point])
    w = simplify(1/point)
    e_w = Matrix([w,1])
    assert simplify(e_w-w*e_z) == Matrix([0,0])
    hz, hw = [simplify((v.conjugate().T*v)[0]) for v in (e_z,e_w)]
    check('CG-E11 平方范数与转换比', (hz,hw,hw/hz), (3,Rational(3,2),Rational(1,2)))
    periodic_primitive = exp(2*pi*I*x)
    example_stokes = simplify(integrate(diff(periodic_primitive,x), (x,0,1)))
    check('CG-E12 周期原函数的边界项示意与正体积', (example_stokes, omega_squared > 0), (0,True))
    print('CG-E12 的一般非零类由文本中 Stokes 论证给出。')


if __name__ == '__main__':
    main()
