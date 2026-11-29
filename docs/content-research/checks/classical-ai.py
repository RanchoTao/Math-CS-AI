"""Check the state, rule, planning, and search fixtures in classical-ai.json."""

from collections import deque
from itertools import product
import json
from pathlib import Path


START = ("A", "home")


def exhibit_moves(state, *, allow_drop=True):
    location, box = state
    if location == "A":
        yield "goB", ("B", box), 1
        if box == "home":
            yield "pick", ("A", "held"), 1
    else:
        yield "goA", ("A", box), 1
        if allow_drop and box == "held":
            yield "drop", ("B", "done"), 1


def goal(state):
    return state[1] == "done"


def replay(start, path, neighbors):
    states = [start]
    for action in path:
        allowed = {name: target for name, target, _ in neighbors(states[-1])}
        assert action in allowed, (states[-1], action)
        states.append(allowed[action])
    return states


def breadth_first(start, neighbors, is_goal, key=lambda state: state):
    queue = deque([(start, (), 0)])
    seen = {key(start)}
    expanded = []
    while queue:
        state, path, cost = queue.popleft()
        if is_goal(state):
            return path, cost, expanded
        expanded.append(state)
        for action, target, weight in neighbors(state):
            if key(target) not in seen:
                seen.add(key(target))
                queue.append((target, path + (action,), cost + weight))
    return None, None, expanded


def ordered_search(start, neighbors, is_goal, heuristic):
    waiting = [(start, (), 0)]
    best = {start: 0}
    expanded = []
    while waiting:
        index = min(
            range(len(waiting)),
            key=lambda i: waiting[i][2] + heuristic(waiting[i][0]),
        )
        state, path, cost = waiting.pop(index)
        if best[state] != cost:
            continue
        if is_goal(state):
            return path, cost, expanded
        expanded.append(state)
        for action, target, weight in neighbors(state):
            new_cost = cost + weight
            if target not in best or new_cost < best[target]:
                best[target] = new_cost
                waiting.append((target, path + (action,), new_cost))
    return None, None, expanded


def depth_first_path(graph, start, end):
    stack = [(start, ())]
    seen = set()
    while stack:
        state, path = stack.pop()
        if state == end:
            return path
        if state in seen:
            continue
        seen.add(state)
        for target in reversed(graph[state]):
            stack.append((target, path + (target,)))
    return None


def closure(initial, rules):
    known = set(initial)
    rounds = []
    while True:
        fresh = {head for antecedent, head in rules if antecedent <= known} - known
        if not fresh:
            return known, rounds
        known.update(fresh)
        rounds.append(fresh)


def apply_action(state, pre, add, delete):
    if not pre <= state:
        return None
    return (state - delete) | add


