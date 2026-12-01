"""Verify the original game trees and rollout exercises with standard-library Python."""

from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction
from itertools import permutations, product
from math import inf, log, sqrt


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


@dataclass(frozen=True)
class Node:
    name: str
    turn: str = "leaf"
    children: tuple = ()
    payoff: int | None = None
    evaluation: int | None = None


def leaves(*values):
    return tuple(Node(str(value), payoff=value) for value in values)


def card_row(name, values, evaluation=None):
    return Node(name, "min", leaves(*values), evaluation=evaluation)


def card_game(rows):
    return Node("root", "max", tuple(card_row(name, values) for name, values in rows))


def search(root, *, pruning=False, depth=None):
    """Return the first best root move, all visited leaf payoffs, and subtree records."""
    visited = []
    records = []

    def visit(node, alpha, beta, left):
        if node.turn == "leaf":
            visited.append(node.payoff)
            return node.payoff, None
        if left == 0:
            assert node.evaluation is not None
            return node.evaluation, None

        is_max = node.turn == "max"
        chosen = None
        best = -inf if is_max else inf
        for index, child in enumerate(node.children):
            value, _ = visit(child, alpha, beta, None if left is None else left - 1)
            if (is_max and value > best) or (not is_max and value < best):
                best, chosen = value, index
            if pruning:
                if is_max:
                    alpha = max(alpha, best)
                else:
                    beta = min(beta, best)
                if index + 1 < len(node.children) and alpha >= beta:
                    records.append((node.name, best, "cut"))
                    break
        else:
            records.append((node.name, best, "scanned"))
        return best, chosen

    result = visit(root, -inf, inf, depth)
    return result, visited, records


def nested_game(values):
    pairs = [values[index:index + 2] for index in range(0, 8, 2)]
    rows = [Node(name, "max", leaves(*pair)) for name, pair in zip(("A1", "A2", "B1", "B2"), pairs)]
    return Node("root", "max", (Node("A", "min", tuple(rows[:2])), Node("B", "min", tuple(rows[2:]))))


def exact_exercises():
    tree = card_game((("A", (7, 9, 8)), ("B", (4, 10, 6)), ("C", (8, 6, 11))))
    plain, visits, records = search(tree)
    check("worked minimax", (plain, len(visits), records), ((7, 0), 9, [
        ("A", 7, "scanned"), ("B", 4, "scanned"), ("C", 6, "scanned"), ("root", 7, "scanned"),
    ]))
    pruned, visits, _ = search(tree, pruning=True)
    check("worked alpha-beta", (pruned, visits), ((7, 0), [7, 9, 8, 4, 8, 6]))

    checked = 0
    for values in product((-1, 0, 1), repeat=8):
        tree = nested_game(values)
        assert search(tree)[0] == search(tree, pruning=True)[0]
        checked += 1
    check("three-ply exact root comparisons", checked, 6561)
    check("entry expectation", (Fraction(-2) + 4) / 2, 1)

    game = card_game((("P", (3, -2, 6)), ("Q", (1, 4))))
    result, visits, records = search(game)
    check("GP-E01 choice, leaf and node counts", (result, len(visits), len(visits) + len(records)),
          ((1, 1), 5, 8))

    tree = nested_game((3, -1, 0, 7, 4, 2, 5, 1))
    result, visits, records = search(tree)
    check("GP-E02 internal values", [(label, value) for label, value, _ in records],
          [("A1", 3), ("A2", 7), ("A", 3), ("B1", 4), ("B2", 5), ("B", 4), ("root", 4)])
    check("GP-E02 choice and terminal calls", (result, len(visits)), ((4, 1), 8))
    single = Node("only", "min", leaves(-4))
    tie = Node("tie", "max", leaves(2, 2))
    check("GP-E03 choice edge cases and total calls", (search(single)[0], search(tie)[0], len(visits) + len(records)),
          ((-4, 0), (2, 0), 15))

    table = {"P": (5, 6, 7), "Q": (2, 8, 9), "R": (4, 10, 11)}
    low_first = card_game(tuple(table.items()))
    high_first = card_game(tuple((name, table[name][::-1]) for name in "QRP"))
    result, visits, _ = search(low_first, pruning=True)
    check("GP-E04 PQR ascending", (result, visits), ((5, 0), [5, 6, 7, 2, 4]))
    result, visits, _ = search(high_first, pruning=True)
    check("GP-E04 QRP descending", (result, visits), ((5, 2), [9, 8, 2, 11, 10, 4, 7, 6, 5]))

    bound_case = card_game((("A", (8, 9)), ("B", (8, 2))))
    result, visits, records = search(bound_case, pruning=True)
    check("GP-E05 cutoff trace and exact B", (result, visits, records[1], search(bound_case.children[1])[0][0]),
          ((8, 0), [8, 9, 8], ("B", 8, "cut"), 2))

    layered = Node("root", "max", (card_row("S", (3, 5), 1), card_row("R", (-4, 8), 6)))
    check("GP-E06 depths 1 and 2", (search(layered, depth=1)[0], search(layered, depth=2)[0]),
          ((6, 1), (3, 0)))
    check("GP-E06 real terminal takes precedence", search(Node("terminal", payoff=5, evaluation=10), depth=0)[0],
          (5, None))

    expected_a = sum(weight * value for weight, value in ((Fraction(3, 4), 5), (Fraction(1, 4), -3)))
    expected_b = sum(weight * 2 for weight in (Fraction(1, 2), Fraction(1, 2)))
    adversary = card_game((("A", (5, -3)), ("B", (2, 2))))
    check("GP-E07 expectations and adversarial decision", (expected_a, expected_b, search(adversary)[0]),
          (3, 2, (2, 1)))

    ordering_counts = {}
    for arrangement in permutations(table):
        ordered = card_game(tuple((name, table[name]) for name in arrangement))
        (value, index), visits, _ = search(ordered, pruning=True)
        assert (value, arrangement[index]) == (5, "P")
        ordering_counts["".join(arrangement)] = len(visits)
    check("GP-E08 per-order leaf visits", ordering_counts,
          {"PQR": 5, "PRQ": 5, "QPR": 7, "QRP": 9, "RPQ": 7, "RQP": 7})
    summary = Counter(ordering_counts.values())
    mean = Fraction(sum(ordering_counts.values()), len(ordering_counts))
    check("GP-E08 distribution and exact average", (dict(summary), mean), ({5: 2, 7: 3, 9: 1}, Fraction(20, 3)))


