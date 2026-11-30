"""Run the original lesson, exercises and project from debugging-testing."""
import itertools
import logging
import pdb
import subprocess
import sys
import unittest
from io import StringIO


def show(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")
    print(f"{label}: {actual!r}")


def strict_count(scores, cutoff):
    total = 0
    for i, score in enumerate(scores):
        if score > cutoff:
            total += 1
    return total


def inclusive_count(scores, cutoff):
    return sum(score >= cutoff for score in scores)


def predictions(scores):
    return (
        inclusive_count(scores, 3),
        strict_count(scores, 3),
        inclusive_count(scores[:-1], 3),
    )


def run_cases(cases):
    tests = (
        unittest.FunctionTestCase(case, description=label)
        for label, case in cases
    )
    result = unittest.TestSuite(tests).run(unittest.TestResult())
    return (
        result.testsRun,
        tuple(test.shortDescription() for test, _ in result.failures),
        tuple(test.shortDescription() for test, _ in result.errors),
    )


def check_lesson():
    show("lesson original predictions", predictions([2, 3]), (1, 0, 0))
    show("lesson distinguishing predictions", predictions([3, 3]), (2, 0, 1))
    short_inputs = (
        scores for length in range(2)
        for scores in itertools.product((2, 3, 4), repeat=length)
    )
    show("lesson maximum distinct counts for lengths zero and one",
         max(len(set(predictions(scores))) for scores in short_inputs), 2)
    output = StringIO()
    debugger = pdb.Pdb(
        stdin=StringIO("n\nn\np (i, score, cutoff, score > cutoff, score >= cutoff)\nc\n"),
        stdout=output,
        nosigint=True,
        readrc=False,
    )
    actual = debugger.runcall(strict_count, [3, 3], 3)
    probe = next(line for line in output.getvalue().splitlines() if "False, True)" in line)
    show("lesson pdb point", probe.removeprefix("(Pdb) "), "(0, 3, 3, False, True)")
    show("lesson before, after and control outputs",
         (actual, inclusive_count([3, 3], 3), inclusive_count([], 3),
          inclusive_count([4], 3)), (0, 2, 0, 1))


def check_reproducers():
    show("DT-E01 expected and actual",
         (inclusive_count([1, 3, 4], 3), strict_count([1, 3, 4], 3)), (2, 1))
    show("DT-E02 original, minimum and empty predictions",
         tuple(predictions(scores)[:2] for scores in ([1, 2, 3, 4], [3], [])),
         ((2, 1), (1, 0), (0, 0)))
    show("DT-E03 competing predictions",
         (predictions([3, 5])[1:], predictions([5])[1:]), ((1, 1), (1, 0)))

    def trace(subtract):
        balance = 3
        observations = []
        for delta in (-2, 4, -4):
            old = balance
            balance = old - delta if subtract else old + delta
            observations.append((delta, old, balance))
        return observations

    correct, faulty = trace(False), trace(True)
    show("DT-E04 correct and faulty trajectories",
         ([row[2] for row in correct], [row[2] for row in faulty]),
         ([1, 5, 1], [5, 1, 5]))
    show("DT-E04 first probe", faulty[0], (-2, 3, 5))


def check_assertion_modes():
    snippet = """def old(xs):
    assert xs
    return sum(xs) / len(xs)

def fixed(xs):
    if not xs:
        raise ValueError("empty input")
    return sum(xs) / len(xs)

for implementation in (old, fixed):
    for scores in ([], [2, 6]):
        try:
            print(implementation(scores))
        except (AssertionError, ZeroDivisionError, ValueError) as error:
            print(type(error).__name__)
"""
    for options, expected in (
        ([], ["AssertionError", "4.0", "ValueError", "4.0"]),
        (["-O"], ["ZeroDivisionError", "4.0", "ValueError", "4.0"]),
    ):
        result = subprocess.run(
            [sys.executable, "-I", *options, "-c", snippet],
            capture_output=True, check=True, text=True,
        )
        show(f"DT-E05 {options or ['normal']}", result.stdout.splitlines(), expected)


def outcome(func, *args):
    try:
        return func(*args)
    except (ValueError, TypeError, IndexError) as error:
        return type(error).__name__


def check_test_data():
    def add_tag(tags, tag):
        tags.append(tag)

    def tag_observations(order, fresh):
        shared = []
        observations = []
        for tag in order:
            target = [] if fresh else shared
            add_tag(target, tag)
            observations.append(list(target))
        return observations

    for order in (("blue", "red"), ("red", "blue")):
        first, second = order
        show(f"DT-E06 isolated {order}", tag_observations(order, True),
             [[first], [second]])
        show(f"DT-E06 shared {order}", tag_observations(order, False),
             [[first], [first, second]])

    def prefix(xs, n):
        if n < 0:
            raise ValueError
        return xs[:n]

    def faulty_prefix(xs, n):
        if n < 0:
            raise ValueError
        return xs[:n + 1]

    arguments = (0, 1, 2, 3, -1)
    correct = [outcome(prefix, [4, 6], n) for n in arguments]
    wrong = [outcome(faulty_prefix, [4, 6], n) for n in arguments]
    show("DT-E07 expected", correct, [[], [4], [4, 6], [4, 6], "ValueError"])
    show("DT-E07 faulty", wrong, [[4], [4, 6], [4, 6], [4, 6], "ValueError"])
    show("DT-E07 mismatches",
         [n for n, want, got in zip(arguments, correct, wrong) if want != got], [0, 1])


def check_unittest_runs():
    case = unittest.TestCase()

    def count_tests(count):
        def test(scores, expected):
            return lambda: case.assertEqual(count(scores, 3), expected)

        return run_cases([
            ("empty", test([], 0)),
            ("above", test([4], 1)),
            ("on_threshold", test([3], 1)),
        ])

    show("DT-E08 old suite (total, failures, errors)",
         count_tests(strict_count), (3, ("on_threshold",), ()))
    show("DT-E08 fixed suite (total, failures, errors)",
         count_tests(inclusive_count), (3, (), ()))

    def portion(total, n):
        if n <= 0:
            raise ValueError
        return total / n

    def faulty_portion(total, n):
        if n <= 0:
            raise TypeError
        return total / n

    def portion_tests(func, expected_exception):
        return run_cases([
            ("positive", lambda: case.assertEqual(func(12, 3), 4)),
            ("zero", lambda: case.assertRaises(expected_exception, func, 12, 0)),
            ("negative", lambda: case.assertRaises(expected_exception, func, 12, -1)),
        ])

    show("DT-E09 fixed outputs", [outcome(portion, 12, n) for n in (3, 0, -1)],
         [4, "ValueError", "ValueError"])
    show("DT-E09 fixed typed suite", portion_tests(portion, ValueError), (3, (), ()))
    show("DT-E09 faulty typed suite", portion_tests(faulty_portion, ValueError),
         (3, (), ("zero", "negative")))
    show("DT-E09 faulty broad suite", portion_tests(faulty_portion, Exception),
         (3, (), ()))


def check_logging_and_oracles():
    def logged(logger_level, handler_level):
        output = StringIO()
        logger = logging.Logger("original-test-fixture", level=logger_level)
        logger.propagate = False
        handler = logging.StreamHandler(output)
        handler.setLevel(handler_level)
        handler.setFormatter(logging.Formatter("%(levelname)s:%(message)s"))
        logger.addHandler(handler)
        logger.debug("sample")
        logger.info("complete")
        logger.error("invalid")
        return output.getvalue().splitlines()

    for levels in (
        (logging.INFO, logging.INFO),
        (logging.DEBUG, logging.INFO),
        (logging.INFO, logging.DEBUG),
    ):
        show(f"DT-E10 levels {levels}", logged(*levels), ["INFO:complete", "ERROR:invalid"])
    show("DT-E10 both DEBUG", logged(logging.DEBUG, logging.DEBUG),
         ["DEBUG:sample", "INFO:complete", "ERROR:invalid"])

    inputs = (-1, 99, 100, 105)
    expected = [0, 99, 100, 100]
    clipped = [min(100, max(0, x)) for x in inputs]
    faulty = [min(99, max(0, x)) for x in inputs]
    shared_oracle = [min(99, max(0, x)) for x in inputs]
    show("DT-E11 independent examples", clipped, expected)
    show("DT-E11 faulty examples", faulty, [0, 99, 99, 99])
    show("DT-E11 mismatches for independent and duplicated oracles",
         (sum(a != b for a, b in zip(expected, faulty)),
          sum(a != b for a, b in zip(shared_oracle, faulty))), (2, 0))

    def old_first(xs):
        return xs[0] if xs[0] else None

    def first(xs):
        return xs[0] if xs else None

    inputs = ([], [0], [5])
    show("DT-E12 old outputs", [outcome(old_first, xs) for xs in inputs],
         ["IndexError", None, 5])
    show("DT-E12 fixed outputs", [first(xs) for xs in inputs], [None, 0, 5])


def check_project():
    def first_max_index(xs, allow_equal):
        if not xs:
            return None, []
        best = 0
        trace = []
        for i in range(1, len(xs)):
            old = best
            if xs[i] > xs[best] or (allow_equal and xs[i] == xs[best]):
                best = i
            trace.append((i, xs[i], old, xs[old], best))
        return best, trace

    inputs = ([], [7], [2, 2], [4, 5, 5, 3])
    show("project old outputs", [first_max_index(xs, True)[0] for xs in inputs],
         [None, 0, 1, 2])
    show("project fixed outputs", [first_max_index(xs, False)[0] for xs in inputs],
         [None, 0, 0, 1])
    show("project first tie (index, value, prior index, prior value, new index)",
         first_max_index([2, 2], True)[1], [(1, 2, 0, 2, 1)])


def main():
    print(f"Python {sys.version.split()[0]}")
    check_lesson()
    check_reproducers()
    check_assertion_modes()
    check_test_data()
    check_unittest_runs()
    check_logging_and_oracles()
    check_project()


if __name__ == "__main__":
    main()
