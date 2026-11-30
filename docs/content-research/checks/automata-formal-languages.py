"""Replay the original examples and exercises using standard-library Python."""

from itertools import combinations, product
import re


def words(alphabet, limit):
    for length in range(limit + 1):
        for symbols in product(alphabet, repeat=length):
            yield "".join(symbols)


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def trace(word, start, move):
    path = [start]
    for symbol in word:
        path.append(move(path[-1], symbol))
    return path


def product_move(left_move, right_move):
    def move(state, symbol):
        left, right = state
        return left_move(left, symbol), right_move(right, symbol)

    return move


def lesson_and_finite_automata():
    flip = {"E": "O", "O": "E"}

    def count_zeros(state, symbol):
        return flip[state] if symbol == "0" else state

    def ends_one(state, symbol):
        return "Y" if symbol == "1" else "N"

    move = product_move(count_zeros, ends_one)
    samples = ["1001", "101", "100", ""]
    paths = [trace(word, ("E", "N"), move) for word in samples]
    check("worked trace for 1001", paths[0], [("E", "N"), ("E", "Y"), ("O", "N"), ("E", "N"), ("E", "Y")])
    check("worked ending states", [path[-1] for path in paths], [("E", "Y"), ("O", "Y"), ("E", "N"), ("E", "N")])
    binary = list(words("01", 8))
    for word in binary:
        ends = trace(word, ("E", "N"), move)[-1]
        assert (ends == ("E", "Y")) == (word.count("0") % 2 == 0 and word.endswith("1"))
    print("worked construction checked on", len(binary), "binary strings")

    short_words = list(words("xy", 2))
    check("AF-E01 strings", short_words, ["", "x", "y", "xx", "xy", "yx", "yy"])
    check("AF-E01 count and language tests", (len(short_words), [lang <= set(short_words) for lang in (
        set(), {""}, {"x", "xy"},
    )]), (7, [True, True, True]))

    suffix = {
        ("A", "0"): "A", ("A", "1"): "B",
        ("B", "0"): "C", ("B", "1"): "B",
        ("C", "0"): "A", ("C", "1"): "B",
    }
    paths = ["".join(trace(word, "A", lambda state, symbol: suffix[state, symbol]))
             for word in ("10110", "", "1100")]
    check("AF-E02 DFA traces", paths, ["ABCBBC", "A", "ABBCA"])
    for word in binary:
        result = trace(word, "A", lambda state, symbol: suffix[state, symbol])[-1]
        assert (result == "C") == word.endswith("10")

    def length_parity(state, symbol):
        return flip[state]

    def saw_x(state, symbol):
        return "Y" if symbol == "x" else state

    move = product_move(length_parity, saw_x)
    endings = [trace(word, ("E", "N"), move)[-1] for word in ("", "y", "xy", "yy", "yxyx")]
    check("AF-E03 ending states", endings, [("E", "N"), ("O", "N"), ("E", "Y"), ("E", "N"), ("E", "Y")])

    edges = {("A", "a"): set("AB"), ("A", "b"): {"A"}, ("B", "b"): {"C"}}
    start = frozenset("A")

    def subset_move(states, symbol):
        return frozenset(dest for state in states for dest in edges.get((state, symbol), ()))

    visited = {start}
    pending = [start]
    while pending:
        states = pending.pop()
        for symbol in "ab":
            destination = subset_move(states, symbol)
            if destination not in visited:
                visited.add(destination)
                pending.append(destination)
    def display(states):
        return "".join(sorted(states))

    transitions = [(display(states), display(subset_move(states, "a")), display(subset_move(states, "b")))
                   for states in sorted(visited, key=display)]
    check("AF-E04 subset transitions", transitions, [("A", "AB", "A"), ("AB", "AB", "AC"), ("AC", "AB", "A")])
    paths = [[display(states) for states in trace(word, start, subset_move)] for word in ("aab", "aba")]
    check("AF-E04 subset traces", paths, [["A", "AB", "AB", "AC"], ["A", "AB", "AC", "AB"]])
    assert all(("C" in trace(word, start, subset_move)[-1]) == word.endswith("ab")
               for word in words("ab", 7))


def matches_double_b(word):
    return re.fullmatch(r"a*b*", word) is not None and word.count("b") == 2 * word.count("a")


def leftmost_paths(rules, target, limit):
    def explore(form, path, remaining):
        index = next((index for index, symbol in enumerate(form) if symbol in rules), None)
        if index is None:
            if form == target:
                yield path
            return
        if remaining:
            for replacement in rules[form[index]]:
                following = form[:index] + replacement + form[index + 1:]
                yield from explore(following, path + [following], remaining - 1)

    return list(explore("S", ["S"], limit))


def stack_trace(word):
    stack = []
    popping = False
    heights = [0]
    for symbol in word:
        if symbol == "a" and not popping:
            stack.extend("XX")
        elif symbol == "b" and stack:
            popping = True
            stack.pop()
        else:
            return False, heights
        heights.append(len(stack))
    return not stack, heights