def winning_position(stones):
    return any(
        not winning_position(stones - count)
        for count in (1, 2)
        if count <= stones
    )


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/classical-ai.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, item in enumerate(page["exercises"], 1):
        question, answer, check = item["description"].splitlines()
        assert question.startswith(f"CA-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()

    path, cost, expanded = breadth_first(START, exhibit_moves, goal)
    assert path == ("pick", "goB", "drop") and cost == 3
    assert expanded == [START, ("B", "home"), ("A", "held"), ("B", "held")]
    assert replay(START, path, exhibit_moves) == [
        START, ("A", "held"), ("B", "held"), ("B", "done")
    ]
    print("lesson: layers A/home; B/home,A/held; B/held; B/done; length 3")

    assert "pick" in {name for name, _, _ in exhibit_moves(START)}
    assert "pick" not in {name for name, _, _ in exhibit_moves(("A", "held"))}
    bad_path, _, bad_expanded = breadth_first(START, exhibit_moves, goal, key=lambda s: s[0])
    assert bad_path is None and bad_expanded == [START, ("B", "home")]
    print("CA-E01: location-only keys expand A/home and B/home, then miss the goal")

    graph = {"S": "RG", "R": "P", "G": "T", "P": "Q", "Q": "T", "T": ""}
    bfs, length, expansions = breadth_first(
        "S", lambda s: [(t, t, 1) for t in graph[s]], lambda s: s == "T"
    )
    dfs = depth_first_path(graph, "S", "T")
    assert bfs == ("G", "T") and length == 2 and dfs == ("R", "P", "Q", "T")
    assert expansions == ["S", "R", "G", "P"]
    print("CA-E02: breadth-first S-G-T length 2; depth-first S-R-P-Q-T length 4")

    weighted = {
        "s": [("g", "g", 8), ("a", "a", 2)],
        "a": [("b", "b", 1)],
        "b": [("g", "g", 2)],
        "g": [],
    }
    is_g = lambda state: state == "g"
    p1, c1, _ = breadth_first("s", weighted.__getitem__, is_g)
    p2, c2, ordered = ordered_search("s", weighted.__getitem__, is_g, lambda _: 0)
    assert (p1, c1, p2, c2, ordered) == (("g",), 8, ("a", "b", "g"), 5, ["s", "a", "b"])
    print("CA-E03: direct cost 8; minimum cost 5 via a,b")

    estimate = {"s": 4, "a": 3, "b": 2, "g": 0}
    actual = {"s": 5, "a": 3, "b": 2, "g": 0}
    assert all(0 <= estimate[s] <= actual[s] for s in estimate)
    p3, c3, visit = ordered_search("s", weighted.__getitem__, is_g, estimate.__getitem__)
    assert p3 == p2 and c3 == 5 and visit == ["s", "a", "b"]
    assert [estimate["s"], 2 + estimate["a"], 3 + estimate["b"], 8 + estimate["g"]] == [4, 5, 5, 8]
    estimate["a"] = 10
    bad, bad_cost, _ = ordered_search("s", weighted.__getitem__, is_g, estimate.__getitem__)
    assert 2 + estimate["a"] == 12 and bad == ("g",) and bad_cost == 8
    print("CA-E04: original heuristic returns cost 5; h(a)=10 returns cost 8")

    rules = [({"T", "R"}, "A"), ({"A"}, "P"), ({"P", "Q"}, "N")]
    known, rounds = closure({"T", "R"}, rules)
    assert known == {"T", "R", "A", "P"} and rounds == [{"A"}, {"P"}]
    assert closure({"T", "R", "Q"}, rules) == (
        {"T", "R", "Q", "A", "P", "N"}, [{"A"}, {"P"}, {"N"}]
    )
    print("CA-E05: new facts A,P; adding Q yields A,P,N over three rounds")

    rules = [({"D", "E"}, "F"), ({"F"}, "G"), ({"G"}, "F"), ({"H"}, "J")]
    expected = ({"D", "E", "F", "G"}, [{"F"}, {"G"}])
    assert closure({"D", "E"}, rules) == expected
    assert closure({"D", "E"}, list(reversed(rules))) == expected
    assert closure(set(), rules) == (set(), [])
    print("CA-E06: D,E,F,G; reversed rules agree; unseeded cycle derives nothing")

    models = [
        (form, document, collect)
        for form, document, collect in product((False, True), repeat=3)
        if form and (not (form and document) or collect)
    ]
    assert models == [(True, False, False), (True, False, True), (True, True, True)]
    assert {m[2] for m in models} == {False, True}
    print("CA-E07: P true and Q false permit both truth values of R")

    initial = {"closed", "card"}
    unlock = {"closed", "card"}, {"open"}, {"closed"}
    leave = {"open"}, {"gone"}, set()
    assert apply_action(initial, *leave) is None
    opened = apply_action(initial, *unlock)
    assert opened == {"open", "card"}
    assert apply_action(opened, *leave) == {"open", "card", "gone"}
    assert initial == {"closed", "card"}
    print("CA-E08: leave initially invalid; unlock then leave gives card,gone,open")

    can_open = [({"key", "closed"}, "canOpen")]
    assert closure({"key", "closed"}, can_open)[0] == {"key", "closed", "canOpen"}
    assert apply_action({"key", "closed"}, {"key", "closed"}, {"open"}, {"closed"}) == {
        "key", "open"
    }
    print("CA-E09: inference yields canOpen; execution yields open and removes closed")

    ok = breadth_first(START, exhibit_moves, goal)
    no_drop = lambda s: exhibit_moves(s, allow_drop=False)
    blocked = breadth_first(START, no_drop, goal)
    assert ok[:2] == (("pick", "goB", "drop"), 3)
    assert blocked == (None, None, [START, ("B", "home"), ("A", "held"), ("B", "held")])
    print("CA-E10: successful plan length 3; disabled drop exhausts four states")

    estimate = {("A", "home"): 3, ("B", "home"): 4,
                ("A", "held"): 2, ("B", "held"): 1}
    outcomes = []
    for state in (START, ("B", "home")):
        blind = ordered_search(state, exhibit_moves, goal, lambda s: 0)
        guided = ordered_search(state, exhibit_moves, goal, lambda s: estimate.get(s, 0))
        assert blind[0] == guided[0]
        outcomes.append(((blind[1], len(blind[2])), (guided[1], len(guided[2]))))
    assert outcomes == [((3, 4), (3, 3)), ((4, 4), (4, 4))]
    print("CA-E11: (cost, expansions) A/home (3,4)->(3,3); B/home (4,4)->(4,4)")

    assignments = [(a, b) for a, b in product(("AM", "PM"), repeat=2) if a != b]
    assert assignments == [("AM", "PM"), ("PM", "AM")]
    assert winning_position(2) and not winning_position(3)
    print("CA-E12: two assignments; two stones winning, three losing")

    start_b = ("B", "home")
    project, cost, _ = breadth_first(start_b, exhibit_moves, goal)
    assert project == ("goA", "pick", "goB", "drop") and cost == 4
    assert replay(start_b, project, exhibit_moves) == [
        start_b, START, ("A", "held"), ("B", "held"), ("B", "done")
    ]
    blocked = breadth_first(start_b, no_drop, goal)
    assert blocked[0] is None and len(blocked[2]) == 4
    print("project: B/home uses 4 actions; disabled drop is impossible")


if __name__ == "__main__":
    main()
