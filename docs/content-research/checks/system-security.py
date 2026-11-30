"""Recheck the worked example and exercises using in-memory fixtures."""

from collections import Counter
from fractions import Fraction
from itertools import product


SUBJECT_DOMAIN = {"整理": "整理域", "审阅": "审阅域"}
OBJECT_DOMAIN = {"原稿": "整理域", "索引": "共享域", "日志": "审阅域"}
ACTIONS = ("读", "写")
GRANTS = frozenset({
    ("整理", "读", "原稿"),
    ("整理", "写", "索引"),
    ("整理", "读", "日志"),
    ("审阅", "读", "索引"),
    ("审阅", "读", "日志"),
})
INDEX_WRITE = ("整理", "写", "索引")
WORKER_READ_ORIGINAL = ("整理", "读", "原稿")
WORKER_READ_LOG = ("整理", "读", "日志")
REVIEWER_READ_INDEX = ("审阅", "读", "索引")
EXAMPLE = (
    (*WORKER_READ_ORIGINAL, 0),
    (*INDEX_WRITE, 6),
    (*INDEX_WRITE, 7),
    (*WORKER_READ_LOG, 0),
    ("审阅", "写", "索引", 0),
    ("审阅", "读", "日志", 0),
)
EXPECTED = (
    (True, "通过"),
    (True, "通过"),
    (False, "超配额"),
    (False, "域不允许"),
    (False, "缺少授权"),
    (True, "通过"),
)


def decide(grants, request, cap=6):
    subject, action, object_id, cost = request
    if subject not in SUBJECT_DOMAIN:
        return False, "未知主体"
    triple = (subject, action, object_id)
    if triple not in grants:
        return False, "缺少授权"
    if OBJECT_DOMAIN[object_id] not in {SUBJECT_DOMAIN[subject], "共享域"}:
        return False, "域不允许"
    if triple == INDEX_WRITE and cost > cap:
        return False, "超配额"
    return True, "通过"


def evaluate(grants, universe, cap=6):
    return {request for request in universe if decide(grants, request, cap)[0]}


def audit_ids(expected, observed):
    frequencies = Counter(observed)
    seen = set(frequencies)
    return (
        Fraction(len(expected & seen), len(expected)),
        expected - seen,
        {number for number, frequency in frequencies.items() if frequency > 1},
        seen - expected,
    )


def reserve(own, parent, amount, own_limit, parent_limit):
    if own + amount > own_limit or parent + amount > parent_limit:
        return False, own, parent
    return True, own + amount, parent + amount


