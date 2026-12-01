"""Recompute the original planar examples with integer and rational predicates."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import ulp
from random import Random


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}; got {got!r}")
    print(f"{label}: {got}")


def subtract(a, b):
    return a[0] - b[0], a[1] - b[1]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def orientation(a, b, c):
    return cross(subtract(b, a), subtract(c, a))


def hull(points):
    points = sorted(set(points))
    if len(points) <= 1:
        return points, len(points)

    def chain(ordered):
        stack = []
        operations = 0
        for p in ordered:
            while len(stack) >= 2 and orientation(*stack[-2:], p) <= 0:
                stack.pop()
                operations += 1
            stack.append(p)
            operations += 1
        return stack, operations

    lower, lo = chain(points)
    upper, hi = chain(reversed(points))
    return lower[:-1] + upper[:-1], lo + hi


def brute_hull_vertices(points):
    if len(points) <= 1:
        return set(points)
    vertices = set()
    for a, b in combinations(points, 2):
        side = [orientation(a, b, p) for p in points]
        if all(s >= 0 for s in side) or all(s <= 0 for s in side):
            along = [p for p, s in zip(points, side) if s == 0]
            if min(along) == min(a, b) and max(along) == max(a, b):
                vertices.update((a, b))
    return vertices


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def distance_sq(a, b):
    delta = subtract(a, b)
    return dot(delta, delta)


def halfplane(p, s):
    return tuple(2 * x for x in subtract(s, p)), dot(s, s) - dot(p, p)


def nearest(sites, query):
    distances = [distance_sq(point, query) for point in sites]
    return distances, [i for i, d in enumerate(distances) if d == min(distances)]


def relation(box, query):
    if any(a > d or c > b for (a, b), (c, d) in zip(box, query)):
        return "剪枝"
    if all(c <= a and b <= d for (a, b), (c, d) in zip(box, query)):
        return "整棵"
    return "继续"


def in_box(point, box):
    return all(lo <= v <= hi for v, (lo, hi) in zip(point, box))


def box_distance_sq(point, box):
    return sum((value - max(lo, min(value, hi))) ** 2 for value, (lo, hi) in zip(point, box))


def make_index(points, depth=0):
    box = tuple((min(values), max(values)) for values in zip(*points))
    if len(points) == 1:
        return box, points, ()
    points = sorted(points, key=lambda p: (p[depth % 2], p))
    center = len(points) // 2
    children = (make_index(points[:center], depth + 1),
                make_index(points[center:], depth + 1))
    return box, points, children


def range_report(tree, query):
    box, points, children = tree
    status = relation(box, query)
    if status == "剪枝":
        return []
    if status == "整棵":
        return points
    return [p for child in children for p in range_report(child, query)]


def nearest_report(index, query):
    best = float("inf")
    points = []

    def visit(node):
        nonlocal best, points
        box, payload, children = node
        if box_distance_sq(query, box) > best:
            return
        if children:
            for child in sorted(children, key=lambda c: box_distance_sq(query, c[0])):
                visit(child)
            return
        point, = payload
        distance = distance_sq(point, query)
        if distance < best:
            best, points = distance, [point]
        elif distance == best:
            points.append(point)

    visit(index)
    return set(points)


def main():
    sites = [(0, 0), (6, 0), (0, 4)]
    planes = [halfplane(sites[0], s) for s in sites[1:]]
    check("主例：半平面、顶点与查询", (planes, nearest(sites, (3, 2)), nearest(sites, (2, 1)),
          nearest(sites, (4, 2))), ([((12, 0), 36), ((0, 8), 16)], ([13, 13, 13], [0, 1, 2]),
          ([5, 17, 13], [0]), ([20, 8, 20], [1])))
    comparisons = 0
    for p, s in combinations(product(range(-1, 2), repeat=2), 2):
        normal, offset = halfplane(p, s)
        for q in product(range(-4, 5), repeat=2):
            assert (dot(normal, q) <= offset) == (distance_sq(p, q) <= distance_sq(s, q))
            comparisons += 1
    check("推导：平方距离与半平面比较的输入数", comparisons, 2916)

    a, b = (1, 2), (5, 3)
    ends = [(4, 5), (4, 2), (9, 4)]
    check("CG-E01：两个点序的转向", ([orientation(a, b, c) for c in ends],
          [orientation(b, a, c) for c in ends]), ([9, -3, 0], [-9, 3, 0]))
    a, b, c, d = (0, 1), (6, 4), (1, 4), (5, 0)
    v, w = subtract(b, a), subtract(d, c)
    parameter = Q(cross(subtract(c, a), w), cross(v, w))
    point = tuple(x + parameter * dx for x, dx in zip(a, v))
    check("CG-E02：两次成对转向和精确交点", ([orientation(a, b, c), orientation(a, b, d)],
          [orientation(c, d, a), orientation(c, d, b)], point), ([15, -21], [-16, 20], (Q(8, 3), Q(7, 3))))
    assert orientation(c, d, point) == 0 and 0 < parameter < 1
    shape = [(-2, 0), (0, -1), (3, 0), (2, 2), (0, 3), (0, 0), (0, -1)]
    vertices, _ = hull(shape)
    check("CG-E03：逆时针极点", vertices, [(-2, 0), (0, -1), (3, 0), (2, 2), (0, 3)])
    assert all(orientation(a, b, p) >= 0 for a, b in zip(vertices, vertices[1:] + vertices[:1]) for p in shape)
    vertices, _ = hull([(-3, -3), (-1, -1), (0, 0), (4, 4), (4, 4)])
    check("CG-E04：共线极点和两倍面积",
          (vertices, sum(cross(a, b) for a, b in zip(vertices, vertices[1:] + vertices[:1]))),
          ([(-3, -3), (4, 4)], 0))
    points = [(i, i % 19) for i in range(1024)]
    operations = hull(points)[1]
    check("CG-E05：粗上界、实际扫描受其约束", (4 * len(points), operations <= 4096), (4096, True))
    print(f"CG-E05：该 1024 点样例实际执行 {operations} 次栈操作")

    sites = [(-1, 0), (3, 0), (-1, 6)]
    check("CG-E06：半平面和三站等距",
          ([halfplane(sites[0], s) for s in sites[1:]], nearest(sites, (1, 3))),
          ([((8, 0), 8), ((0, 12), 36)], ([13, 13, 13], [0, 1, 2])))
    sites = [(-2, 0), (2, 0), (0, 1)]
    check("CG-E07：共享边上、端点和下侧查询", [nearest(sites, (0, y))[1] for y in (0, Q(-3, 2), -2)],
          [[2], [0, 1, 2], [0, 1]])
    square = [(0, 0), (2, 0), (2, 2), (0, 2)]
    radii = [distance_sq(p, (1, 1)) for p in square]
    check("CG-E08：平方半径、剖分候选数", (radii, sum(radii[i] == radii[j] for i, j in [(0, 2), (1, 3)])),
          ([2] * 4, 2))
    assert all(orientation(*triangle) != 0 for triangle in combinations(square, 3))
    query = ((0, 4), (-1, 2))
    boxes = [((-6, -1), (-3, 0)), ((1, 3), (0, 2)), ((3, 7), (1, 4))]
    points = [(3, 1), (5, 1), (4, 2), (7, 4)]
    check("CG-E09：盒策略和边界内点",
          ([relation(b, query) for b in boxes], [p for p in points if in_box(p, query)]),
          (["剪枝", "整棵", "继续"], [(3, 1), (4, 2)]))
    boxes = [((-3, -2), (-2, 1)), ((3, 5), (1, 2)), ((4, 5), (4, 7))]
    lower = [box_distance_sq((1, 3), b) for b in boxes]
    check("CG-E10：距离下界与剪枝", (lower, [d > 10 for d in lower]), ([13, 5, 10], [True, False, False]))
    sites = [(0, 0), (4, 0), (1, 3)]
    check("CG-E11：平方距离与最近站", [nearest(sites, q) for q in ((2, 0), (1, 2), (1, 0))],
          [([4, 4, 10], [0, 1]), ([5, 13, 1], [2]), ([1, 9, 9], [0])])
    t = 2 ** 53
    triangle = [(t, t), (t + 1, t), (t, t + 1)]
    rounded = [tuple(map(float, p)) for p in triangle]
    recentered = [tuple(map(float, subtract(p, triangle[0]))) for p in triangle]
    check("CG-E12：整数、先舍入、先平移、向上间距",
          (orientation(*triangle), orientation(*rounded), orientation(*recentered), ulp(float(t))),
          (1, 0, 1, 2))

    grid = list(product(range(3), repeat=2))
    checked = 0
    for size in range(1, len(grid) + 1):
        for points in combinations(grid, size):
            assert set(hull(points)[0]) == brute_hull_vertices(points)
            checked += 1
    check("项目：穷举支撑线核对非空格点子集数", checked, 511)

    rng = Random(51)
    coordinate_pool = list(product(range(-8, 9), repeat=2))
    cases = 0
    for _ in range(16):
        points = rng.sample(coordinate_pool, 30)
        index = make_index(points)
        for q in rng.sample(coordinate_pool, 8):
            window = ((q[0] - 2, q[0] + 2), (q[1] - 2, q[1] + 2))
            assert set(range_report(index, window)) == {p for p in points if in_box(p, window)}
            assert nearest_report(index, q) == {points[i] for i in nearest(points, q)[1]}
            cases += 1
    check("项目：范围与最近站查询的逐项对照数", cases, 128)


if __name__ == "__main__":
    main()
