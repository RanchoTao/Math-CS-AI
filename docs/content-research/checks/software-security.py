"""Check software-security exercises using only fictional local records."""

from collections import Counter
from fractions import Fraction
from itertools import product
from platform import python_version


GROUPS = ("A", "B")


def input_case(group, count):
    """Decide the result of the toy input contract."""
    return group in GROUPS and type(count) is int and 1 <= count <= 4


def ledger_step(ledger, rights, event):
    """Apply one decision to an offline teaching ledger."""
    action, actor, item, group = event
    if (group, action) not in rights.get(actor, set()):
        return ledger, "无许可"
    if action == "提交" and item not in ledger:
        return {**ledger, item: (group, actor, None)}, "提交"
    if action != "复核" or item not in ledger:
        return ledger, "状态不符"

    stored_group, author, reviewer = ledger[item]
    if group != stored_group or reviewer is not None:
        return ledger, "状态不符"
    if author == actor:
        return ledger, "需独立复核"
    return {**ledger, item: (stored_group, author, actor)}, "复核"


def checked_window(items, start, count):
    if type(start) is not int or type(count) is not int:
        return None
    if not (0 <= start <= len(items) and 0 <= count <= len(items) - start):
        return None
    return items[start:start + count]


def paper_trace(order):
    begin = order.index("B")
    end = order.index("E")
    write = order.index("W")
    if not begin < end or begin < write < end:
        return None
    return (9 if write < begin else 2), 9


def provenance_case(signature_verified, builder, source, digest):
    """Combine precomputed, fictional fields, with no cryptographic operation."""
    if not signature_verified:
        return "签名条件不符"
    if builder != "B1":
        return "构建者不符"
    if source != "S1":
        return "来源不符"
    if digest != "d8":
        return "摘要不符"
    return "接受"


def all_dependencies(graph, root):
    seen = {root}
    pending = list(graph[root])
    while pending:
        artifact = pending.pop()
        if artifact not in seen:
            seen.add(artifact)
            pending.extend(graph[artifact])
    return seen - {root}


def dag_paths(graph, source, target):
    if source == target:
        yield (source,)
        return
    for child in graph[source]:
        yield from ((source, *suffix) for suffix in dag_paths(graph, child, target))


def regression_record(expected, actual):
    passed = sum(wanted == found for wanted, found in zip(expected, actual))
    incorrect_allows = sum(not wanted and found for wanted, found in zip(expected, actual))
    return Fraction(passed, len(expected)), incorrect_allows


def contract_category(group, count):
    if group not in GROUPS:
        return "未知组"
    if count < 1:
        return "已知组过低"
    if count > 4:
        return "已知组过高"
    if count == 1:
        return "合法下界"
    if count == 4:
        return "合法上界"
    return "合法中间"


def acceptance_note(candidate, review, regression, provenance):
    for entry, reason in (
        (review, "复核"), (regression, "关键回归"), (provenance, "来源"),
    ):
        version, status = entry
        if status is not True:
            return f"{reason}未齐备"
        if version != candidate:
            return f"{reason}版本不符"
    return "验收"


