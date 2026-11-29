"""Run exact checks on the lesson and its twelve synthetic exercises."""

from fractions import Fraction
from math import ceil, floor
from statistics import median


def totals(ledger):
    return tuple(sum(vector[axis] for vector in ledger.values()) for axis in range(2))


def step(ledger, capacity, event, identifier, request=None):
    if event == "release":
        return ledger.pop(identifier, None) is not None
    if event != "admit":
        raise ValueError("unrecognized event")
    if request is None or len(request) != 2 or any(value < 0 for value in request):
        raise ValueError("request must have two nonnegative coordinates")
    if identifier in ledger:
        return False
    proposed = tuple(used + extra for used, extra in zip(totals(ledger), request))
    if any(used > limit for used, limit in zip(proposed, capacity)):
        return False
    ledger[identifier] = request
    return True


def run_trace(capacity, events):
    ledger = {}
    trace = []
    for event in events:
        initial = dict(ledger)
        changed = step(ledger, capacity, *event)
        used = totals(ledger)
        assert all(0 <= amount <= limit for amount, limit in zip(used, capacity))
        assert changed or ledger == initial
        trace.append((changed, used))
    return ledger, trace


def apply_layers(layers):
    files = {}
    for layer in layers:
        for name, value in layer.items():
            if value is None:
                files.pop(name, None)
            else:
                files[name] = value
    return files


def lifecycle(events):
    allowed = {
        ("absent", "create"): "created",
        ("created", "start"): "running",
        ("running", "exit"): "stopped",
        ("stopped", "delete"): "absent",
    }
    state = "absent"
    history = []
    for event in events:
        if event == "query":
            success = state != "absent"
        else:
            success = (state, event) in allowed
            state = allowed.get((state, event), state)
        history.append((success, state))
    return history


