"""Recompute the values in elementary-geometry using integer arithmetic."""

from fractions import Fraction
from itertools import combinations
from math import isqrt


def squared_distance(first, second):
    return sum((b - a) ** 2 for a, b in zip(first, second, strict=True))


def polygon_area(points):
    """Return exact unsigned area from the ordered vertices."""
    return Fraction(
        abs(sum(
            x * next_y - y * next_x
            for (x, y), (next_x, next_y) in zip(points, points[1:] + points[:1], strict=True)
        )),
        2,
    )


def perimeter_squared_parts(points):
    return [
        squared_distance(first, second)
        for first, second in zip(points, points[1:] + points[:1], strict=True)
    ]


def triangle_possible(*lengths):
    short, middle, long = sorted(lengths)
    return short > 0 and short + middle > long


def right_triangle(*lengths):
    short, middle, long = sorted(lengths)
    return triangle_possible(*lengths) and short**2 + middle**2 == long**2


legs = (5, 8)
a, b = legs
outer_side = a + b
inner_vertices = [(a, 0), (outer_side, a), (b, outer_side), (0, b)]
empty_rearranged = polygon_area(inner_vertices)
empty_rectangular = a**2 + b**2
assert empty_rearranged == empty_rectangular == 89
assert perimeter_squared_parts(inner_vertices) == [89] * 4
directions = [
    (x1 - x0, y1 - y0)
    for (x0, y0), (x1, y1) in zip(inner_vertices, inner_vertices[1:] + inner_vertices[:1], strict=True)
]
assert all(
    dx * next_dx + dy * next_dy == 0
    for (dx, dy), (next_dx, next_dy) in zip(directions, directions[1:] + directions[:1], strict=True)
)
copies = 4 * polygon_area([(0, 0), (a, 0), (0, b)])
assert empty_rearranged + copies == outer_side**2 == 169
print(f"推导抽查 a={a}, b={b}：四片面积 {copies}，两排法剩余面积均为 {empty_rearranged}")

start, finish, midpoint = (-3, 2), (5, 8), (1, 5)
distance_sq = squared_distance(start, finish)
axis_path = sum(abs(x - y) for x, y in zip(start, finish, strict=True))
assert distance_sq == 100 and isqrt(distance_sq) == 10 and axis_path == 14
assert squared_distance(start, midpoint) == squared_distance(midpoint, finish) == 25
assert all(2 * m == x + y for m, x, y in zip(midpoint, start, finish, strict=True))
print(f"例子：距离平方 {distance_sq}，距离 {isqrt(distance_sq)}，横竖路程 {axis_path}，两段中点核对 5 + 5")

opposite = 127
adjacent = 180 - opposite
assert (adjacent, 180 - adjacent, adjacent) == (53, 127, 53)
assert 2 * (opposite + adjacent) == 360
print(f"EG-E01：依次 127°, {adjacent}°, {180-adjacent}°, {adjacent}°；绕点合 360°")

base_angles = (48, 67)
inside = 180 - sum(base_angles)
assert inside == 65 and 180 - inside == sum(base_angles) == 115
print(f"EG-E02：∠BAC = {inside}°，∠DAC = {180-inside}°")

valid = [length for length in range(1, 7 + 11 + 1) if triangle_possible(7, 11, length)]
assert valid == list(range(5, 18)) and len(valid) == 13
assert not triangle_possible(7, 11, 4) and not triangle_possible(7, 11, 18)
print(f"EG-E03：允许 {valid[0]}–{valid[-1]} cm 共 {len(valid)} 个，端点 4 和 18 退化")

correspondence = dict(zip("ABC", "DEF", strict=True))
measured = {"AB": 7, "BC": 9, "DE": 7, "EF": 9}
included = set("AB") & set("BC")
matching = {"".join(correspondence[p] for p in side): length for side, length in measured.items() if side in {"AB", "BC"}}
assert matching == {"DE": 7, "EF": 9}
assert included == {"B"} and {correspondence[p] for p in included} == {"E"}
assert "".join(correspondence[p] for p in "AC") == "DF"
print("EG-E04：SAS 条件 AB=DE=7、BC=EF=9、夹角 B↔E=61°，推出 AC↔DF；A、D 都不在已知边的交点")

