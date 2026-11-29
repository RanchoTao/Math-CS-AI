"""Reproducible local checks for the software-architecture lesson."""

from collections import Counter
from contextlib import closing
from fractions import Fraction
from heapq import heapify, heapreplace
from math import ceil
import sqlite3


def check(name, actual, expected):
    assert actual == expected, f"{name}: got {actual!r}, expected {expected!r}"
    print(f"{name}: {actual}")


def receipt_finishes(count, workers, committed_at, duration):
    availability = [committed_at] * workers
    heapify(availability)
    finishes = []
    for _ in range(count):
        finish = availability[0] + duration
        heapreplace(availability, finish)
        finishes.append(finish)
    return finishes


def finishes_formula(count, workers, committed_at, duration):
    return committed_at + ceil(Fraction(count, workers)) * duration


def check_worked_example():
    requests, base, extra, duration = 9, 24, 6, 112
    synchronous = base + duration
    acknowledge = base + extra
    with_three = receipt_finishes(requests, 3, acknowledge, duration)
    with_two = receipt_finishes(requests, 2, acknowledge, duration)
    check("lesson synchronous acknowledgment and final receipt",
          (synchronous, synchronous), (136, 136))
    check("lesson asynchronous acknowledgment", acknowledge, 30)
    check("lesson three-worker finishes", with_three, [142, 142, 142, 254, 254, 254, 366, 366, 366])
    check("lesson two-worker finishes", with_two, [142, 142, 254, 254, 366, 366, 478, 478, 590])
    phases = [(synchronous, synchronous), (acknowledge, max(with_three)), (acknowledge, max(with_two))]
    check("lesson acknowledgment and final-receipt targets for synchronous, 3, and 2 workers",
          [(ack <= 65, end <= 370) for ack, end in phases],
          [(False, True), (True, True), (True, False)])
    assert max(with_three) == finishes_formula(requests, 3, acknowledge, duration)
    assert max(with_two) == finishes_formula(requests, 2, acknowledge, duration)


def check_scenarios():
    latency = (35, 54, 65, 81, 48, 62)
    eligible = [index for index, value in enumerate(latency, 1) if value <= 65]
    check("SA-E01 matching requests, qualification fraction and pass",
          (eligible, Fraction(len(eligible), len(latency)), len(eligible) >= 5),
          ([1, 2, 3, 5, 6], Fraction(5, 6), True))

    options = {
        "A": (120, 160, 2), "B": (52, 330, 4), "C": (49, 460, 9), "D": (60, 380, 6)
    }
    qualified = [name for name, (ack, final, _) in options.items() if ack <= 65 and final <= 400]
    b_better_than_d = all(b < d for b, d in zip(options["B"], options["D"]))
    delta = tuple(b - a for a, b in zip(options["A"], options["B"]))
    check("SA-E02 feasible options, dominance and change from A to B",
          (qualified, b_better_than_d, delta), (["B", "D"], True, (-68, 170, 2)))

    requests, acknowledge, duration, deadline = 14, 30 + 5, 70, 295
    initial = max(receipt_finishes(requests, 4, acknowledge, duration))
    rounds_available = (deadline - acknowledge) // duration
    minimum_workers = ceil(Fraction(requests, rounds_available))
    candidate = max(receipt_finishes(requests, minimum_workers, acknowledge, duration))
    check("SA-E03 acknowledgment, 4-worker time, deadline remaining, rounds, minimum and tail",
          (acknowledge, initial, deadline - acknowledge, rounds_available, minimum_workers, candidate),
          (35, 315, 260, 3, 5, 245))
    assert initial == finishes_formula(requests, 4, acknowledge, duration)
    assert all(max(receipt_finishes(requests, n, acknowledge, duration)) > deadline
               for n in range(1, minimum_workers))
    assert candidate <= deadline


def find_cycle(edges):
    children = {}
    for source, target in edges:
        children.setdefault(source, set()).add(target)

    def walk(node, active):
        if node in active:
            return tuple(active[active.index(node):] + [node])
        for target in sorted(children.get(node, ())):
            cycle = walk(target, active + [node])
            if cycle:
                return cycle
        return ()

    for source in sorted(children):
        cycle = walk(source, [])
        if cycle:
            return cycle
    return ()


def parse_event(event, newer=False):
    if not {"event_id", "booking_id"} <= event.keys():
        return False, None
    return True, event.get("locale", "zh") if newer else None


def check_boundaries():
    allowed = {
        ("UI", "Booking"), ("Booking", "Store"),
        ("Notifier", "EventReader"), ("EventReader", "Store"),
    }
    changed = allowed | {("UI", "Store"), ("Notifier", "UI"), ("Store", "Booking")}
    violations = changed - allowed
    check("SA-E04 violations and dependency cycle",
          (sorted(violations), find_cycle(changed)),
          ([("Notifier", "UI"), ("Store", "Booking"), ("UI", "Store")],
           ("Booking", "Store", "Booking")))
    assert not find_cycle(allowed)

    events = [
        {"event_id": "a", "booking_id": 1},
        {"event_id": "b", "booking_id": 2, "locale": "en"},
        {"event_id": "c", "locale": "en"},
    ]
    old = [parse_event(event)[0] for event in events]
    new = [parse_event(event, newer=True) for event in events]
    acceptance = Fraction(sum(old), len(events)), Fraction(sum(ok for ok, _ in new), len(events))
    check("SA-E05 old and new compatibility, selected languages, and rates",
          (old, new, acceptance),
          ([True, True, False], [(True, "zh"), (True, "en"), (False, None)],
           (Fraction(2, 3), Fraction(2, 3))))


