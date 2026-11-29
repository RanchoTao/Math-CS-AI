"""Check the compatibility example and SE-E01 through SE-E12."""

from fractions import Fraction


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def select_cards(cards, amount, limit=12):
    if len(cards) > limit or type(amount) is not int or not 0 <= amount <= len(cards):
        raise ValueError('invalid input')
    return cards[:amount]


def draft_order(total_orders, amount):
    if not 0 <= amount <= 3:
        return 'LIMIT', total_orders, None
    return 'OK', total_orders + 1, ['card'] * amount


def classify_count(count):
    if not 0 <= count <= 24:
        return 'ERR'
    if count == 24:
        return 'LIMIT'
    if count < 8:
        return 'S'
    return 'M'


def integer_cli(arguments, add):
    try:
        left, right = map(int, arguments)
    except ValueError:
        return 'invalid decimal'
    return str(add(left, right))


def binary_find_first_failure(last_pass, first_known_failure, fails):
    tested = []
    while first_known_failure - last_pass > 1:
        probe = (last_pass + first_known_failure) // 2
        outcome = fails(probe)
        tested.append((probe, outcome))
        if outcome:
            first_known_failure = probe
        else:
            last_pass = probe
    return first_known_failure, tested


def permit_merge(revision, checks, approvals):
    current = checks.get(revision, {})
    missing = [step for step in ('lint', 'unit', 'integration') if current.get(step) != 'pass']
    if revision not in approvals:
        missing.append('approval')
    return not missing, missing


def old_reader(priority):
    return type(priority) is int and 0 <= priority <= 3


def main():
    cards = ['青', '红', '金']
    snapshot = cards.copy()
    check('Lesson | output and untouched input', (select_cards(cards, 2), cards),
          (['青', '红'], snapshot))
    check('Lesson | empty boundary, full boundary', (select_cards([], 0), select_cards(cards, 3)),
          ([], snapshot))
    domain_cases = 0
    for n in range(9):
        values = [str(i) for i in range(n)]
        before = values.copy()
        for k in range(n + 1):
            assert select_cards(values, k, 8) == select_cards(values, k, 12)
            assert values == before
            domain_cases += 1
    check('Lesson | old-domain length/capacity pairs checked', domain_cases, 45)

    table = [draft_order(7, k) for k in (0, 3, 4)]
    check('SE-E01 | requirement, order state, payload',
          table, [('OK', 8, []), ('OK', 8, ['card'] * 3), ('LIMIT', 7, None)])

    old_domain, new_domain = set(range(21)), set(range(3, 26))
    check('SE-E02 | old-only, new-only, sample old result',
          (sorted(old_domain-new_domain), sorted(new_domain-old_domain), 0+1),
          ([0, 1, 2], [21, 22, 23, 24, 25], 1))

    twelve = [str(index) for index in range(12)]
    all_cards = select_cards(twelve, 12)
    check('SE-E03 | all new-boundary selections, input intact',
          (len(all_cards), all_cards == twelve, all_cards is not twelve, cards),
          (12, True, True, snapshot))
    try:
        select_cards(cards, 4)
    except ValueError:
        print('SE-E03 | request above list length rejected')
    else:
        raise AssertionError('select_cards accepted k > n')

    inputs = (-1, 0, 1, 7, 8, 9, 23, 24, 25)
    check('SE-E04 | exact boundary outcomes', [classify_count(n) for n in inputs],
          ['ERR', 'S', 'S', 'S', 'M', 'M', 'M', 'LIMIT', 'ERR'])

    calls = []

    def tracked_sum(left, right):
        calls.append((left, right))
        return left + right

    check('SE-E05 | unit value, successful output, error and core calls',
          (4+5, integer_cli(['4', '5'], tracked_sum), integer_cli(['4', 'q'], tracked_sum), calls),
          (9, '9', 'invalid decimal', [(4, 5)]))

    def valid_threshold(n):
        return 'SMALL' if n < 4 else 'BIG'

    def mistaken_threshold(n):
        return 'SMALL' if n <= 4 else 'BIG'

    old_suite = [2, 5]
    check('SE-E06 | same branch outputs on old suite and differing boundary outputs',
          ([valid_threshold(n) for n in old_suite], [mistaken_threshold(n) for n in old_suite],
           valid_threshold(4), mistaken_threshold(4)),
          (['SMALL', 'BIG'], ['SMALL', 'BIG'], 'BIG', 'SMALL'))

    durations = {'lint': 2, 'unit': 5, 'integration': 7}
    serial = sum(durations.values())
    parallel = max(durations['lint'], durations['unit']) + durations['integration']
    unit_result = 'fail'
    can_start_integration = 'pass' == unit_result
    check('SE-E07 | serial/parallel minutes, failed unit permits integration',
          (serial, parallel, can_start_integration), (14, 12, False))

    first_bad, probes = binary_find_first_failure(0, 8, lambda revision: revision >= 6)
    check('SE-E08 | first failure and ordered probes',
          (first_bad, probes), (6, [(4, False), (6, True), (5, False)]))

    observations = [True, False, True, False, True]
    check('SE-E09 | failed attempts and rate',
          (observations.count(False), Fraction(observations.count(False), len(observations))),
          (2, Fraction(2, 5)))

    modified_input = cards.copy()
    del modified_input[2:]
    check('SE-E10 | slice return vs in-place mutation',
          (select_cards(cards, 2) == modified_input, len(cards), len(modified_input)),
          (True, 3, 2))

    checks = {'A': {'lint': 'pass', 'unit': 'pass', 'integration': 'pass'},
              'B': {'lint': 'pass', 'unit': 'pass'}}
    check('SE-E11 | allowed status and evidence missing for A and B',
          (permit_merge('A', checks, {'A'}), permit_merge('B', checks, {'A'})),
          ((True, []), (False, ['integration', 'approval'])))

    def new_reader(priority):
        return old_reader(priority) or priority == 'high'

    sample_priorities = [3, 'high']
    check('SE-E12 | old and new reader fixtures',
          ([old_reader(value) for value in sample_priorities],
           [new_reader(value) for value in sample_priorities]), ([True, False], [True, True]))
    assert all(old_reader(value) and new_reader(value) for value in range(4))

    # A less complete candidate can pass old interior test fixtures.
    accept_interior_only = lambda n, k: 0 <= k < n <= 12
    check('Project | interior success does not validate either full-size boundary',
          [accept_interior_only(n, k) for n, k in ((3, 2), (3, 3), (0, 0))],
          [True, False, False])
    print('PASS: compatibility example and all 12 software-engineering exercises')


if __name__ == '__main__':
    main()
