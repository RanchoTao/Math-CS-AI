"""Check defensive certificates and metrics from fixed, fictional records."""

from collections import Counter
from fractions import Fraction as Q
from math import isclose
from platform import python_version
from statistics import NormalDist


def affine_value(weights, values, bias):
    return bias + sum(w * x for w, x in zip(weights, values))


def affine_bounds(weights, intervals, bias=0):
    lower = upper = bias
    for weight, (left, right) in zip(weights, intervals):
        lo, hi = sorted((weight * left, weight * right))
        lower += lo
        upper += hi
    return lower, upper


def relu_bounds(interval):
    left, right = interval
    return max(0, left), max(0, right)


def positive_end(margins, widths):
    assert all(margin > 0 for margin in margins)
    restrictions = [
        margin / width for margin, width in zip(margins, widths) if width > 0
    ]
    return min(restrictions, default=None)


def lower_margins(margins, widths, budget):
    return tuple(margin - budget * width for margin, width in zip(margins, widths))


def selective_metrics(correct, accepted):
    size = len(correct)
    correct_and_accepted = sum(correct[index - 1] for index in accepted)
    count = len(accepted)
    coverage = Q(count, size)
    selective_error = Q(count - correct_and_accepted, count) if count else None
    return coverage, selective_error, Q(correct_and_accepted, size)


def audit_state(flags):
    if False in flags:
        return "不符"
    if None in flags:
        return "待补"
    return "通过"


def assess_plan(margins, widths, budget):
    bounds = lower_margins(margins, widths, budget)
    correct = [index for index, margin in enumerate(margins, 1) if margin > 0]
    certified = [index for index, bound in enumerate(bounds, 1) if bound > 0]
    assert set(certified) <= set(correct)
    return correct, certified, bounds


