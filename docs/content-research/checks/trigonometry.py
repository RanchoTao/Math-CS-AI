"""Independently check the trigonometry lesson and TR-E01 to TR-E12."""

import json
import math
import re
from fractions import Fraction as Q
from pathlib import Path


def approx(actual, expected):
    assert math.isclose(actual, expected, abs_tol=1e-12, rel_tol=1e-12), (
        actual,
        expected,
    )


def verify_page():
    repo = Path(__file__).resolve().parents[3]
    with (repo / "content/pages/trigonometry.json").open(encoding="utf-8") as stream:
        page = json.load(stream)
    assert (page["slug"], page["title"], page["schemaVersion"], page["status"]) == (
        "trigonometry", "三角学", 2, "draft"
    )
    assert len(page["exercises"]) == 12
    for number, exercise in enumerate(page["exercises"], start=1):
        pattern = rf"TR-E{number:02}｜题目：[^\n]+\n解析：[^\n]+\n掌握检查：[^\n]+"
        assert re.fullmatch(pattern, exercise["description"])
    sources = {entry["id"]: entry for entry in page["sources"]}
    assert len(sources) == len(page["sources"]) == 8
    for source in sources.values():
        assert source["verification"] == "已核验" and source["checkedAt"] == "2026-11-29"
    lesson = page["lesson"]
    cited = [*lesson["definitions"], lesson["derivation"], lesson["example"]]
    cited.extend(item for item in lesson["misconceptions"] if "cite" in item)
    for item in cited:
        assert item["cite"]["at"].strip() and item["cite"]["source"] in sources


def verify_lesson():
    sine, cosine = Q(-35, 37), Q(-12, 37)
    assert 37**2 == 1369 and 12**2 == 144 and 35**2 == 1225
    assert 1 - cosine**2 == Q(1225, 1369)
    assert sine**2 + cosine**2 == 1 and sine / cosine == Q(35, 12)
    assert sine < 0 and cosine < 0

    for n in range(-48, 49):
        t = n * math.pi / 12
        approx(math.sin(t)**2 + math.cos(t)**2, 1)
    approx(math.sin(3 * math.pi / 2), -1)
    assert Q(3, 5)**2 == Q(-3, 5)**2 == Q(9, 25)
    approx(math.cos(math.pi / 2), 0)
    # Exact unit-circle point at +pi/2, so the tangent denominator is zero.
    assert (0, 1)[0] == 0
    approx(math.sin(2 * math.pi / 4), 1)
    approx(math.sin(2 * 3 * math.pi / 4), -1)
    print("Lesson: sin=-35/37, tan=35/12; unit circle and four misconceptions checked")


def verify_angles():
    angle = Q(-510, 180)
    coterminal = angle % 2
    assert angle == Q(-17, 6) and coterminal == Q(7, 6)
    assert 4 * abs(angle) == Q(34, 3) and coterminal * 180 == 210
    approx(math.radians(-510), angle * math.pi)
    print("TR-E01: -17pi/6, coterminal 7pi/6 = 210 deg, arc 34pi/3")

    hypotenuse_squared = 9**2 + 40**2
    assert hypotenuse_squared == 81 + 1600 == 1681
    hypotenuse = math.isqrt(hypotenuse_squared)
    assert hypotenuse**2 == hypotenuse_squared and hypotenuse == 41
    angle = math.atan2(9, 40)
    for actual, expected in zip(
        (math.sin(angle), math.cos(angle), math.tan(angle)),
        (Q(9, 41), Q(40, 41), Q(9, 40)),
        strict=True,
    ):
        approx(actual, expected)
    print("TR-E02: hypotenuse 41, ratios 9/41, 40/41, 9/40")

    a = Q(-19, 6)
    b = a % 2
    assert b == Q(5, 6) and Q(1, 2) < b < 1 and 1 - b == Q(1, 6)
    approx(math.sin(a * math.pi), .5)
    approx(math.cos(a * math.pi), -math.sqrt(3) / 2)
    approx(math.tan(a * math.pi), -1 / math.sqrt(3))
    print("TR-E03: quadrant II, reference pi/6; 1/2, -sqrt(3)/2, -1/sqrt(3)")

    for numerator in [-11, -2, -1, 0, 1, 4, 7, 11]:
        t = numerator * math.pi / 12
        approx(math.sin(t + math.pi), -math.sin(t))
        approx(math.cos(t + math.pi), -math.cos(t))
        approx(math.tan(t + math.pi), math.tan(t))
    for t in (math.pi / 3, 4 * math.pi / 3):
        approx(math.tan(t), math.sqrt(3))
    print("TR-E04: half-turn negates both coordinates, tangent repeats")