def main():
    assert tuple(decide(GRANTS, request) for request in EXAMPLE) == EXPECTED
    print("Example:", tuple(status for status, _ in EXPECTED), tuple(reason for _, reason in EXPECTED))

    requests = {
        (subject, action, obj, 0 if action == "读" else 6)
        for subject, action, obj in product(SUBJECT_DOMAIN, ACTIONS, OBJECT_DOMAIN)
    }
    qualified = evaluate(GRANTS, requests)
    grant_pass = {r for r in requests if r[:3] in GRANTS}
    domain_pass = {
        r for r in requests if OBJECT_DOMAIN[r[2]] in {SUBJECT_DOMAIN[r[0]], "共享域"}
    }
    quota_pass = {r for r in requests if r[:3] != INDEX_WRITE or r[3] <= 6}
    assert qualified == grant_pass & domain_pass & quota_pass
    assert (len(requests), len(grant_pass), len(qualified)) == (12, 5, 4)
    print("SYS-E01: universe=12, authorised entries=5, admitted=4")

    acl = {
        obj: {(subject, action) for subject, action, target in GRANTS if target == obj}
        for obj in OBJECT_DOMAIN
    }
    assert tuple(map(len, acl.values())) == (1, 2, 2)
    assert acl["索引"] == {("整理", "写"), ("审阅", "读")}
    assert acl["日志"] == {("整理", "读"), ("审阅", "读")}
    assert {(subject, action, obj) for obj, pairs in acl.items() for subject, action in pairs} == GRANTS
    print("SYS-E02: object ACL sizes=(1, 2, 2), five entries recovered")

    required = {
        (*WORKER_READ_ORIGINAL, 0), (*INDEX_WRITE, 6),
        (*REVIEWER_READ_INDEX, 0), ("审阅", "读", "日志", 0),
    }
    after_redundant = evaluate(GRANTS - {WORKER_READ_LOG}, requests)
    after_required = evaluate(GRANTS - {WORKER_READ_ORIGINAL}, requests)
    assert after_redundant == qualified == required
    assert after_required == qualified - {(*WORKER_READ_ORIGINAL, 0)}
    assert len(after_required) == 3 and not required <= after_required
    for mask in product((False, True), repeat=len(GRANTS)):
        narrowed = {grant for grant, keep in zip(sorted(GRANTS), mask) if keep}
        assert evaluate(narrowed, requests) <= qualified
    assert evaluate(GRANTS, requests, cap=5) == qualified - {(*INDEX_WRITE, 6)}
    print("SYS-E03: removing the redundant row leaves 4, removing the necessary row leaves 3")

    version_grants = {8: GRANTS, 9: GRANTS - {REVIEWER_READ_INDEX}}
    versioned = [
        (8, (*REVIEWER_READ_INDEX, 0)),
        (9, (*REVIEWER_READ_INDEX, 0)),
        (9, ("审阅", "读", "日志", 0)),
    ]
    versioned_results = [(v, decide(version_grants[v], request)[0]) for v, request in versioned]
    assert versioned_results == [(8, True), (9, False), (9, True)]
    print("SYS-E04: versions (8, 9, 9), decisions (allow, deny, allow)")

    own, other, own_limit, parent_limit = 4, 6, 7, 12
    parent = own + other
    assert (own_limit - own, parent_limit - parent) == (3, 2)
    fitting = [cost for cost in range(parent_limit + 1) if reserve(own, parent, cost, own_limit, parent_limit)[0]]
    assert max(fitting) == 2
    allowed, own, parent = reserve(own, parent, 2, own_limit, parent_limit)
    assert (allowed, own, parent) == (True, 6, 12)
    assert reserve(own, parent, 1, own_limit, parent_limit) == (False, 6, 12)
    print("SYS-E05: max request 2, first allowed (6, 12), second denied (6, 12)")

    coverage, missing, duplicates, extra = audit_ids(
        {41, 42, 43, 44, 45}, (41, 42, 42, 45, 46)
    )
    assert (coverage, missing, duplicates, extra) == (Fraction(3, 5), {43, 44}, {42}, {46})
    assert coverage * 100 == 60
    print("SYS-E06: coverage 3/5, missing 43/44, duplicate 42, extra 46")

    with_unknown = (*EXAMPLE, ("未知主体", "读", "索引", 0))
    assert tuple(decide(GRANTS, request) for request in with_unknown) == (
        *EXPECTED, (False, "未知主体"),
    )
    print("SYS-E07: seven decisions match, including unknown subject and the 6/7 boundary")

    seconds = 10 * 60
    raw_bytes = 100 * 260 * seconds
    planned_bytes = raw_bytes + int(Fraction(1, 5) * raw_bytes)
    remaining_bytes = 20 * 1_000_000 - planned_bytes
    assert (seconds, raw_bytes, planned_bytes, remaining_bytes) == (600, 15_600_000, 18_720_000, 1_280_000)
    assert (Fraction(planned_bytes, 1_000_000), Fraction(remaining_bytes, 1_000_000)) == (
        Fraction("18.72"), Fraction("1.28"),
    )
    print("SYS-E08: raw 15,600,000 B, planned 18,720,000 B, remaining 1,280,000 B")

    toy_checks = [(1, 1, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    commit_results = list(map(all, toy_checks))
    assert commit_results == [True, False, False, False]
    assert sum(commit_results) == 1
    print("SYS-E09: commit vector (1, 0, 0, 0); one commit and three denials")

    ids = set(range(1, 9))
    expected_allowed, observed_allowed = {1, 4, 5}, {1, 3, 5, 6}
    excess = observed_allowed - expected_allowed
    denied = expected_allowed - observed_allowed
    matches = ids - (excess | denied)
    assert excess == {3, 6} and denied == {4}
    assert Fraction(len(matches), len(ids)) == Fraction(5, 8)
    print("SYS-E10: extra allows 3/6, extra denial 4, 5/8 matched")

    release_evidence = (
        ("present", "passed", "passed"),
        ("present", "passed", "not run"),
        ("present", "failed", "passed"),
        ("missing", "passed", "passed"),
    )
    required_status = ("present", "passed", "passed")
    statuses = [snapshot == required_status for snapshot in release_evidence]
    gaps = [tuple(i for i, status in enumerate(snapshot) if status != required_status[i])
            for snapshot in release_evidence]
    assert statuses == [True, False, False, False] and gaps == [(), (2,), (1,), (0,)]
    print("SYS-E11: one ready; gaps are application evidence, fix regression, and source record")

    mappings = {
        "P": {"p": {"r", "w"}, "s": {"r"}},
        "Q": {"q": {"r", "w"}, "s": {"r"}},
    }
    page_requests = set(product(mappings, ("p", "q", "s"), ("r", "w")))
    allowed_pages = {
        (process, page, action)
        for process, page, action in page_requests
        if action in mappings[process].get(page, set())
    }
    assert len(allowed_pages) == 6 and len(page_requests) == 12
    assert {request for request in allowed_pages if request[1] == "s"} == {
        ("P", "s", "r"), ("Q", "s", "r"),
    }
    assert not any(("P", "q", action) in allowed_pages for action in ("r", "w"))
    assert not any(("Q", "p", action) in allowed_pages for action in ("r", "w"))
    print("SYS-E12: 6/12 allowed, shared page read-only; peer private pages absent")


if __name__ == "__main__":
    main()
