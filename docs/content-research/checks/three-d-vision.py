"""Verify camera geometry, uncertainty, and evaluation values on synthetic data."""
from fractions import Fraction as F
from math import ceil, log, log1p, sqrt


ROTATE_Z90 = ((0, -1, 0), (1, 0, 0), (0, 0, 1))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def normalized(point):
    x, y, z = point
    return F(x)/z, F(y)/z


def intrinsics(point, calibration):
    fx, fy, cx, cy = calibration
    x, y = point
    return fx*x+cx, fy*y+cy


def camera_project(point, calibration):
    return intrinsics(normalized(point), calibration)


def right_frame(point, baseline):
    return add(point, (-baseline, 0, 0))


def triangulate(left, right, baseline):
    if left[1] != right[1] or left[0] == right[0]:
        return None
    z = F(baseline)/(left[0]-right[0])
    return (left[0]*z, left[1]*z, z) if z > 0 else None


def label(num, *items):
    print(f'DV-E{num:02d}', *items)


def main():
    intr = (600, 600, 320, 240)
    left, right = (350, 250), (320, 250)
    baseline = F(1, 5)
    lnorm = F(left[0]-intr[2], intr[0]), F(left[1]-intr[3], intr[1])
    rnorm = F(right[0]-intr[2], intr[0]), F(right[1]-intr[3], intr[1])
    point = triangulate(lnorm, rnorm, baseline)
    assert point == (F(1, 5), F(1, 15), 4) and left[0]-right[0] == 30
    assert camera_project(point, intr) == left and camera_project(right_frame(point, baseline), intr) == right
    print('Example', 30, point, camera_project(point, intr), camera_project(right_frame(point, baseline), intr))

    translation, world = (1, -1, 2), (2, 1, 4)
    rotated = matvec(ROTATE_Z90, world)
    cam = add(rotated, translation)
    pixel = camera_project(cam, (600, 900, 320, 240))
    center = tuple(-x for x in matvec(zip(*ROTATE_Z90), translation))
    assert (rotated, cam, pixel, center) == ((-1, 2, 4), (0, 1, 6), (320, 390), (1, 1, -2))
    assert add(matvec(ROTATE_Z90, center), translation) == (0, 0, 0)
    label(1, cam, pixel, center)

    points = ((2, -1, 4), (1, -F(1, 2), 2), (-2, 1, -4))
    coords = [normalized(p) for p in points]
    assert coords == [(F(1, 2), -F(1, 4))]*3
    pixels = [camera_project(p, (500, 500, 300, 200)) for p in points]
    assert pixels == [(550, 75)]*3 and [p[-1] > 0 for p in points] == [True, True, False]
    label(2, coords, pixels, 'the third point fails cheirality')

    x, y, k1 = F(3, 10), F(2, 5), F(1, 5)
    r2 = x*x+y*y
    factor = 1+k1*r2
    distorted = x*factor, y*factor
    intr = 400, 400, 320, 240
    pinhole, pixel = intrinsics((x, y), intr), intrinsics(distorted, intr)
    assert (r2, factor, distorted) == (F(1, 4), F(21, 20), (F(63, 200), F(21, 50)))
    assert (pinhole, pixel) == ((440, 400), (446, 408))
    label(3, r2, factor, distorted, pinhole, pixel, tuple(a-b for a, b in zip(pixel, pinhole)))

    tx, ty, tz = -F(1, 4), 0, 0
    cross_product = ((0, -tz, ty), (tz, 0, -tx), (-ty, tx, 0))
    line = matvec(cross_product, (F(1, 5), -F(1, 10), 1))
    checks = [dot(line, (F(1, 10), y, 1)) for y in (-F(1, 10), 0)]
    assert line == (0, F(1, 4), F(1, 40)) and checks == [0, F(1, 40)]
    label(4, line, checks)

    left, right = (F(3, 10), F(1, 5)), (F(1, 10), F(1, 5))
    b = F(2, 5)
    point = triangulate(left, right, b)
    assert point == (F(3, 5), F(2, 5), 2) and point[2] > 0
    assert normalized(point) == left and normalized(right_frame(point, b)) == right
    assert triangulate(left, left, b) is None and triangulate(right, left, b) is None
    label(5, point, normalized(point), normalized(right_frame(point, b)))

    f_times_b = 800*F(1, 10)
    error = F(1, 2)
    d = 4
    limits = f_times_b/(d+error), f_times_b/(d-error)
    slope = f_times_b/d**2
    assert limits == (F(160, 9), F(160, 7)) and f_times_b/d == 20 and slope == 5
    assert slope*error == F(5, 2)
    d = 40
    other_slope = f_times_b/d**2
    assert f_times_b/d == 2 and other_slope == F(1, 20) and other_slope*error == F(1, 40)
    label(6, limits, slope*error, other_slope*error)

    p = F(7, 10)**8
    alpha = F(1, 100)
    trials = ceil(log(alpha)/log1p(-float(p)))
    assert trials == 78 and (1-p)**trials <= alpha < (1-p)**(trials-1)
    label(7, p, trials, float(1-(1-p)**trials))

    b, point = F(1, 5), (F(1, 5), F(1, 10), 4)
    measurements = normalized(point), normalized(right_frame(point, b))
    scaled = tuple(3*x for x in point)
    assert measurements == ((F(1, 20), F(1, 40)), (0, F(1, 40)))
    assert measurements == (normalized(scaled), normalized(right_frame(scaled, b*3))) and scaled[-1] == 12
    label(8, measurements, scaled)

    residuals = [(3, 4), (0, -2), (-1, 2)]
    squares = [dot(r, r) for r in residuals]
    assert squares == [25, 4, 5] and sum(squares) == 34
    point_rms = sqrt(F(sum(squares), len(residuals)))
    axis_rms = sqrt(F(sum(squares), len(residuals)*2))
    assert (round(point_rms, 6), round(axis_rms, 6)) == (3.366502, 2.380476)
    label(9, squares, sum(squares), point_rms, axis_rms)

    points = ((1, 2, 5), (2, 4, 10))
    second = [matvec(ROTATE_Z90, p) for p in points]
    assert second == [(-2, 1, 5), (-4, 2, 10)]
    before, after = [normalized(p) for p in points], [normalized(p) for p in second]
    assert before == [(F(1, 5), F(2, 5))]*2 and after == [(-F(2, 5), F(1, 5))]*2
    label(10, before, second, after)

    right_data = {7: F('3.4'), 16: F(5)}
    tolerance = F(1, 2)
    results = []
    for x, d in ((10, 3), (20, 4)):
        xr = x-d
        diff = abs(d-right_data[xr])
        results.append((xr, diff, diff <= tolerance))
    assert results == [(7, F(2, 5), True), (16, 1, False)]
    label(11, results)

    truth, pred = (1, 2, 4, 8), [F(x) for x in ('1.1', '1.8', '4.5', '6.0')]
    absolute = [abs(p-y) for p, y in zip(pred, truth)]
    relative = [a/x for a, x in zip(absolute, truth)]
    absolute_relative = sum(relative)/4
    far, near = sum(relative[2:])/2, sum(relative[:2])/2
    mse = sum(a*a for a in absolute)/4
    assert absolute == [F('0.1'), F('0.2'), F('0.5'), 2] and mse == F('1.075')
    assert (absolute_relative, near, far) == (F('0.14375'), F('0.1'), F('0.1875'))
    assert round(sqrt(mse), 6) == 1.036822
    label(12, absolute, relative, absolute_relative, near, far, sqrt(mse))


if __name__ == '__main__':
    main()