@dataclass
class Samples:
    node: Node
    visits: int = 0
    total: int = 0
    children: list = field(default_factory=list)

    def record(self, value):
        self.visits += 1
        self.total += value

    def count_total(self):
        return self.visits, self.total


def record_path(path, value):
    for statistics in path:
        statistics.record(value)


def score(child, parent_count, *, turn="max", exploration=1):
    if child.visits == 0:
        return inf
    sign = 1 if turn == "max" else -1
    return sign * child.total / child.visits + exploration * sqrt(log(parent_count) / child.visits)


def first_legal_rollout(node):
    while node.turn != "leaf":
        node = node.children[0]
    return node.payoff


def mcts(game, rounds):
    root = Samples(game)
    observations = []
    for _ in range(rounds):
        path = [root]
        while path[-1].node.turn != "leaf":
            current = path[-1]
            next_index = len(current.children)
            if next_index < len(current.node.children):
                expanded = Samples(current.node.children[next_index])
                current.children.append(expanded)
                path.append(expanded)
                break
            path.append(max(current.children, key=lambda child: score(
                child, current.visits, turn=current.node.turn
            )))
        value = first_legal_rollout(path[-1].node)
        record_path(path, value)
        observations.append((path[1].node.name, value))
    chosen = max(root.children, key=lambda child: child.visits)
    return root, chosen.node.name, observations


def sampling_exercises():
    game = card_game((("A", (1, -1)), ("B", (0, 0))))
    root = Samples(game, 4, 1)
    a = Samples(game.children[0], 3, 2)
    b = Samples(game.children[1], 1, -1)
    b1 = Samples(game.children[1].children[0])
    record_path([root, b, b1], 1)
    check("GP-E09 root, A, B, b1", [item.count_total() for item in (root, a, b, b1)],
          [(5, 2), (3, 2), (2, 0), (1, 1)])

    a = Samples(game.children[0], 9, 6)
    b = Samples(game.children[1], 1, 0)
    scores = [score(item, 10) for item in (a, b)]
    check("GP-E10 rounded scores", [round(value, 3) for value in scores], [1.172, 1.517])
    assert scores[1] > scores[0] and Fraction(a.total, a.visits) > Fraction(b.total, b.visits)
    assert score(Samples(game.children[1]), 10) == inf

    early, choice, observations = mcts(game, 4)
    check("GP-E11 first four observations", observations, [("A", 1), ("B", 0), ("A", 1), ("A", -1)])
    check("GP-E11 four rounds", (early.visits, [child.count_total() for child in early.children], choice),
          (4, [(3, 1), (1, 0)], "A"))
    late, choice, observations = mcts(game, 11)
    check("GP-E11 later observations", observations[4:], [
        ("B", 0), ("A", -1), ("B", 0), ("B", 0), ("A", -1), ("B", 0), ("B", 0),
    ])
    check("GP-E11 eleven rounds and exact choice",
          (late.visits, [child.count_total() for child in late.children], choice, search(game)[0]),
          (11, [(5, -1), (6, 0)], "B", (0, 1)))

    longer = (1, 1, 1, 1, -1)
    safe = card_game((("risk", longer), ("safe", (0, 0))))
    draws = list(product(range(5), repeat=3))
    missed = sum(all(longer[index] == 1 for index in draw) for draw in draws)
    check("GP-E12 minimax, expectation and omission count",
          (search(safe)[0], Fraction(sum(longer), len(longer)), missed, len(draws), Fraction(missed, len(draws))),
          ((0, 1), Fraction(3, 5), 64, 125, Fraction(64, 125)))


if __name__ == "__main__":
    exact_exercises()
    sampling_exercises()
