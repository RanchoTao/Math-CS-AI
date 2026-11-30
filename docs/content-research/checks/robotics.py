"""Check planar arm kinematics, estimation, and grid planning examples."""
from cmath import sqrt as csqrt
from collections import deque
from fractions import Fraction as F
from heapq import heappop, heappush
from math import acos, atan2, cos, isclose, pi, sin, sqrt


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def subtract(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def apply(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def det(matrix):
    (a, b), (c, d) = matrix
    return a*d-b*c


def solve2(matrix, target):
    (a, b), (c, d) = matrix
    x, y = target
    return F(d*x-b*y)/det(matrix), F(a*y-c*x)/det(matrix)


def close(a, b):
    return len(a) == len(b) and all(isclose(x, y, abs_tol=1e-8) for x, y in zip(a, b))


def position(q):
    a, b = q
    return add((2*cos(a), 2*sin(a)), (cos(a+b), sin(a+b)))


def jacobian(q):
    a, b = q
    return ((-2*sin(a)-sin(a+b), -sin(a+b)), (2*cos(a)+cos(a+b), cos(a+b)))


def label(num, *items):
    print(f'RO-E{num:02d}', *items)


def main():
    q, qdot = (0, pi/2), (0.5, -0.5)
    p, j = position(q), jacobian(q)
    velocity = apply(j, qdot)
    assert close(p, (2, 1)) and isclose(det(j), 2) and close(velocity, (0, 1))
    h = 1e-5
    finite_diff = tuple(x/(2*h) for x in subtract(position(add(q, (h/2, -h/2))),
                                                   position(subtract(q, (h/2, -h/2)))))
    assert close(velocity, finite_diff)
    for a in (0, 0.3, pi/2, -pi/2, pi):
        assert isclose(det(jacobian((0.4, a))), 2*sin(a), abs_tol=1e-8)
    print('Example', p, j, det(j), velocity)

    rotate = ((0, -1), (1, 0))
    machine_offset, world_offset = (2, -1), (3, 1)
    origin = add(apply(rotate, machine_offset), world_offset)
    point = add(apply(rotate, add(machine_offset, (1, 2))), world_offset)
    assert (origin, point) == ((4, 3), (2, 4)) and point == add(apply(rotate, (1, 2)), origin)
    label(1, origin, point)

    def inverse(p):
        x, y = p
        cosine = (x*x+y*y-5)/4
        if not -1 <= cosine <= 1:
            return []
        return [(atan2(y, x)-atan2(sin(b), 2+cos(b)), b) for b in (acos(cosine), -acos(cosine))]

    roots = inverse((2, 1))
    assert len(roots) == 2 and close(roots[0], (0, pi/2))
    assert round(roots[1][0], 6) == 0.927295 and isclose(roots[1][1], -pi/2)
    assert all(close(position(q), (2, 1)) for q in roots) and not inverse((4, 0))
    label(2, roots, 'target (4, 0) unreachable')

    j = tuple(tuple(int(x) for x in row) for row in jacobian((0, 0)))
    row = j[1]
    shortest = tuple(F(2*x, dot(row, row)) for x in row)
    assert j == ((0, 0), (3, 1)) and det(j) == 0 and row != (0, 0)
    assert shortest == (F(3, 5), F(1, 5)) and apply(j, shortest) == (0, 2)
    assert dot(shortest, (1, -3)) == 0
    label(3, j, shortest, apply(j, shortest))

    cols = list(zip(*j))
    normal = tuple(tuple(dot(a, b)+int(i == k) for k, b in enumerate(cols)) for i, a in enumerate(cols))
    v = (1, 2)
    rhs = tuple(dot(c, v) for c in cols)
    dq = solve2(normal, rhs)
    actual = apply(j, dq)
    residual = subtract(v, actual)
    assert normal == ((10, 3), (3, 2)) and rhs == (6, 2) and apply(normal, dq) == rhs
    assert dq == (F(6, 11), F(2, 11)) and actual == (0, F(20, 11)) and residual == (1, F(2, 11))
    label(4, dq, actual, residual)

    torque = 2*F(3, 2)+3*2+4
    acceleration = F(8-3*2-4, 2)
    assert (torque, acceleration) == (13, -1)
    label(5, torque, acceleration)

    kp, kd, mass = 8, 4, 2
    roots = [(-kd+sign*csqrt(kd*kd-4*mass*kp))/(2*mass) for sign in (-1, 1)]
    assert all(abs(mass*z*z+kd*z+kp) < 1e-10 and z.real == -1 for z in roots)
    assert all(isclose(abs(z.imag), sqrt(3)) for z in roots)
    torque = 4+kp*(1-F(1, 2))-kd*F(1, 4)
    assert torque == 7 and (torque-4)/2 == F(3, 2)
    label(6, roots, torque, (torque-4)/2)

    r, gap, dt = F(1, 10), F(2, 5), F(1, 5)
    left, right = r*4, r*6
    v, spin = (left+right)/2, (right-left)/gap
    theta = pi/2
    next_state = 1+float(dt*v)*cos(theta), -1+float(dt*v)*sin(theta), theta+float(dt*spin)
    assert (left, right, v, spin) == (F(2, 5), F(3, 5), F(1, 2), F(1, 2))
    assert close(next_state, (1, -0.9, pi/2+0.1))
    label(7, (left, right), (v, spin), next_state)

    prior_mean, prior_var, z, measurement_var = 5, 4, 3, 1
    precision = F(1, prior_var)+F(1, measurement_var)
    variance = 1/precision
    mean = variance*(F(prior_mean, prior_var)+F(z, measurement_var))
    gain = F(prior_var, prior_var+measurement_var)
    assert (mean, variance, gain) == (F(17, 5), F(4, 5), F(4, 5))
    assert mean == prior_mean+gain*(z-prior_mean)
    label(8, gain, mean, variance)

    def differences(x0, x1, m):
        return x1-x0, m-x0, m-x1

    solutions = [(anchor, anchor+2, anchor+5) for anchor in (-5, 0, 1, 2)]
    assert solutions[2] == (1, 3, 6)
    assert all(differences(*state) == (2, 5, 3) for state in solutions)
    label(9, solutions, 'unique with one anchor')

    start, end, blocked = (0, 0), (3, 2), {(1, 0), (1, 1)}

    def neighbors(point):
        for delta in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            x, y = neighbor = add(point, delta)
            if 0 <= x < 4 and 0 <= y < 3 and neighbor not in blocked:
                yield neighbor

    def heuristic(point):
        return sum(abs(x-y) for x, y in zip(point, end))

    def search():
        frontier = [(heuristic(start), 0, start, (start,))]
        best = {}
        while frontier:
            _, cost, node, path = heappop(frontier)
            if node in best and best[node] <= cost:
                continue
            best[node] = cost
            if node == end:
                return path
            for nxt in neighbors(node):
                heappush(frontier, (cost+1+heuristic(nxt), cost+1, nxt, path+(nxt,)))
        raise AssertionError('goal is unreachable')

    path = search()
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        point, distance = queue.popleft()
        if point == end:
            break
        for neighbor in neighbors(point):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance+1))
    assert path == ((0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (3, 2))
    assert all(b in neighbors(a) for a, b in zip(path, path[1:])) and len(path)-1 == distance == 5
    label(10, path, distance)

    for t, vmax, amax in [(4, F(3, 4), F(3, 4)), (2, F(3, 2), 3)]:
        speeds = [F(12,t)*u*(1-u) for u in (0, F(1, 2), 1)]
        accs = [F(12-24*u, t*t) for u in (0, F(1, 2), 1)]
        assert speeds == [0, vmax, 0] and accs == [amax, 0, -amax]
        label(11, t, max(speeds), max(map(abs, accs)), 'terminal accelerations', accs[0], accs[-1])

    errors = [('0.03', '0.04'), ('0.05', '0.12')]
    mse = [sum(F(e)**2 for e in row)/2 for row in errors]
    rms = [sqrt(x) for x in mse]
    assert mse == [F(1, 800), F(169, 20000)] and [round(x, 5) for x in rms] == [0.03536, 0.09192]
    label(12, mse, rms)


if __name__ == '__main__':
    main()
