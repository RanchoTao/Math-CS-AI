"""Check the projection, rasterization, shading, and sampling fixtures."""

from fractions import Fraction as F
from itertools import permutations, product
import json
from math import isqrt, sqrt
from pathlib import Path


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def matvec(rows, values):
    return tuple(dot(row, values) for row in rows)


def clip_coordinates(point):
    u, v, depth = point
    return (2 * u, 2 * v, depth - 1, depth)


def in_clip(clip):
    x, y, z, w = clip
    return w > 0 and -w <= x <= w and -w <= y <= w and 0 <= z <= w


def edge(a, b, p):
    dx, dy = b[0] - a[0], b[1] - a[1]
    return dx * (p[1] - a[1]) - dy * (p[0] - a[0])


def screen_weights(vertices, point):
    a, b, c = vertices
    area2 = edge(a, b, c)
    if area2 == 0:
        raise ValueError("collinear vertices")
    numerators = (edge(b, c, point), edge(c, a, point), edge(a, b, point))
    return tuple(F(value, area2) for value in numerators)


def owns_boundary(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    return dy > 0 or (dy == 0 and dx < 0)


def pixel_coverage(vertices, width, height, *, half_open=False):
    a, b, c = vertices
    orientation = edge(a, b, c)
    if orientation == 0:
        return set()
    if orientation < 0:
        b, c = c, b
    edges = [(a, b), (b, c), (c, a)]
    pixels = set()
    for i, j in product(range(width), range(height)):
        sample = (F(i) + F(1, 2), F(j) + F(1, 2))
        inside = True
        for start, end in edges:
            value = edge(start, end, sample)
            if value < 0 or (value == 0 and half_open and not owns_boundary(start, end)):
                inside = False
                break
        if inside:
            pixels.add((i, j))
    return pixels


def perspective_weights(beta, widths):
    if any(width <= 0 for width in widths):
        raise ValueError("this example requires strictly positive clip w")
    scaled = [b / w for b, w in zip(beta, widths)]
    return tuple(value / sum(scaled) for value in scaled)


def raster_scene(primitives, width, height, *, half_open=False):
    color = [["."] * width for _ in range(height)]
    depth = [[float("inf")] * width for _ in range(height)]
    for vertices, d, c in primitives:
        for i, j in pixel_coverage(vertices, width, height, half_open=half_open):
            if d < depth[j][i]:
                depth[j][i] = d
                color[j][i] = c
    return color, depth


def sphere_times(origin, direction, center, radius_squared):
    q = [o - c for o, c in zip(origin, center)]
    a, b = dot(direction, direction), 2 * dot(q, direction)
    c = dot(q, q) - radius_squared
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return ()
    return tuple(sorted(((-b - sqrt(discriminant)) / (2 * a),
                         (-b + sqrt(discriminant)) / (2 * a))))


def subpixel_brightness(side, edge_x):
    coords = [F(2 * i + 1, 2 * side) for i in range(side)]
    bright = sum(x >= edge_x for x, _ in product(coords, repeat=2))
    return bright, F(bright, side * side)


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/computer-graphics.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, item in enumerate(page["exercises"], 1):
        question, answer, check = item["description"].splitlines()
        assert question.startswith(f"CG-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()
    clip = [(0, 0, 0, 1), (2, 0, 1, 2), (0, 4, 3, 4)]
    widths = tuple(v[3] for v in clip)
    screen = [(F(x, w), F(y, w)) for x, y, _, w in clip]
    beta = screen_weights(screen, (F(1, 4), F(1, 4)))
    assert screen == [(0, 0), (1, 0), (0, 1)] and beta == (F(1, 2), F(1, 4), F(1, 4))
    assert sum(b / w for b, w in zip(beta, widths)) == F(11, 16)
    assert sum(b * a / w for b, a, w in zip(beta, (0, 2, 6), widths)) == F(5, 8)
    weights = perspective_weights(beta, widths)
    assert weights == (F(8, 11), F(2, 11), F(1, 11))
    assert dot(weights, (0, 2, 6)) == F(10, 11) and dot(beta, (0, 2, 6)) == 2
    reconstructed = tuple(dot(weights, col) for col in zip(*clip))
    assert reconstructed == (F(4, 11), F(4, 11), F(5, 11), F(16, 11))
    assert reconstructed[0] / reconstructed[3] == reconstructed[1] / reconstructed[3] == F(1, 4)
    print("lesson: screen weights 1/2,1/4,1/4; corrected 8/11,2/11,1/11; attribute 10/11")

    rotation = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    translation = ((1, 0, 2), (0, 1, -1), (0, 0, 1))
    point = (1, 3, 1)
    assert matvec(translation, matvec(rotation, point)) == (-1, 0, 1)
    assert matvec(rotation, matvec(translation, point)) == (-2, 3, 1)
    assert matvec(translation, matvec(rotation, (1, 0, 0))) == (0, 1, 0)
    print("CG-E01: rotation then translation (-1,0); reverse (-2,3); direction (0,1)")

    p, q, r = [clip_coordinates(x) for x in
               [(F(1, 2), F(-1, 4), 2), (1, 0, F(1, 2)), (0, 0, 0)]]
    assert p == (1, F(-1, 2), 1, 2) and q == (2, 0, F(-1, 2), F(1, 2))
    assert in_clip(p) and not in_clip(q) and not in_clip(r)
    ndc = tuple(F(value, p[3]) for value in p[:3])
    assert ndc == (F(1, 2), F(-1, 4), F(1, 2))
    assert ((ndc[0] + 1) * 4, (ndc[1] + 1) * 2) == (6, F(3, 2))
    print("CG-E02: P NDC (1/2,-1/4,1/2), viewport (6,3/2); Q and w=0 rejected")

    vertices = ((0, 0), (4, 0), (1, 3))
    assert edge(*vertices) == 12
    for point, expected in (
        ((F(3, 2), F(3, 2)), (F(1, 4), F(1, 4), F(1, 2))),
        ((3, 2), (F(-1, 4), F(7, 12), F(2, 3))),
    ):
        barycentric = screen_weights(vertices, point)
        assert barycentric == expected and sum(barycentric) == 1
        assert tuple(dot(barycentric, column) for column in zip(*vertices)) == point
    print("CG-E03: area doubled 12, P inside with weights 1/4,1/4,1/2, Q outside")

    large = ((0, 0), (3, 0), (0, 2))
    expected = {(0, 0), (1, 0), (0, 1)}
    assert all(pixel_coverage(order, 3, 3) == expected for order in permutations(large))
    assert not pixel_coverage(((0, 0), (1, 1), (2, 2)), 3, 3)
    print("CG-E04: coverage (0,0),(1,0),(0,1); every winding agrees; degenerate empty")

    first = ((0, 0), (2, 0), (2, 2))
    second = ((0, 0), (2, 2), (0, 2))
    assert pixel_coverage(first, 2, 2) & pixel_coverage(second, 2, 2) == {(0, 0), (1, 1)}
    masks = [pixel_coverage(t, 2, 2, half_open=True) for t in (first, second)]
    assert masks == [{(1, 0)}, {(0, 0), (0, 1), (1, 1)}]
    assert not masks[0] & masks[1] and len(masks[0] | masks[1]) == 4
    print("CG-E05: closed coverage has two duplicates; half-open assigns all four exactly once")

    beta2 = (F(1, 5), F(3, 10), F(1, 2))
    corrected = perspective_weights(beta2, (2, 3, 6))
    assert corrected == (F(6, 17), F(6, 17), F(5, 17))
    assert dot(corrected, (2, -1, 5)) == F(31, 17)
    assert perspective_weights(beta2, (3, 3, 3)) == beta2
    assert dot(beta2, (2, -1, 5)) == F(13, 5) and dot(corrected, (7, 7, 7)) == 7
    vertex = perspective_weights((F(0), F(1), F(0)), (2, 3, 6))
    assert vertex == (0, 1, 0) and dot(vertex, (2, -1, 5)) == -1
    print("CG-E06: corrected 31/17; equal widths 13/5; constants and vertices preserved")

    fragments = [(F(3, 5), "R"), (F(1, 4), "B"), (F(2, 5), "G")]
    for order in permutations(fragments):
        colors, depths = raster_scene([(large, d, c) for d, c in order], 1, 1)
        assert colors == [["B"]] and depths == [[F(1, 4)]]
    tied = [(large, F(1, 2), "R"), (large, F(1, 2), "B")]
    assert raster_scene(tied, 1, 1)[0] == [["R"]]
    assert raster_scene(tied[::-1], 1, 1)[0] == [["B"]]
    print("CG-E07: all six orders give blue at depth 1/4; tie keeps first")

    vertex_depths = tuple(F(z, w) for _, _, z, w in clip)
    assert vertex_depths == (0, F(1, 2), F(3, 4))
    assert dot(beta, vertex_depths) == reconstructed[2] / reconstructed[3] == F(5, 16)
    assert dot(weights, vertex_depths) == F(7, 44)
    print("CG-E08: correct depth 5/16; double-corrected depth 7/44 is wrong")

    normal, light = (0, 0, 1), (0, 3, 4)
    size = isqrt(dot(light, light))
    assert size * size == dot(light, light) == 25
    cosine = F(dot(normal, light), size)
    assert cosine == F(4, 5)
    assert tuple(albedo * cosine for albedo in (F(4, 5), F(1, 2), F(1, 5))) == (
        F(16, 25), F(2, 5), F(4, 25))
    assert max(0, F(dot(normal, (0, 0, -3)), 3)) == 0
    print("CG-E09: cosine 4/5 gives (16/25,2/5,4/25); backlighting 0")

    origin, direction = (0, 0, 0), (0, 0, 1)
    roots = sphere_times(origin, direction, (1, 0, 5), 5)
    assert roots == (3, 7) and tuple(o + roots[0] * d for o, d in zip(origin, direction)) == (0, 0, 3)
    behind = sphere_times(origin, direction, (0, 0, -4), 1)
    assert behind == (-5, -3) and all(root < 0 for root in behind)
    print("CG-E10: roots 3,7, nearest point (0,0,3); behind roots -5,-3 rejected")

    sampling = [subpixel_brightness(side, F(3, 5)) for side in (1, 2, 3, 4, 10)]
    assert sampling == [(0, 0), (2, F(1, 2)), (3, F(1, 3)), (8, F(1, 2)), (40, F(2, 5))]
    assert [abs(frac - F(2, 5)) for _, frac in sampling] == [F(2, 5), F(1, 10), F(1, 15), F(1, 10), 0]
    print("CG-E11: brightness 0,1/2,1/3,1/2,2/5; errors are not monotone")

    small = ((0, 0), (2, 0), (0, 1))
    scene = [(large, F(3, 5), "R"), (small, F(1, 4), "B")]
    image, depths = raster_scene(scene, 3, 2)
    assert image == [list("BR."), list("R..")]
    assert depths[0][0] == F(1, 4) and depths[0][1] == depths[1][0] == F(3, 5)
    assert raster_scene(scene[::-1], 3, 2) == (image, depths)
    print("CG-E12: output bottom-to-top BR./R..; reversed draw order unchanged")

    scene = [(first, F(1, 2), "R"), (second, F(1, 2), "B")]
    image, depths = raster_scene(scene, 2, 2, half_open=True)
    assert image == [list("BR"), list("BB")]
    assert all(d == F(1, 2) for row in depths for d in row)
    reverse_winding = [(vertices[::-1], d, c) for vertices, d, c in scene[::-1]]
    assert raster_scene(reverse_winding, 2, 2, half_open=True) == (image, depths)
    print("project: shared-edge output BR/BB, no holes, draw and winding reversals agree")


if __name__ == "__main__":
    main()
