"""Recompute the transaction-systems example and exercises locally."""

import sqlite3
from contextlib import closing
from dataclasses import dataclass
from itertools import combinations, permutations
from pathlib import Path
from platform import python_version
from tempfile import TemporaryDirectory


def conflict_edges(schedule):
    edges = set()
    for (ta, op_a, item_a), (tb, op_b, item_b) in combinations(schedule, 2):
        if ta != tb and item_a == item_b and "W" in (op_a, op_b):
            edges.add((ta, tb))
    return edges


def compatible_orders(nodes, edges):
    orders = []
    for order in permutations(nodes):
        rank = {node: index for index, node in enumerate(order)}
        if all(rank[a] < rank[b] for a, b in edges):
            orders.append(order)
    return orders


def blocking_owners(locks, actor, item, mode):
    return {
        owner for (owner, obj), held in locks.items()
        if owner != actor and obj == item and "X" in (held, mode)
    }


def main_lock_trace():
    # The integers are event positions, so requests can be distinguished from grants.
    events = [
        ("grant", 1, "A", "X"), ("grant", 2, "B", "X"),
        ("write", 1, "A", 7), ("write", 2, "B", 12),
        ("request", 3, "A", "S"), ("commit", 1, None, None),
        ("grant", 3, "A", "S"), ("read", 3, "A", None),
        ("request", 3, "B", "S"), ("commit", 2, None, None),
        ("grant", 3, "B", "S"), ("read", 3, "B", None),
        ("commit", 3, None, None),
    ]
    values = {"A": 5, "B": 9}
    locks, lock_points, waits, reads, schedule = {}, {}, [], [], []
    for step, (event, tx, item, value) in enumerate(events, 1):
        if event == "grant":
            assert not blocking_owners(locks, tx, item, value)
            locks[tx, item] = value
            lock_points[tx] = step
        elif event == "request":
            owners = blocking_owners(locks, tx, item, value)
            assert owners
            waits.extend((step, tx, owner) for owner in sorted(owners))
        elif event == "commit":
            locks = {key: mode for key, mode in locks.items() if key[0] != tx}
        elif event == "write":
            assert locks[tx, item] == "X"
            values[item] = value
            schedule.append((tx, "W", item))
        elif event == "read":
            assert locks[tx, item] in {"S", "X"}
            reads.append(values[item])
            schedule.append((tx, "R", item))
    edges = conflict_edges(schedule)
    assert waits == [(5, 3, 1), (9, 3, 2)]
    assert lock_points == {1: 1, 2: 2, 3: 11} and reads == [7, 12]
    assert edges == {(1, 3), (2, 3)}
    orders = compatible_orders((1, 2, 3), edges)
    assert orders == [(1, 2, 3), (2, 1, 3)]
    assert all(lock_points[a] < lock_points[b] for a, b in edges)
    assert not locks
    return waits, lock_points, reads, orders


def read_before_or_after_abort(rigorous):
    committed_value = 3
    locks = {(1, "x"): "X"}
    data = 8
    if not rigorous:
        del locks[1, "x"]
    wait = bool(blocking_owners(locks, 2, "x", "S"))
    early_read = None if wait else data
    data = committed_value
    locks.pop((1, "x"), None)
    assert not blocking_owners(locks, 2, "x", "S")
    return (data if wait else early_read), data, not wait


def wait_for_edges(locks, requests):
    return {
        (actor, owner)
        for actor, (item, mode) in requests.items()
        for owner in blocking_owners(locks, actor, item, mode)
    }


def turn_off(values, tx):
    """Use the other light as a condition for a candidate write."""
    own, other = (("X", "Y") if tx == 1 else ("Y", "X"))
    return {own: 0} if values[other] else {}


@dataclass(frozen=True)
class Log:
    lsn: int
    tx: str
    kind: str
    page: str = ""
    field: str = ""
    before: int = 0
    after: int = 0
    prev: int = 0


def copy_pages(pages):
    return {page: (lsn, fields.copy()) for page, (lsn, fields) in pages.items()}


def apply_image(pages, record):
    _, fields = pages[record.page]
    fields[record.field] = record.after
    pages[record.page] = record.lsn, fields


def redo(log, pages, dirty_pages):
    """Redo only applicable update and compensation images."""
    current = copy_pages(pages)
    reapplied = []
    start = min(dirty_pages.values())
    for rec in log:
        if rec.lsn < start or rec.kind not in {"update", "clr"}:
            continue
        if rec.page not in dirty_pages or rec.lsn < dirty_pages[rec.page]:
            continue
        if current[rec.page][0] >= rec.lsn:
            continue
        apply_image(current, rec)
        reapplied.append(rec.lsn)
    return current, reapplied