def main():
    print("Python", python_version())
    rights = {
        "甲": {("A", "提交"), ("A", "复核")},
        "乙": {("A", "复核")},
        "丙": {("B", "复核")},
    }
    events = [
        ("提交", "甲", "p", "A"),
        ("复核", "甲", "p", "A"),
        ("复核", "丙", "p", "A"),
        ("复核", "乙", "p", "A"),
        ("复核", "乙", "p", "A"),
        ("提交", "丁", "q", "A"),
    ]
    ledger = {}
    reasons = []
    submissions = {}
    reviews = set()
    decisions = []
    for event in events:
        original = ledger
        ledger, reason = ledger_step(ledger, rights, event)
        reasons.append(reason)
        action, actor, item, group = event
        if reason == "提交":
            assert item not in submissions and (group, action) in rights[actor]
            submissions[item] = (group, actor)
        if reason == "复核":
            saved_group, author = submissions[item]
            assert group == saved_group and actor != author and item not in reviews
            assert (group, action) in rights[actor]
            reviews.add(item)
        allowed = reason in ("提交", "复核")
        decisions.append(allowed)
        if not allowed:
            assert original == ledger
    assert reasons == ["提交", "需独立复核", "无许可", "复核", "状态不符", "无许可"]
    assert decisions == [True, False, False, True, False, False]
    assert ledger == {"p": ("A", "甲", "乙")}
    print("主例", reasons, ledger, f"允许 {sum(decisions)}，拒绝 {decisions.count(False)}")

    inputs = [("A", 1), ("B", 4), ("A", 0), ("B", 5), ("C", 2), ("A", 2)]
    decisions = [input_case(*item) for item in inputs]
    assert decisions == [True, True, False, False, False, True]
    assert sum(decisions) == 3
    print("SS-E01", decisions, "允许 3，拒绝 3")

    roles = {
        "策展": {"查看", "注释"},
        "复核": {"查看", "复核"},
        "导出": {"导出"},
    }
    actions = ("查看", "注释", "复核", "导出")
    matrix = [[action in granted for action in actions] for granted in roles.values()]
    assert matrix == [[True, True, False, False], [True, False, True, False], [False, False, False, True]]
    flags = [value for row in matrix for value in row]
    assert (len(flags), sum(flags), flags.count(False)) == (12, 5, 7)
    print("SS-E02", matrix, "12 项，允许 5，拒绝 7")

    items = list("ABCDE")
    windows = [(0, 5), (5, 0), (4, 1), (4, 2), (6, 0)]
    selected = [checked_window(items, *bounds) for bounds in windows]
    assert selected == [items, [], ["E"], None, None]
    lengths = [len(window) for window in selected if window is not None]
    assert lengths == [5, 0, 1]
    print("SS-E03", selected, lengths)

    observed = [paper_trace(order) for order in ("BWE", "WBE", "BEW")]
    assert observed == [None, (9, 9), (2, 9)]
    print("SS-E04", "拒绝或（读出，最终）", observed)

    all_pairs = list(product("AB", "ABC"))
    eligible = [(author, reviewer) for author, reviewer in all_pairs if author != reviewer]
    assert len(all_pairs) == 6 and eligible == [("A", "B"), ("A", "C"), ("B", "A"), ("B", "C")]
    assert set(all_pairs) - set(eligible) == {("A", "A"), ("B", "B")}
    print("SS-E05", len(all_pairs), eligible)

    cases = list(product("ABC", range(6)))
    expected = set(product("AB", range(1, 5)))
    accepted = {case for case in cases if input_case(*case)}
    rejected = {case for case in cases if not input_case(*case)}
    assert accepted == expected and rejected == set(cases) - expected
    assert (len(cases), len(accepted), len(rejected)) == (18, 8, 10)
    print("SS-E06", len(cases), len(accepted), len(rejected))

    entries = {
        "X": (True, "B1", "S1", "d8"),
        "Y": (True, "B2", "S1", "d8"),
        "Z": (True, "B1", "S2", "d8"),
        "W": (True, "B1", "S1", "d9"),
        "V": (False, "B1", "S1", "d8"),
    }
    artifact_results = {label: provenance_case(*values) for label, values in entries.items()}
    assert artifact_results == {
        "X": "接受", "Y": "构建者不符", "Z": "来源不符", "W": "摘要不符", "V": "签名条件不符",
    }
    print("SS-E07", artifact_results)

    graph = {"A": ("B", "C"), "B": ("D",), "C": ("D", "E"), "D": (), "E": ()}
    result = sorted(all_dependencies(graph, "A"))
    paths = list(dag_paths(graph, "A", "D"))
    assert graph["A"] == ("B", "C") and result == ["B", "C", "D", "E"]
    assert paths == [("A", "B", "D"), ("A", "C", "D")]
    print("SS-E08", graph["A"], result, paths)

    expected_results = [True] * 4 + [False] * 4
    previous = [True, True, True, False, False, False, False, True]
    candidate = [True, True, True, True, False, False, False, True]
    old_stats = regression_record(expected_results, previous)
    new_stats = regression_record(expected_results, candidate)
    negative_rate = Fraction(candidate[4:].count(False), len(candidate[4:]))
    assert old_stats == (Fraction(6, 8), 1)
    assert new_stats == (Fraction(7, 8), 1)
    assert negative_rate == Fraction(3, 4) < 1
    print("SS-E09", str(old_stats[0]), str(new_stats[0]), "误允", old_stats[1], new_stats[1],
          "拒绝类", negative_rate)

    evidence_days = {"独立审查": 5, "测试": 6, "版本": 8}
    registration_day = 0
    completion_day = next(
        day for day in range(9) if all(required <= day for required in evidence_days.values())
    )
    assert (completion_day, completion_day - registration_day) == (8, 8)
    print("SS-E10", completion_day, completion_day - registration_day)

    manual = [("A", 1), ("A", 4), ("B", 1), ("B", 4)]
    manual_coverage = Counter(contract_category(*case) for case in manual)
    full_coverage = Counter(contract_category(*case) for case in cases)
    categories = ["合法下界", "合法中间", "合法上界", "已知组过低", "已知组过高", "未知组"]
    category_counts = [full_coverage[category] for category in categories]
    assert set(manual_coverage) == {"合法下界", "合法上界"}
    assert len(full_coverage) == 6 and category_counts == [2, 4, 2, 2, 2, 6]
    print("SS-E11", f"{len(manual_coverage)}/6", f"{len(full_coverage)}/6", category_counts)

    acceptance_cases = {
        "A": ("2", ("2", True), ("2", True), ("2", True)),
        "B": ("2", ("2", True), ("2", True), ("2", None)),
        "C": ("2", ("2", True), ("2", False), ("2", True)),
        "D": ("2", ("2", True), ("1", True), ("2", True)),
    }
    outcomes = {key: acceptance_note(*case) for key, case in acceptance_cases.items()}
    assert outcomes == {
        "A": "验收", "B": "来源未齐备", "C": "关键回归未齐备", "D": "关键回归版本不符",
    }
    print("SS-E12", outcomes, "达标 1，待处理 3")


if __name__ == "__main__":
    main()