scale = Fraction(6, 4)
scaled_length = 7 * scale
scaled_perimeter = 2 * (6 + scaled_length)
scaled_area = 6 * scaled_length
assert (scale, scaled_length, scaled_perimeter, scaled_area) == (Fraction(3, 2), Fraction(21, 2), 33, 63)
assert scaled_area / 28 == scale**2 == Fraction(9, 4)
assert scaled_perimeter / 22 == scale
print(f"EG-E05：缩放 {scale}，边长 {scaled_length}，周长 {scaled_perimeter}，面积 {scaled_area}，面积比例 {scaled_area/28}")

short_height, short_shadow, tall_shadow = map(Fraction, ("1.2", "1.8", "6.3"))
height = tall_shadow * short_height / short_shadow
assert tall_shadow / short_shadow == Fraction(7, 2)
assert height == Fraction(21, 5) and height / tall_shadow == Fraction(2, 3)
print(f"EG-E06：影长比例 {tall_shadow/short_shadow}，旗杆高 {height} m，共同高影比 {height/tall_shadow}")

square = squared_distance((0, 0), (9, 40))
assert square == 1681 and isqrt(square) == 41
assert right_triangle(9, 40, 41) and not right_triangle(9, 40, 42)
assert triangle_possible(9, 40, 42) and 42**2 == 1764
print(f"EG-E07：第一根长 {isqrt(square)} cm；第二组 1681 ≠ 1764")

lot_vertices = [(0, 0), (14, 0), (14, 5), (9, 5), (9, 9), (0, 9)]
lot_area = polygon_area(lot_vertices)
edges = [isqrt(n) for n in perimeter_squared_parts(lot_vertices)]
assert lot_area == 106 and edges == [14, 5, 5, 4, 9, 9] and sum(edges) == 46
print(f"EG-E08：鞋带公式验得面积 {lot_area} m²，六边 {edges} m 合计 {sum(edges)} m")

outer_radius, inner_radius = 7, 4
area_coefficient = outer_radius**2 - inner_radius**2
perimeter_coefficient = 2 * outer_radius + 2 * inner_radius
assert (area_coefficient, perimeter_coefficient) == (33, 22)
print(f"EG-E09：面积 {area_coefficient}π dm²，边界长 {perimeter_coefficient}π dm")

first, second, third, fourth = (-2, 1), (4, 5), (7, 7), (4, -3)
ab = tuple(y - x for x, y in zip(first, second, strict=True))
bc = tuple(y - x for x, y in zip(second, third, strict=True))
ab_slope = Fraction(ab[1], ab[0])
assert squared_distance(first, second) == 4 * 13 and ab_slope == Fraction(2, 3)
assert tuple(2 * x for x in bc) == ab and polygon_area([first, second, third]) == 0
assert second[0] == fourth[0] and second[1] != fourth[1]
print(f"EG-E10：AB² = {squared_distance(first, second)}，斜率 {ab_slope}，BC 同向，BD 横增量为零")

base_sides = (6, 8, isqrt(6**2 + 8**2))
base_area = polygon_area([(0, 0), (6, 0), (0, 8)])
side_length = 11
faces = [base_area] * 2 + [side_length * width for width in base_sides]
volume = sum((base_area for _ in range(side_length)), start=Fraction(0))
assert base_sides == (6, 8, 10) and base_area == 24
assert sum(faces) == 312 and volume == 264
print(f"EG-E11：底面积 {base_area} cm²，面面积 {faces} cm²，表面积 {sum(faces)} cm²，体积 {volume} cm³")

sides = (5, 12, 10)
corners = [(x, y, z) for x in (0, sides[0]) for y in (0, sides[1]) for z in (0, sides[2])]
longest_sq = max(squared_distance(first, second) for first, second in combinations(corners, 2))
assert longest_sq == 269 and isqrt(5**2 + 12**2) == 13 and 16**2 < longest_sq < 17**2
print(f"EG-E12：底面对角 13 cm，八顶点两两距离平方最大为 {longest_sq}，16 cm 能容纳，17 cm 不能")

assert 3 * 3 == 9
assert tuple(2 * n for n in legs) != legs
print("误区反例：边长三倍使一个方格变成九格；两倍缩放改变边长")