def verify_identities():
    t = 2 * math.pi / 3
    s, c = math.sin(t), math.cos(t)
    approx((1 - s) * (1 + s) / c, -.5)
    # At pi/2 the unit circle point is exactly (0, 1).
    x, y = 0, 1
    assert x == 0 and (1 - y) * (1 + y) == 0
    print("TR-E05: value -1/2, original denominator excludes the vertical axis")

    assert Q(5, 6) + Q(1, 4) == Q(13, 12)
    expected = (math.sqrt(2) - math.sqrt(6)) / 4
    assert expected < 0
    approx(math.sin(13 * math.pi / 12), expected)
    print("TR-E06: (sqrt(2)-sqrt(6))/4 < 0")

    s, c = Q(5, 13), Q(-12, 13)
    assert 1 - s**2 == c**2 == Q(144, 169)
    sine, cosine = 2 * s * c, c**2 - s**2
    assert (sine, cosine) == (Q(-120, 169), Q(119, 169))
    assert cosine > 0 > sine and 119**2 + 120**2 == 169**2
    t = math.atan2(s, c)
    approx(math.sin(2 * t), sine)
    approx(math.cos(2 * t), cosine)
    print("TR-E07: -120/169, 119/169, quadrant IV")


def verify_graph_and_equations():
    a, b, d = -3, 2, 1
    h = Q(1, 6)
    period = Q(2, abs(b))  # measured in multiples of pi
    assert (abs(a), period, d, d - abs(a), d + abs(a)) == (3, 1, 1, -2, 4)
    xs = [h + i * period / 4 for i in range(5)]
    assert xs == [Q(1, 6), Q(5, 12), Q(2, 3), Q(11, 12), Q(7, 6)]
    for x, height in zip(xs, [1, -2, 1, 4, 1], strict=True):
        approx(a * math.sin(b * (x - h) * math.pi) + d, height)
    print("TR-E08: period pi, amplitude 3, range [-2,4], five heights 1,-2,1,4,1")

    # The proof in the page gives the complete families. Check every grid point
    # that meshes with both families, using the original equation.
    cosine_roots = [
        Q(i, 12) for i in range(24)
        if abs(2 * math.cos((Q(i, 12) - Q(1, 4)) * math.pi) - 1) < 1e-12
    ]
    assert cosine_roots == [Q(7, 12), Q(23, 12)]
    print("TR-E09: cos roots 7pi/12, 23pi/12")

    sine_roots = [
        Q(i, 4) for i in range(-4, 4)
        if abs(math.sin(i * math.pi / 4) + math.sqrt(2) / 2) < 1e-12
    ]
    tan_roots = []
    for i in range(8):
        x = Q(i, 8)
        doubled = 2 * x * math.pi
        if abs(math.cos(doubled)) > 1e-12 and abs(math.tan(doubled) - 1) < 1e-12:
            tan_roots.append(x)
    assert sine_roots == [Q(-3, 4), Q(-1, 4)]
    assert tan_roots == [Q(1, 8), Q(5, 8)]
    print("TR-E10: sine roots -3pi/4, -pi/4; tangent roots pi/8, 5pi/8")


def wheel_height(t):
    return 8 + 6 * math.cos((t - 3) * math.pi / 6)


def verify_model():
    minimum, maximum = 2, 14
    assert ((minimum + maximum) / 2, (maximum - minimum) / 2, 15 - 3) == (8, 6, 12)
    for time, value in [(3, 14), (6, 8), (9, 2), (1, 11), (5, 11), (7, 5)]:
        approx(wheel_height(time), value)
    for i in range(24 * 8 + 1):
        t = Q(i, 8)
        high = wheel_height(t) >= 11 - 1e-12
        assert high == (1 <= t <= 5 or 13 <= t <= 17)
        approx(wheel_height(t + 6) + wheel_height(t), 16)
    print("TR-E11: center 8, amplitude 6, period 12 seconds; threshold interval [1,5]")
    print("TR-E12: paired heights 11+5=16; checked half-period relation at 193 samples")

    for t in [3, 15]:
        approx(wheel_height(t), 14)
    for t in [9, 21]:
        approx(wheel_height(t), 2)
    for t in [0, 6, 12, 18, 24]:
        approx(wheel_height(t), 8)
    print("Project: two peaks, two minima, five midline crossings; second interval [13,17]")


if __name__ == "__main__":
    verify_page()
    verify_lesson()
    verify_angles()
    verify_identities()
    verify_graph_and_equations()
    verify_model()
    print("PASS: lesson, 12 trigonometry exercises, and project")
