"""Check the original cloud capacity and event-handling exercises locally."""

from fractions import Fraction as Q
from itertools import product
from math import ceil


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}; got {got!r}")
    print(f"{label}: {got}")


def bound_replicas(current, observation, target, minimum=1, maximum=None):
    demand = current * observation
    desired = max(minimum, ceil(demand / target))
    sized = desired if maximum is None else min(desired, maximum)
    return desired, sized, demand / sized <= target


def windows(arrivals, ready_counts, capacity):
    backlog = 0
    completed, backlogs = [], []
    for requests, ready in zip(arrivals, ready_counts, strict=True):
        backlog += requests
        served = min(backlog, ready * capacity)
        backlog -= served
        completed.append(served)
        backlogs.append(backlog)
    return completed, backlogs


def nearest_rank(samples, percentile):
    return sorted(samples)[ceil(percentile * len(samples)) - 1]


def apply_events(events):
    """Return the log of committed counts and a ledger of applied event payloads."""
    originals = {}
    log = []
    value = 0
    for event, delta in events:
        if event not in originals:
            originals, value = {**originals, event: delta}, value + delta
        elif originals[event] != delta:
            raise ValueError(f"Conflicting values for event {event}")
        log.append(value)
    return log, originals


def main():
    desired, running, met = bound_replicas(3, Q(9, 10), Q(3, 5), maximum=4)
    demand = 3 * Q(9, 10)
    check("主例：总需求、期望和上限、两利用率、剩余差距、达标",
          (demand, desired, running, demand / desired, demand / running, demand - running * Q(3, 5), met),
          (Q(27, 10), 5, 4, Q(27, 50), Q(27, 40), Q(3, 10), False))
    cases = 0
    for n, u, t in product(range(1, 9), map(lambda i: Q(i, 10), range(11)),
                           map(lambda i: Q(i, 10), range(1, 11))):
        expected = next(k for k in range(1, 81) if n * u <= k * t)
        assert bound_replicas(n, u, t) == (expected, expected, True)
        cases += 1
    check("推导：最小正整数规模复算的输入组合", cases, 880)

    management = {"IaaS": (True, True), "PaaS": (False, True), "SaaS": (False, False)}
    scenarios = [(True, True), (False, True), (False, False)]
    result = [next((model, owner[0]) for model, owner in management.items() if owner == scenario)
              for scenario in scenarios]
    check("CC-E01：类型及客户维护操作系统", result, [("IaaS", True), ("PaaS", False), ("SaaS", False)])
    check("CC-E02：当前到达、最低副本及核对容量", (Q(420, 2), ceil(Q(420, 70)), 6 * 70), (210, 6, 420))
    tenant_request = {"A": 9, "B": 4}
    caps = {"A": 8, "B": 4}
    allotted = {tenant: min(caps[tenant], request) for tenant, request in tenant_request.items()}
    permissions = {("A", "A"), ("B", "B")}
    check("CC-E03：分配、总量、甲差额及甲读取乙对象", (allotted, sum(allotted.values()),
          tenant_request["A"] - allotted["A"], ("A", "B") in permissions), ({"A": 8, "B": 4}, 12, 1, False))

    arrivals = [60, 140, 220, 160]
    scaled_ready = [1, 1, 2, 3]
    completed, backlog = windows(arrivals, scaled_ready, 80)
    check("CC-E04：完结数和积压", (completed, backlog), ([60, 80, 160, 240], [0, 60, 120, 40]))
    target = Q(3, 5)
    ratios = [Q(observed, 100) / target for observed in (59, 62, 55, 81)]
    recommendation = [4 if Q(9, 10) <= r <= Q(11, 10) else ceil(4 * r) for r in ratios]
    check("CC-E05：指标比例及容差建议", (ratios, recommendation),
          ([Q(59, 60), Q(31, 30), Q(11, 12), Q(27, 20)], [4, 4, 4, 6]))
    samples = [40] * 95 + [240] * 5
    check("CC-E06：总和、均值、p95、p99（ms）",
          (sum(samples), Q(sum(samples), len(samples)), nearest_rank(samples, Q(95, 100)),
           nearest_rank(samples, Q(99, 100))), (5000, 50, 40, 240))
    survivors = [sum(zone != "A" for zone in placement) for placement in [("A", "A"), ("A", "B")]]
    check("CC-E07：故障后的就绪副本和未覆盖能力",
          (survivors, [max(0, 160 - n * 100) for n in survivors]), ([0, 1], [160, 60]))

    events = [("e1", 3), ("e2", 4), ("e1", 3), ("e3", -2)]
    log, unique = apply_events(events)
    check("CC-E08：原子处理之后的计数及唯一事件数", (log, len(unique)), ([3, 7, 7, 5], 3))
    try:
        apply_events([("e4", 1), ("e4", 2)])
    except ValueError:
        print("CC-E08 边界：同一 ID 的不同内容已阻止提交")
    else:
        raise AssertionError("Conflicting event was silently accepted")
    sized_seconds = Q("0.25") * Q("0.2")
    resource_fee = Q("0.00004") * sized_seconds
    cost = Q("0.000002") + resource_fee
    check("CC-E09：单次 GB·秒、资源费、总费用、持平次数",
          (sized_seconds, resource_fee, cost * 400_000, Q("2.4") / cost),
          (Q(1, 20), Q(1, 500_000), Q(8, 5), 600_000))
    observations = list(map(Q, ["0.95", "0.25", "0.25", "0.25"]))
    demand = sum(observations)
    sized = bound_replicas(4, demand / 4, target)[1]
    check("CC-E10：均分需求、尺寸、均分后利用率与热门超标",
          (demand, sized, demand / sized, observations[0] > target), (Q(17, 10), 3, Q(17, 30), True))
    check("CC-E11：截断和零负载",
          (bound_replicas(3, Q(9, 10), target, 1, 4), bound_replicas(3, Q(0), target, 1, 4)),
          ((5, 4, False), (1, 1, True)))
    static_ready = [3] * len(arrivals)
    static_backlog = windows(arrivals, static_ready, 80)[1]
    check("CC-E12：弹性和静态的峰值及副本·分钟",
          ((max(backlog), sum(scaled_ready)), (max(static_backlog), sum(static_ready))), ((120, 7), (0, 12)))

    requested = [min(4, max(1, ceil(Q(count, 64)))) for count in arrivals]
    delayed = [1, *requested[:-1]]
    check("项目：逐窗请求副本", requested, [1, 3, 4, 3])
    check("项目：立即及下一窗就绪的积压", (windows(arrivals, requested, 80)[1], windows(arrivals, delayed, 80)[1]),
          ([0, 0, 0, 0], [0, 60, 40, 0]))
    check("项目：立即及下一窗就绪的副本·分钟", (sum(requested), sum(delayed)), (11, 9))
    check("项目：空输入负载；配额使目标无解",
          (windows([0, 0], [1, 1], 80)[1], bound_replicas(3, Q(9, 10), target, 1, 4)[-1]),
          ([0, 0], False))


if __name__ == "__main__":
    main()