def undo_one_transaction(log, pages, tx):
    """Follow an update or CLR chain in the single-loser teaching case."""
    current = copy_pages(pages)
    by_lsn = {rec.lsn: rec for rec in log}
    next_log_lsn = max(by_lsn) + 10
    to_undo = max(rec.lsn for rec in log if rec.tx == tx)
    old_updates = []
    new_clrs = []
    while to_undo:
        rec = by_lsn[to_undo]
        if rec.kind == "clr":
            # In this small representation prev stores the CLR's undoNextLSN.
            to_undo = rec.prev
            continue
        assert rec.kind == "update"
        old_updates.append(rec.lsn)
        clr = Log(next_log_lsn, tx, "clr", rec.page, rec.field, after=rec.before, prev=rec.prev)
        new_clrs.append(clr)
        apply_image(current, clr)
        next_log_lsn += 10
        to_undo = rec.prev
    return current, old_updates, new_clrs


def values_xyz(pages):
    return pages["P"][1]["x"], pages["P"][1]["y"], pages["Q"][1]["z"]


def sqlite_snapshot():
    with TemporaryDirectory(prefix="atlas-tx-") as temporary:
        path = Path(temporary) / "toy.sqlite"
        with closing(sqlite3.connect(path, isolation_level=None, timeout=2)) as writer:
            mode = writer.execute("PRAGMA journal_mode=WAL").fetchone()[0]
            assert mode == "wal"
            writer.execute("CREATE TABLE case_data(x INTEGER NOT NULL)")
            writer.execute("INSERT INTO case_data VALUES (15)")
            with closing(sqlite3.connect(path, isolation_level=None, timeout=2)) as reader:
                reader.execute("BEGIN")
                original = reader.execute("SELECT x FROM case_data").fetchone()[0]
                writer.execute("BEGIN")
                writer.execute("UPDATE case_data SET x=29")
                writer.execute("COMMIT")
                same = reader.execute("SELECT x FROM case_data").fetchone()[0]
                reader.execute("COMMIT")
                fresh = reader.execute("SELECT x FROM case_data").fetchone()[0]
                assert (original, same, fresh) == (15, 15, 29)
                return mode, (original, same, fresh)