def main():
    capacity = (8, 16)
    events = [
        ("admit", "A", (3, 6)),
        ("admit", "B", (2, 5)),
        ("admit", "C", (4, 3)),
        ("admit", "D", (2, 4)),
        ("release", "B"),
        ("admit", "E", (3, 6)),
    ]
    ledger, trace = run_trace(capacity, events)
    assert trace == [
        (True, (3, 6)), (True, (5, 11)), (False, (5, 11)),
        (True, (7, 15)), (True, (5, 10)), (True, (8, 16)),
    ]
    rejected_candidate = tuple(a + b for a, b in zip(trace[1][1], events[2][2]))
    assert rejected_candidate == (9, 14)
    assert sorted(ledger) == ["A", "D", "E"]
    assert tuple(limit - used for limit, used in zip(capacity, totals(ledger))) == (0, 0)
    print("Example: totals 3/6, 5/11, 5/11, 7/15, 5/10, 8/16; C rejected, no remaining capacity")

    under_vms = dict(zip("ABCDE", ("alpha", "alpha", "alpha", "beta", "beta")))
    on_host = dict.fromkeys("ABCDE", "host")
    assert len(set(under_vms.values())) == 2 and len(set(on_host.values())) == 1
    assert sorted(k for k, kernel in under_vms.items() if kernel == "alpha") == ["A", "B", "C"]
    assert sorted(k for k, kernel in under_vms.items() if kernel == "beta") == ["D", "E"]
    print("VC-E01: two guest kernels (3 + 2 containers) or one shared host kernel")

    left = {1: 101, 2: 102}
    right = {1: 211, 2: 212}
    host = set(left.values()) | set(right.values())
    assert (len(left), len(right), len(host)) == (2, 2, 4)
    assert left[1] != right[1]
    assert 300 + 500 == 800 and 1024 - (300 + 500) == 224
    print("VC-E02: two local records each, four host records, 224 MiB remaining")

    first = {"app": 1, "note": "old"}
    second = {"app": 2, "cfg": "p"}
    third = {"note": None, "cfg": "q"}
    forward = apply_layers([first, second, third])
    reversed_upper = apply_layers([first, third, second])
    assert forward == {"app": 2, "cfg": "q"}
    assert reversed_upper == {"app": 2, "cfg": "p"}
    assert first == {"app": 1, "note": "old"}
    print("VC-E03: A-B-C yields app 2 and cfg q; A-C-B yields app 2 and cfg p")

    sizes = {"J": 28, "K": 17, "L": 9, "P": 11}
    image_m, image_n = ("J", "K", "L"), ("J", "P", "L")
    total_m, total_n = (sum(sizes[layer] for layer in image) for image in (image_m, image_n))
    required = set(image_m) | set(image_n)
    independent = total_m + total_n
    unique = sum(sizes[layer] for layer in required)
    additional = sum(sizes[layer] for layer in required - {"J", "P"})
    assert (total_m, total_n, independent, unique, independent - unique, additional) == (
        54, 48, 102, 65, 37, 26,
    )
    print("VC-E04: uncached per-image 54 + 48 MiB; deduplicated 65, saves 37; cached transfer 26")

    state_history = lifecycle(["start", "create", "start", "exit", "start", "delete", "query"])
    assert state_history == [
        (False, "absent"), (True, "created"), (True, "running"), (True, "stopped"),
        (False, "stopped"), (True, "absent"), (False, "absent"),
    ]
    assert sum(not success for success, _ in state_history) == 3
    print("VC-E05: absent, created, running, stopped, stopped, absent, absent; three errors")

    image = {"template": 10}
    storage = {}
    writable = {}
    writable["template"] = 20
    writable["temp"] = 3
    storage["rows"] = 4
    old_visible = image | writable
    assert (old_visible["template"], old_visible["temp"], storage["rows"]) == (20, 3, 4)
    writable = {}
    new_visible = image | writable
    assert (new_visible["template"], new_visible.get("temp"), storage["rows"]) == (10, None, 4)
    print("VC-E06: replacement sees template 10, no temp entry, external rows 4")

    ledger, trace = run_trace((6, 9), [
        ("admit", "A", (2, 5)), ("admit", "B", (3, 4)), ("admit", "C", (1, 1)),
        ("release", "B"), ("admit", "A", (0, 1)), ("release", "X"),
    ])
    assert trace == [
        (True, (2, 5)), (True, (5, 9)), (False, (5, 9)),
        (True, (2, 5)), (False, (2, 5)), (False, (2, 5)),
    ]
    assert ledger == {"A": (2, 5)}
    print("VC-E07: modified (1, 1, 0, 1, 0, 0); final (2, 5), only A")

    large = [("admit", "L", (6, 10))]
    small = [("admit", name, (2, 3)) for name in ("S1", "S2", "S3")]
    large_first, large_trace = run_trace((6, 10), large + small)
    small_first, small_trace = run_trace((6, 10), small + large)
    assert list(large_first) == ["L"] and totals(large_first) == (6, 10)
    assert list(small_first) == ["S1", "S2", "S3"] and totals(small_first) == (6, 9)
    assert [row[1] for row in small_trace[:3]] == [(2, 3), (4, 6), (6, 9)]
    assert sum(result for result, _ in large_trace) == 1
    print("VC-E08: large-first accepts 1 (6, 10); small-first accepts 3 (6, 9)")

    requests = {"first": (600, 384), "second": (400, 512)}
    capacity = (1000, 1024)
    used = totals(requests)
    new = (100, 128)
    proposed = tuple(a + b for a, b in zip(used, new))
    assert used == (1000, 896) and proposed == (1100, 1024)
    assert 640 + 768 == 1408 and all(a < b for a, b in zip((200, 320), used))
    assert not step(requests, capacity, "admit", "third", new)
    assert totals(requests) == used
    print("VC-E09: requests 1000 mCPU/896 MiB, memory limits 1408 MiB; new CPU 1100 mCPU fails")

    desired = 5
    max_unavailable = floor(Fraction(20, 100) * desired)
    max_surge = ceil(Fraction(25, 100) * desired)
    assert (max_unavailable, desired - max_unavailable, max_surge, desired + max_surge) == (1, 4, 2, 7)
    replica_request = (1, 2)
    ledger = {f"old-{i}": replica_request for i in range(desired)}
    assert tuple((desired + max_surge) * need for need in replica_request) == (7, 14)
    assert step(ledger, (6, 12), "admit", "new-0", replica_request) and totals(ledger) == (6, 12)
    assert not step(ledger, (6, 12), "admit", "new-1", replica_request)
    assert step(ledger, (6, 12), "release", "old-0") and totals(ledger) == (5, 10)
    print("VC-E10: min available 4, surge 2, plan limit 7, resource budget reaches 6 replicas")

    desired = 3
    states = [(2, 1), (1, 1), (1, 2)]
    required = [max(0, desired - (ready + starting)) for ready, starting in states]
    assert required == [0, 1, 0] and states[-1][0] == 1
    print("VC-E11: creation counts 0, 1, 0; after admission one ready and two starting")

    virtual_machine = (122, 116, 128, 120, 124)
    container = (111, 115, 116, 112, 114)
    differences = tuple(a - b for a, b in zip(virtual_machine, container))
    assert differences == (11, 1, 12, 8, 10) and median(differences) == 10
    assert (median(virtual_machine), median(container)) == (122, 114)
    assert median(virtual_machine) - median(container) == 8
    print("VC-E12: paired median difference 10 ms; difference of medians 8 ms")


if __name__ == "__main__":
    main()
