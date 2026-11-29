"""Replay the archive plans and verify the planning exercise fixtures."""

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from heapq import heappop, heappush
from itertools import combinations, count
from math import inf


def facts(symbols):
    return frozenset(symbols)


@dataclass(frozen=True)
class Action:
    name: str
    pre: frozenset
    add: frozenset
    delete: frozenset
    cost: int = 1

    def apply(self, state):
        if self.pre <= state:
            return (state - self.delete) | self.add
        return None

    def regress(self, goal):
        if self.delete & goal:
            return None
        return self.pre | (goal - self.add)

    def relaxed(self):
        return Action(self.name, self.pre, self.add, frozenset(), self.cost)


INITIAL = facts("DF")
GOAL = facts("CR")
ACTIONS = (
    Action("封装", facts("DF"), facts("P"), facts("DF")),
    Action("贴号", facts("P"), facts("L"), facts("")),
    Action("入柜", facts("PL"), facts("C"), facts("P")),
    Action("登记", facts("C"), facts("R"), facts("")),
)


def replay(start, actions):
    state = start
    states = [start]
    for action in actions:
        state = action.apply(state)
        if state is None:
            return states, action.name
        states.append(state)
    return states, None


def breadth_first(start, goal, actions):
    queue = deque([(start, ())])
    seen = {start}
    while queue:
        state, path = queue.popleft()
        if goal <= state:
            return path, len(seen)
        for action in actions:
            child = action.apply(state)
            if child is not None and child not in seen:
                seen.add(child)
                queue.append((child, (*path, action)))
    return None, len(seen)


def best_first(start, goal, actions, heuristic):
    order = count()
    queue = [(heuristic(start), next(order), 0, start, ())]
    best = {start: 0}
    pops = 0
    while queue:
        _, _, cost, state, path = heappop(queue)
        if cost != best[state]:
            continue
        pops += 1
        if goal <= state:
            return cost, path, pops
        for action in actions:
            child = action.apply(state)
            if child is None:
                continue
            child_cost = cost + action.cost
            if child_cost < best.get(child, inf):
                best[child] = child_cost
                heappush(
                    queue,
                    (child_cost + heuristic(child), next(order), child_cost, child, (*path, action)),
                )
    return inf, None, pops


def relaxed_costs(state, actions, aggregate):
    atoms = set(state)
    for action in actions:
        atoms.update(action.pre | action.add | action.delete)
    costs = {atom: 0 if atom in state else inf for atom in atoms}
    changed = True
    while changed:
        changed = False
        for action in actions:
            pre_cost = aggregate([costs[atom] for atom in action.pre])
            bound = pre_cost + action.cost
            for atom in action.add:
                if bound < costs[atom]:
                    costs[atom] = bound
                    changed = True
    return costs


def h_max(state, goal, actions):
    costs = relaxed_costs(state, actions, lambda values: max(values, default=0))
    return max((costs.get(atom, inf) for atom in goal), default=0)


def subsets(items):
    return [
        frozenset(subset)
        for size in range(len(items) + 1)
        for subset in combinations(items, size)
    ]


