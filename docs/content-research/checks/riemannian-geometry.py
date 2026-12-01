from math import cos, exp, isclose, log, pi, sin, sinh, sqrt


def jacobi(curvature, t):
    if curvature > 0:
        scale = sqrt(curvature)
        return sin(scale*t)/scale
    if curvature < 0:
        scale = sqrt(-curvature)
        return sinh(scale*t)/scale
    return t


def index_integral(length, curvature):
    frequency = pi/length
    samples = 4096
    return sum(frequency**2*cos(frequency*(k+0.5)*length/samples)**2
               - curvature*sin(frequency*(k+0.5)*length/samples)**2
               for k in range(samples))*length/samples


def check(label, actual, expected):
    if isinstance(actual, tuple):
        assert len(actual) == len(expected)
        assert all(isclose(a,b,abs_tol=1e-10) for a,b in zip(actual,expected))
    elif isinstance(actual, float):
        assert isclose(actual,expected,abs_tol=1e-10), (label, actual, expected)
    else:
        assert actual == expected
    print(label, actual)


def main():
    sphere = 3
    first_zero = pi*sqrt(sphere**2)
    assert abs(jacobi(1/sphere**2, first_zero)) < 1e-10
    check('RI example field lengths and zero', (jacobi(1/sphere**2, pi/2),jacobi(1/sphere**2,3*pi/2),first_zero), (1.5,3,3*pi))
    check('RI-E01', log(exp(3))-log(1), 3)
    eps = 0.01
    bound = max(abs(1/n-1/m) for n in range(101,201) for m in range(101,201))
    assert bound < eps
    check('RI-E02 exit time from 1', 1/1, 1)
    x, y = 0.3, 1.8
    path = [x+(y-x)*k/10 for k in range(11)]
    assert all(0<t<2 for t in path)
    check('RI-E03 example segment length and time endpoints', (sum(abs(a-b) for a,b in zip(path,path[1:])),0-1,2-1), (1.5,-1,1))
    angle = pi/3
    check('RI-E04', (2*angle,2*(2*pi-angle)), (2*pi/3,10*pi/3))
    zero = -2/-3
    assert abs(2-3*zero) < 1e-10
    check('RI-E05', zero, 2/3)
    t = log(3)/2
    assert all(jacobi(-4,u)>0 for u in (t,2*t,3*t))
    check('RI-E06', 3*jacobi(-4,t), 2)
    j0, j2 = 0, 0
    check('RI-E07 affine coefficients', (j0,(j2-j0)/2), (0,0))
    check('RI-E08 midpoint quadrature', index_integral(2*pi,1), -3*pi/4)
    length = pi/sqrt(1/4)
    assert abs(index_integral(length, 1/4)) < 1e-10
    check('RI-E09 zero of index value', length, 2*pi)
    check('RI-E10', pi/sqrt(12/(4-1)), pi/2)
    flat, positive = jacobi(0,pi/8), jacobi(4,pi/8)
    assert flat>positive>0
    check('RI-E11', (flat,positive,pi/sqrt(4)), (pi/8,sqrt(2)/4,pi/2))
    scale = 9
    check('RI-E12 factors for length, curvature and time', (sqrt(scale),scale/scale**2,1/sqrt(scale)), (3,1/9,1/3))


if __name__ == '__main__':
    main()