def database_state(stop_after, bundled):
    with closing(sqlite3.connect(":memory:", isolation_level=None)) as database:
        database.execute("CREATE TABLE booking (id INTEGER PRIMARY KEY)")
        database.execute("CREATE TABLE outbox (id INTEGER PRIMARY KEY)")
        if bundled:
            database.execute("BEGIN")
        if stop_after >= 1:
            database.execute("INSERT INTO booking (id) VALUES (1)")
        if stop_after == 2:
            database.execute("INSERT INTO outbox (id) VALUES (1)")
        if bundled:
            if stop_after == 2:
                database.commit()
            else:
                database.rollback()
        booked = database.execute("SELECT count(*) FROM booking").fetchone()[0]
        pending = database.execute("SELECT count(*) FROM outbox").fetchone()[0]
        return booked, pending


def consume_batch(batch, seen, totals):
    for event_id, room in batch:
        if event_id not in seen:
            totals[room] += 1
            seen.add(event_id)


def check_outbox():
    separate = [database_state(point, False) for point in range(3)]
    bundled = [database_state(point, True) for point in range(3)]
    check("SA-E06 persisted states at three points and number of distinct states",
          (separate, bundled, len(set(separate)), len(set(bundled))),
          ([(0, 0), (1, 0), (1, 1)], [(0, 0), (0, 0), (1, 1)], 3, 2))

    batch = [("e1", "A"), ("e2", "B"), ("e1", "A"), ("e3", "A"), ("e2", "B"), ("e3", "A")]
    seen, totals = set(), Counter()
    consume_batch(batch, seen, totals)
    check("SA-E07 processed, skipped, and per-room totals",
          (len(seen), len(batch) - len(seen), dict(totals)), (3, 3, {"A": 2, "B": 1}))
    consume_batch(batch, seen, totals)
    check("SA-E07 replay leaves logical effects unchanged", dict(totals), {"A": 2, "B": 1})


def check_change():
    paths = {
        "shared": {"UI": "App", "Booking": "App", "Notifier": "App", "BookingDB": "DB1"},
        "separate": {"UI": "App", "Booking": "App", "Notifier": "Notify",
                     "BookingDB": "DB1", "NotifyDB": "DB2"},
    }
    common = [("UI", "Booking"), ("Booking", "BookingDB"), ("Booking", "Notifier")]
    calls = {"shared": common, "separate": common + [("Notifier", "NotifyDB")]}
    remote = [sum(layout[src] != layout[dst] for src, dst in calls[variant])
              for variant, layout in paths.items()]
    overhead = [count * 12 for count in remote]
    check("SA-E08 remote transitions, total overheads and difference",
          (remote, overhead, overhead[1] - overhead[0]), ([1, 3], [12, 36], 24))

    old, new = set(range(1, 141)), set(range(136, 151))
    universe = set(range(1, 151))
    check("SA-E09 original unique coverage, overlap, and total sends",
          (len(old | new), sorted(old & new), len(old) + len(new)),
          (150, [136, 137, 138, 139, 140], 155))
    revised = universe - new
    check("SA-E09 single-sender routing, new ratio and total sends",
          (len(revised), len(revised | new), len(revised & new),
           Fraction(len(new), len(universe)), len(revised) + len(new)),
          (135, 150, 0, Fraction(1, 10), 150))

    waiting = 0
    finished, backlog = [], []
    for new_count in (7, 7, 1, 0):
        waiting += new_count
        served = min(waiting, 5)
        waiting -= served
        finished.append(served)
        backlog.append(waiting)
    check("SA-E10 completions, backlogs, maximum end backlog, and first empty end",
          (finished, backlog, max(backlog), backlog.index(0) + 1), ([5, 5, 5, 0], [2, 4, 0, 0], 4, 3))

    hours = [sum((2, 3, 4)), sum((2, 3))]
    accepts_old = parse_event({"event_id": "n", "booking_id": 4, "locale": "en"})[0]
    check("SA-E11 estimated hours, savings and eligible options under the given contract",
          (hours, hours[0] - hours[1], [h <= 6 and accepts_old for h in hours]),
          ([9, 5], 4, [False, True]))


def evaluate(values, deadline):
    percentile_rank = ceil(Fraction(95, 100) * len(values))
    qualified = sum(value <= deadline for value in values)
    return (percentile_rank, sorted(values)[percentile_rank - 1],
            qualified, Fraction(qualified, len(values)))


def check_replay():
    old = [[90] * 20, [200] * 20]
    new = [[56] * 19 + [130], [350] * 18 + [420] * 2]
    statistics = [[evaluate(values, deadline) for values, deadline in zip(version, (65, 370))]
                  for version in (old, new)]
    check("SA-E12 rank, percentile, qualified count and fraction for both outcomes",
          statistics,
          [[(19, 90, 0, 0), (19, 200, 20, 1)],
           [(19, 56, 19, Fraction(19, 20)), (19, 420, 18, Fraction(9, 10))]])
    gate = [all(row[3] >= Fraction(19, 20) for row in version) for version in statistics]
    check("SA-E12 gates and number of additional qualifying receipts needed for new variant",
          (gate, statistics[1][1][0] - statistics[1][1][2]), ([False, False], 1))


def main():
    check_worked_example()
    check_scenarios()
    check_boundaries()
    check_outbox()
    check_change()
    check_replay()


if __name__ == "__main__":
    main()