def main():
    forward, stopped = replay(INITIAL, ACTIONS)
    assert stopped is None
    assert forward == list(map(facts, ("DF", "P", "PL", "CL", "CLR")))
    backward = [GOAL]
    for action in reversed(ACTIONS):
        backward.append(action.regress(backward[-1]))
    assert backward == list(map(facts, ("CR", "C", "PL", "P", "DF")))
    print("lesson: regress CR/C/PL/P/DF; replay DF/P/PL/CL/CLR")

    first = ACTIONS[0].apply(facts("DFR"))
    assert first == facts("PR") and GOAL <= facts("CLR")
    print("PL-E01: packaging deletes D/F, adds P, keeps R; goal permits extra facts")

    prefix, stopped = replay(INITIAL, (ACTIONS[0], ACTIONS[2], ACTIONS[1]))
    assert prefix == [facts("DF"), facts("P")] and stopped == "入柜"
    assert ACTIONS[2].pre - prefix[-1] == facts("L")
    print("PL-E02: second proposed step cannot run; L is missing")

    forward_action = Action("代送", facts("DF"), facts("C"), facts("DF"), 6)
    augmented = (*ACTIONS, forward_action)
    shortest, _ = breadth_first(INITIAL, GOAL, augmented)
    cheapest_cost, cheapest, _ = best_first(INITIAL, GOAL, augmented, lambda _: 0)
    assert shortest == (forward_action, ACTIONS[3])
    assert sum(action.cost for action in shortest) == 7
    assert (cheapest_cost, cheapest) == (4, ACTIONS)
    print("PL-E03: fewest actions 2 at cost 7; least cost 4 in 4 actions")

    shelve = ACTIONS[2]
    assert shelve.regress(facts("CP")) is None
    assert shelve.regress(facts("CL")) == facts("PL")
    assert shelve.apply(facts("PL")) == facts("CL")
    print("PL-E04: CP conflicts with deletion; CL regresses to PL")

    inputs = subsets("CDFLPR")
    comparisons = 0
    for state in inputs:
        for action in ACTIONS:
            child = action.apply(state)
            for goal in inputs:
                prior = action.regress(goal)
                assert (prior is not None and prior <= state) == (child is not None and goal <= child)
                comparisons += 1
    assert comparisons == 16_384
    print("PL-E05: 16,384 state/action/goal equivalences")

    path, visited = breadth_first(INITIAL, GOAL, ACTIONS)
    assert (path, visited) == (ACTIONS, 5)
    path, visited = breadth_first(facts("D"), GOAL, ACTIONS)
    assert path is None and visited == 1
    print("PL-E06: four steps, five states; absent folder gives no plan")

    costs_max = relaxed_costs(INITIAL, ACTIONS, lambda values: max(values, default=0))
    costs_add = relaxed_costs(INITIAL, ACTIONS, sum)
    assert [costs_max[atom] for atom in "PLCR"] == [1, 2, 3, 4]
    assert [costs_add[atom] for atom in "PLCR"] == [1, 2, 4, 5]
    assert h_max(INITIAL, GOAL, ACTIONS) == 4
    assert sum(costs_add[atom] for atom in GOAL) == 9
    print("PL-E07: h_max=4; h_add=9 for optimal true cost 4")

    one_slot = (
        Action("存甲", facts("S"), facts("X"), facts("S")),
        Action("存乙", facts("S"), facts("Y"), facts("S")),
    )
    assert breadth_first(facts("S"), facts("XY"), one_slot) == (None, 3)
    relaxed = tuple(action.relaxed() for action in one_slot)
    relaxed_path, _ = breadth_first(facts("S"), facts("XY"), relaxed)
    assert relaxed_path == relaxed
    print("PL-E08: real task unreachable in three reachable states; relaxed plan length 2")

    pack, label, store, register = ACTIONS
    methods = ((pack, label, store, register), (pack, store, register, label))
    first_trace, first_stop = replay(INITIAL, methods[0])
    _, second_stop = replay(INITIAL, methods[1])
    assert first_stop is None and GOAL <= first_trace[-1]
    assert second_stop == "入柜" and methods[1].index(store) == 1
    print("PL-E09: first decomposition valid; second fails at step 2")

    p = Fraction(3, 4)
    paths = [(p, 1, True), ((1 - p) * p, 2, True), ((1 - p) ** 2, 2, False)]
    assert sum(weight for weight, _, _ in paths) == 1
    assert [weight for weight, _, _ in paths] == [p, Fraction(3, 16), Fraction(1, 16)]
    assert sum(weight for weight, _, ok in paths if ok) == Fraction(15, 16)
    assert sum(weight * tries for weight, tries, _ in paths) == Fraction(5, 4)
    print("PL-E10: success 3/4 or 15/16; one-retry expected attempts 5/4")

    measurements = []
    for n in (0, 2, 3):
        candidates = (
            *ACTIONS,
            *(Action(f"检查{i}", facts(""), frozenset({f"检查{i}"}), facts("")) for i in range(n)),
        )
        baseline = best_first(INITIAL, GOAL, candidates, lambda _: 0)
        guided = best_first(INITIAL, GOAL, candidates, lambda state: h_max(state, GOAL, candidates))
        assert baseline[:2] == guided[:2] == (4, ACTIONS)
        measurements.append((baseline[2], guided[2]))
    assert measurements == [(5, 5), (13, 5), (21, 5)]
    print("PL-E11: n=0,2,3 nonstale pops h=0: 5,13,21; h_max: 5,5,5")

    short = ACTIONS[:3]
    prelisted, stopped1 = replay(facts("DFR"), short)
    ordinary, stopped2 = replay(INITIAL, short)
    assert stopped1 is stopped2 is None
    assert prelisted[-1] == facts("CLR") and ordinary[-1] == facts("CL")
    assert GOAL <= prelisted[-1] and GOAL - ordinary[-1] == facts("R")
    print("PL-E12: same executable prefix reaches goal only if R is initially true")

    empty, visited = breadth_first(facts("CR"), GOAL, ACTIONS)
    assert empty == () and visited == 1
    assert replay(INITIAL, ACTIONS)[0][-1] >= GOAL
    assert breadth_first(INITIAL, GOAL, ACTIONS[:-1])[0] is None
    print("project: reachable, no plan, costly shortcut and empty plan are distinguished")


if __name__ == "__main__":
    main()