def main():
    print("Python", python_version())
    scores = [
        ((Q(1), Q(-1)), Q(1)),
        ((Q(3, 2), Q(0)), Q(1, 4)),
        ((Q(0), Q(1, 2)), Q(5, 8)),
    ]
    x = (Q(1, 2), Q(1, 4))
    scales = (Q(1), Q(1, 2))
    values = [affine_value(weights, x, bias) for weights, bias in scores]
    assert values == [Q(5, 4), Q(1), Q(3, 4)]
    margins = tuple(values[0] - value for value in values[1:])
    weights_a, bias_a = scores[0]
    differences = [
        (tuple(wa - w for wa, w in zip(weights_a, weights)), bias_a - bias)
        for weights, bias in scores[1:]
    ]
    widths = [sum(scale * abs(w) for scale, w in zip(scales, weights)) for weights, _ in differences]
    assert margins == (Q(1, 4), Q(1, 2))
    assert widths == [Q(1), Q(7, 4)]
    assert tuple(margin / width for margin, width in zip(margins, widths)) == (Q(1, 4), Q(2, 7))
    assert positive_end(margins, widths) == Q(1, 4)
    budget = Q(1, 5)
    measurement_box = [(value - budget * scale, value + budget * scale) for value, scale in zip(x, scales)]
    direct_bounds = tuple(affine_bounds(weights, measurement_box, bias)[0] for weights, bias in differences)
    certificate = lower_margins(margins, widths, budget)
    assert direct_bounds == certificate == (Q(1, 20), Q(3, 20))
    print("主例", "分数", *values, "开端点 1/4，下界", *certificate)

    records = [
        ("训练", False), ("训练", True), ("训练", False),
        ("推断", True), ("推断", True), ("推断", False),
    ]
    tally = Counter(records)
    assert tally == {("训练", True): 1, ("训练", False): 2, ("推断", True): 2, ("推断", False): 1}
    assert sum(known for _, known in records) == 3
    print("AM-E01", dict(tally), "现有 3，待补 3")

    widths_after_scaling = (Q(6, 100), Q(2, 8))
    degradation = sum(w * scale for w, scale in zip((3, 2), widths_after_scaling))
    lower = Q(3, 4) - degradation
    assert widths_after_scaling == (Q(3, 50), Q(1, 4))
    assert degradation == Q(17, 25) and lower == Q(7, 100)
    print("AM-E02", *widths_after_scaling, "减少至多", degradation, "下界", lower)

    m = (Q(3, 8), Q(1, 4), Q(1, 10))
    d = (Q(3, 2), Q(1, 2), Q(0))
    endpoint = positive_end(m, d)
    small = lower_margins(m, d, Q(1, 8))
    equality = lower_margins(m, d, Q(1, 4))
    assert endpoint == Q(1, 4) and m[1] / d[1] == Q(1, 2)
    assert small == (Q(3, 16), Q(3, 16), Q(1, 10)) and min(small) > 0
    assert equality == (Q(0), Q(1, 8), Q(1, 10)) and min(equality) == 0
    print("AM-E03", "开端点", endpoint, "两个下界组", tuple(map(str, small)), tuple(map(str, equality)))

    noise_intervals = [(Q(-1, 4), Q(1, 2)), (Q(1, 2), Q(3, 4))]
    layer = (
        affine_bounds((1, 2), noise_intervals, Q(-1, 2)),
        affine_bounds((-1, 1), noise_intervals, Q(-1, 4)),
    )
    activation = tuple(map(relu_bounds, layer))
    gap = affine_bounds((1, Q(-1, 2)), activation, Q(1, 2))
    assert layer == ((Q(1, 4), Q(3, 2)), (Q(-1, 4), Q(3, 4)))
    assert activation == ((Q(1, 4), Q(3, 2)), (0, Q(3, 4)))
    assert gap == (Q(3, 8), 2) and gap[0] > 0
    print("AM-E04", "仿射", [tuple(map(str, row)) for row in layer],
          "ReLU", [tuple(map(str, row)) for row in activation], "分差", *gap)

    relu_interval = relu_bounds((Q(-1), Q(1)))
    widened = affine_bounds((1, -1), [relu_interval, relu_interval], Q(1, 5))
    shared = affine_bounds((1 - 1,), [relu_interval], Q(1, 5))
    assert relu_interval == (0, 1) and widened == (Q(-4, 5), Q(6, 5))
    assert shared == (Q(1, 5), Q(1, 5))
    print("AM-E05", "单独传播", *widened, "合并相同项后", *shared)

    reference_wrong, proven, observed_fail, unknown = 3, 5, 2, 2
    sample_count = reference_wrong + proven + observed_fail + unknown
    known_wrong = reference_wrong + observed_fail
    error_bounds = (Q(known_wrong, sample_count), Q(known_wrong + unknown, sample_count))
    assert sample_count == 12 and sample_count - reference_wrong == 9
    assert error_bounds == (Q(5, 12), Q(7, 12))
    print("AM-E06", "参考错", Q(reference_wrong, sample_count),
          "证书率", Q(proven, sample_count), "范围错误界", *error_bounds)

    truth_flags = (True, True, False, True, True, False)
    rule_a = selective_metrics(truth_flags, (1, 4))
    rule_b = selective_metrics(truth_flags, (1, 2, 3, 4))
    assert rule_a == (Q(2, 6), 0, Q(2, 6))
    assert rule_b == (Q(4, 6), Q(1, 4), Q(3, 6))
    assert selective_metrics(truth_flags, ())[1] is None
    print("AM-E07", tuple(map(str, rule_a)), tuple(map(str, rule_b)))

    plan_a = (
        (Q(3, 4), Q(1, 4), Q(1, 2), Q(-1, 4), Q(2, 5), Q(1, 10)),
        (Q(1), Q(1), Q(1, 2), Q(1), Q(2), Q(1, 2)),
    )
    plan_b = (
        (Q(1, 2), Q(1, 4), Q(3, 8), Q(1, 16), Q(-1, 10), Q(1, 8)),
        (Q(1, 2), Q(1, 2), Q(1, 2), Q(1, 4), Q(1, 2), Q(1, 4)),
    )
    right_a, certified_a, bounds_a = assess_plan(*plan_a, Q(1, 4))
    right_b, certified_b, bounds_b = assess_plan(*plan_b, Q(1, 4))
    assert right_a == [1, 2, 3, 5, 6] and right_b == [1, 2, 3, 4, 6]
    assert certified_a == [1, 3] and certified_b == [1, 2, 3, 6]
    assert bounds_a[1] == bounds_b[3] == 0
    print("AM-E08", "参考正确率 5/6，甲", certified_a, "乙", certified_b)

    gaussian = NormalDist()
    sigma = 0.5
    radius = sigma / 2 * (gaussian.inv_cdf(0.75) - gaussian.inv_cdf(0.25))
    assert isclose(radius, sigma * gaussian.inv_cdf(0.75), rel_tol=1e-13)
    assert isclose(radius, 0.33724487509804085, rel_tol=1e-13)
    assert gaussian.inv_cdf(0.5) - gaussian.inv_cdf(0.5) == 0
    print("AM-E09", f"半径 {radius:.9f}，相同界时为 0")

    data_checks = {
        "A": (True, True, True),
        "B": (True, False, True),
        "C": (True, True, None),
        "D": (None, True, True),
        "E": (True, True, True),
    }
    groups = {state: [name for name, flags in data_checks.items() if audit_state(flags) == state]
              for state in ("通过", "不符", "待补")}
    assert groups == {"通过": ["A", "E"], "不符": ["B"], "待补": ["C", "D"]}
    print("AM-E10", groups)

    batches = ({1, 2, 3}, {4, 5, 6})
    subgroup_rates = [
        tuple(Q(len(set(cases) & batch), len(batch)) for batch in batches)
        for cases in (certified_a, certified_b)
    ]
    assert subgroup_rates == [(Q(2, 3), 0), (1, Q(1, 3))]
    assert not any(min(rate) >= Q(1, 2) for rate in subgroup_rates)
    whole = (Q(len(certified_a), 6), Q(len(certified_b), 6))
    assert whole == (Q(2, 6), Q(4, 6))
    print("AM-E11", [tuple(map(str, rate)) for rate in subgroup_rates], "整体", *whole, "均未通过")

    positive_range_ends = (Q(1, 8), Q(1, 4), Q(1, 2), Q(3, 4), None)
    certified_sets = [
        {index for index, end in enumerate(positive_range_ends, 1) if end is None or budget < end}
        for budget in (Q(1, 8), Q(1, 4), Q(1, 2), Q(3, 4))
    ]
    sizes = [len(cases) for cases in certified_sets]
    assert sizes == [4, 3, 2, 1]
    assert all(smaller_range >= larger_range for smaller_range, larger_range in zip(certified_sets, certified_sets[1:]))
    print("AM-E12", sizes)


if __name__ == "__main__":
    main()