def main():
    print("Python", python_version())
    print("主例", *main_lock_trace())

    a, b, moved = 7, 5, 3
    commit = (a - moved, b + moved)
    abort = (a, b)
    partial = (a - moved, b)
    assert commit == (4, 8) and abort == (7, 5) and partial == (4, 5)
    assert sum(commit) == sum(abort) == 12 and sum(partial) == 9
    print("TX-E01", commit, abort, "部分状态合计", sum(partial))

    steps = [(1, "R", "x"), (2, "R", "x"), (1, "W", "y"), (3, "R", "y"),
             (2, "W", "x"), (2, "W", "z"), (3, "R", "z")]
    edges = conflict_edges(steps)
    assert edges == {(1, 2), (1, 3), (2, 3)}
    orders = compatible_orders((1, 2, 3), edges)
    assert orders == [(1, 2, 3)]
    print("TX-E02", sorted(edges), orders)

    cycle = conflict_edges([(1, "R", "u"), (2, "R", "v"), (1, "W", "v"), (2, "W", "u")])
    assert cycle == {(1, 2), (2, 1)} and not compatible_orders((1, 2), cycle)
    print("TX-E03", sorted(cycle), "无顺序")

    early = read_before_or_after_abort(False)
    waited = read_before_or_after_abort(True)
    assert early == (8, 3, True) and waited == (3, 3, False)
    print("TX-E04", early, waited, "末项为是否需要连带撤销")

    locks = {(1, "A"): "X", (2, "B"): "X", (3, "C"): "X"}
    requests = {1: ("B", "X"), 2: ("C", "X"), 3: ("A", "X")}
    before = wait_for_edges(locks, requests)
    assert before == {(1, 2), (2, 3), (3, 1)}
    del locks[3, "C"]
    del requests[3]
    assert not blocking_owners(locks, 2, *requests[2])
    del requests[2]
    locks[2, "C"] = "X"
    after_abort = wait_for_edges(locks, requests)
    assert after_abort == {(1, 2)}
    locks = {key: mode for key, mode in locks.items() if key[0] != 2}
    assert not blocking_owners(locks, 1, *requests[1])
    assert not wait_for_edges(locks, requests)
    print("TX-E05", sorted(before), "等待边", len(before), len(after_abort), 0)

    first_snapshot = {"x": 10}
    later_commits = {"x": 20}
    read_committed = (first_snapshot["x"], later_commits["x"])
    repeatable_read = (first_snapshot["x"], first_snapshot["x"])
    assert (read_committed, repeatable_read) == ((10, 20), (10, 10))
    print("TX-E06", read_committed, repeatable_read)

    initial_lights = {"X": 1, "Y": 1}
    first_changes, second_changes = (turn_off(initial_lights, tx) for tx in (1, 2))
    assert first_changes.keys().isdisjoint(second_changes)
    concurrent = {**initial_lights, **first_changes, **second_changes}
    serial_outputs = []
    for order in ((1, 2), (2, 1)):
        state = initial_lights.copy()
        for tx in order:
            state.update(turn_off(state, tx))
        serial_outputs.append(tuple(state.values()))
    assert tuple(concurrent.values()) == (0, 0) and sum(concurrent.values()) == 0
    assert serial_outputs == [(0, 1), (1, 0)]
    print("TX-E07", tuple(concurrent.values()), serial_outputs)

    page_lsns = {"P": 30, "Q": 40, "R": 50}
    flushed = 40
    writable = [page for page, lsn in page_lsns.items() if lsn <= flushed]
    commit_lsn = 60
    assert writable == ["P", "Q"]
    assert min(lsn for lsn in range(40, 61) if page_lsns["R"] <= lsn) == 50
    assert min(lsn for lsn in range(40, 61) if commit_lsn <= lsn) == 60
    print("TX-E08", writable, "R 等至 50，确认提交等至 60")

    log = [
        Log(10, "T1", "update", "P", "x", 0, 4),
        Log(20, "T1", "commit", prev=10),
        Log(30, "T2", "update", "P", "x", 4, 9),
        Log(40, "T2", "update", "P", "y", 8, 6, 30),
        Log(50, "T3", "update", "Q", "z", 1, 7),
        Log(60, "T3", "commit", prev=50),
    ]
    committed = {rec.tx for rec in log if rec.kind == "commit"}
    losers = {rec.tx for rec in log} - committed
    assert committed == {"T1", "T3"} and losers == {"T2"}
    disk = {"P": (30, {"x": 9, "y": 8}), "Q": (0, {"z": 1})}
    dirty = {"P": 10, "Q": 50}
    after_redo, applied = redo(log, disk, dirty)
    final, undone, new_records = undo_one_transaction(log, after_redo, "T2")
    assert applied == [40, 50] and values_xyz(after_redo) == (9, 6, 7)
    assert undone == [40, 30] and values_xyz(final) == (4, 8, 7)
    assert [item.lsn for item in new_records] == [70, 80]
    print("TX-E09", sorted(committed), sorted(losers), applied, undone, values_xyz(final))

    first_clr = new_records[0]
    assert (first_clr.lsn, first_clr.field, first_clr.after, first_clr.prev) == (70, "y", 8, 30)
    resumed_log = [*log, first_clr]
    after_second_redo, applied_again = redo(resumed_log, after_redo, dirty)
    assert applied_again == [70] and after_second_redo["P"][0] == 70
    final_again, undone_again, new_records_again = undo_one_transaction(
        resumed_log, after_second_redo, "T2"
    )
    assert undone_again == [30] and values_xyz(final_again) == (4, 8, 7)
    assert new_records_again == [new_records[1]]
    persisted = [*resumed_log, *new_records_again]
    durable_final, redundant_redos = redo(persisted, final_again, dirty)
    assert not redundant_redos and durable_final == final_again
    print("TX-E10", applied_again, undone_again, values_xyz(final_again))

    checkpoint = 80
    dirty = {"P": 35, "Q": 65, "R": 105}
    disk = {page: (lsn, {"v": value}) for page, lsn, value in (("P", 95, 12), ("Q", 55, 3), ("R", 0, 0))}
    updates = [
        Log(35, "U1", "update", "P", "v", 2, 11),
        Log(65, "U2", "update", "Q", "v", 3, 8),
        Log(95, "U3", "update", "P", "v", 11, 12),
        Log(105, "U4", "update", "R", "v", 0, 1),
    ]
    result, applied = redo(updates, disk, dirty)
    assert min(dirty.values()) == 35 < checkpoint and applied == [65, 105]
    assert {key: val[0] for key, val in result.items()} == {"P": 95, "Q": 65, "R": 105}
    print("TX-E11", "扫描起点", min(dirty.values()), "重做", applied)

    print("TX-E12", "SQLite", sqlite3.sqlite_version, *sqlite_snapshot())


if __name__ == "__main__":
    main()