def grammar_exercises():
    pairs = list(combinations(range(21), 2))
    for left, right in pairs:
        suffix = "b" * (2 * left)
        assert matches_double_b("a" * left + suffix)
        assert not matches_double_b("a" * right + suffix)
    check("AF-E05 finite prefix-pair checks supplementing proof", len(pairs), 210)

    regex = re.compile(r"(a|b)*bb")
    check("AF-E06 sample matches", [bool(regex.fullmatch(word)) for word in ("", "bb", "abba", "abab", "abb")],
          [False, True, False, False, True])
    check("AF-E06 four-letter matches", [word for word in words("ab", 4) if len(word) == 4 and regex.fullmatch(word)],
          ["aabb", "abbb", "babb", "bbbb"])

    grammar = {"S": ("aSbb", "")}
    check("AF-E07 first derivation", leftmost_paths(grammar, "aabbbb", 3), [["S", "aSbb", "aaSbbbb", "aabbbb"]])
    check("AF-E07 sample membership", [bool(leftmost_paths(grammar, word, 5)) for word in ("aabbbb", "abbb", "")],
          [True, False, True])
    for word in words("ab", 8):
        assert bool(leftmost_paths(grammar, word, 8)) == matches_double_b(word)

    ambiguous = {"S": ("S:S", "o")}
    list_grammar = {"S": ("oR",), "R": (":oR", "")}
    first = ["S", "S:S", "S:S:S", "o:S:S", "o:o:S", "o:o:o"]
    second = ["S", "S:S", "o:S", "o:S:S", "o:o:S", "o:o:o"]
    check("AF-E08 ambiguous leftmost paths", leftmost_paths(ambiguous, "o:o:o", 5), [first, second])
    check("AF-E08 unambiguous leftmost path", leftmost_paths(list_grammar, "o:o:o", 5),
          [["S", "oR", "o:oR", "o:o:oR", "o:o:o"]])
    for count in range(1, 7):
        word = ":".join(["o"] * count)
        assert leftmost_paths(ambiguous, word, 2 * count - 1)
        assert len(leftmost_paths(list_grammar, word, count + 1)) == 1

    results = [stack_trace(word) for word in ("aabbbb", "aabbb", "abba", "")]
    check("AF-E09 accepts and stack heights", results, [
        (True, [0, 2, 4, 3, 2, 1, 0]), (False, [0, 2, 4, 3, 2, 1]),
        (False, [0, 2, 1, 0]), (True, [0]),
    ])
    assert all(stack_trace(word)[0] == matches_double_b(word) for word in words("ab", 8))


BLANK = "□"
HALTING = {"accept", "reject"}


def run_machine(word, start, transitions, budget):
    tape = dict(enumerate(word))
    state, head = start, 0
    for step in range(1, budget + 1):
        read = tape.get(head, BLANK)
        state, written, direction = transitions[state, read]
        if written == BLANK:
            tape.pop(head, None)
        else:
            tape[head] = written
        head += direction
        if state in HALTING:
            return state, step, head, tape
    return "limit", budget, head, tape


def balanced_blocks_transitions():
    symbols = "abcABC" + BLANK
    states = ("shape_a", "shape_b", "shape_c", "rewind", "find_a", "find_b", "find_c")
    # Unlisted symbol/state combinations violate the current phase.
    transitions = {(state, symbol): ("reject", symbol, 1) for state in states for symbol in symbols}
    blocks = "abc"
    for index, source in enumerate(blocks):
        for symbol in blocks[index:]:
            transitions["shape_" + source, symbol] = ("shape_" + symbol, symbol, 1)
        transitions["shape_" + source, BLANK] = ("rewind", BLANK, -1)
    for symbol in "abcABC":
        transitions["rewind", symbol] = ("rewind", symbol, -1)
    transitions["rewind", BLANK] = ("find_a", BLANK, 1)
    for symbol in "ABC":
        transitions["find_a", symbol] = ("find_a", symbol, 1)
    transitions["find_a", BLANK] = ("accept", BLANK, 1)
    transitions["find_a", "a"] = ("find_b", "A", 1)
    for symbol in "aB":
        transitions["find_b", symbol] = ("find_b", symbol, 1)
    transitions["find_b", "b"] = ("find_c", "B", 1)
    for symbol in "bC":
        transitions["find_c", symbol] = ("find_c", symbol, 1)
    transitions["find_c", "c"] = ("rewind", "C", -1)
    # A skipped mark need not appear, but an unmatched later block must reject.
    return transitions


def turing_exercises():
    append = {("q", "1"): ("q", "1", 1), ("q", BLANK): ("accept", "1", 1)}
    results = []
    for word in ("111", ""):
        state, steps, head, tape = run_machine(word, "q", append, 10)
        results.append((state, steps, head, "".join(tape[index] for index in sorted(tape))))
    check("AF-E10 final state, time, head and contents", results, [
        ("accept", 4, 4, "1111"), ("accept", 1, 1, "1"),
    ])

    scan = {
        ("q", "0"): ("accept", "0", 1),
        ("q", "1"): ("q", "1", 1),
        ("q", "2"): ("reject", "2", 1),
        ("q", BLANK): ("q", BLANK, 1),
    }
    check("AF-E11 budget 5", [run_machine(word, "q", scan, 5)[:2] for word in ("110", "12", "11", "111110")],
          [("accept", 3), ("reject", 2), ("limit", 5), ("limit", 5)])
    check("AF-E11 acceptance on exact sixth step", run_machine("111110", "q", scan, 6)[:2], ("accept", 6))
    assert run_machine("11", "q", scan, 20)[:3] == ("limit", 20, 20)

    transitions = balanced_blocks_transitions()
    tested_words = list(words("abc", 6))
    accepted = []
    for word in tested_words:
        state, _, _, _ = run_machine(word, "shape_a", transitions, 20 * (len(word) + 1)**2)
        assert state in HALTING
        expected = re.fullmatch(r"a*b*c*", word) and word.count("a") == word.count("b") == word.count("c")
        assert (state == "accept") == bool(expected), word
        if state == "accept":
            accepted.append(word)
    check("AF-E12 checked inputs and accepted words", (len(tested_words), accepted), (1093, ["", "abc", "aabbcc"]))
    assert run_machine("aaaabbbbcccc", "shape_a", transitions, 1000)[0] == "accept"
    assert run_machine("abcc", "shape_a", transitions, 1000)[0] == "reject"


if __name__ == "__main__":
    lesson_and_finite_automata()
    grammar_exercises()
    turing_exercises()
