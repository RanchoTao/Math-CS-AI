"""Recompute the AI data engineering lesson and its 12 exercises (stdlib only)."""

from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product


def validate(row, upper=None):
    record_id, group, value = row
    if not isinstance(record_id, str) or not record_id:
        return 'missing id'
    if not isinstance(group, str) or not group:
        return 'missing group'
    if type(value) is not int:
        return 'invalid type'
    if value < 0:
        return 'negative'
    if upper is not None and value > upper:
        return 'above range'
    return 'ok'


def data_package(rows, assignment):
    splits = {name: [] for name in ('train', 'val', 'test')}
    quarantine, duplicates = {}, {}
    seen, content_splits = {}, defaultdict(set)
    for record_id, group, content, value in rows:
        reason = validate((record_id, group, value), upper=10)
        if reason != 'ok':
            quarantine[record_id] = reason
            continue
        key = (group, content)
        if key in seen:
            duplicates[record_id] = seen[key]
            continue
        seen[key] = record_id
        name = assignment[group]
        splits[name].append((record_id, group))
        content_splits[content].add(name)
    crossing = {code for code, names in content_splits.items() if len(names) > 1}
    return splits, quarantine, duplicates, crossing


def quantities(values):
    factor = {'s': 1000, 'ms': 1}
    return [Decimal(value) * factor[unit] for value, unit in values]


def classify_by_key(rows):
    groups = defaultdict(list)
    for index, (key, value) in enumerate(rows, 1):
        groups[key].append((index, value))
    kept, repeated, conflicts = [], [], []
    for group in groups.values():
        if len({value for _, value in group}) > 1:
            conflicts.extend(index for index, _ in group)
        else:
            kept.append(group[0][0])
            repeated.extend(index for index, _ in group[1:])
    return kept, repeated, conflicts


def main():
    rows = [
        ('r1', 'A', 'u', 8), ('r2', 'A', 'v', 4), ('r3', 'B', 'w', 10),
        ('r4', 'C', 'x', 10), ('r5', 'C', 'x', 10), ('r6', 'B', 'y', 0),
        ('r7', 'D', 'z', 5), ('r8', 'A', 'p', None),
    ]
    assignment = {'A': 'train', 'B': 'train', 'C': 'val', 'D': 'test'}
    package = data_package(rows, assignment)
    splits, excluded, repeated, crossing = package
    ids = {name: [record_id for record_id, _ in pairs] for name, pairs in splits.items()}
    stages = len(rows), len(rows) - len(excluded), sum(map(len, ids.values()))
    assert stages == (8, 7, 6)
    assert ids == {'train': ['r1', 'r2', 'r3', 'r6'], 'val': ['r4'], 'test': ['r7']}
    assert excluded == {'r8': 'invalid type'} and repeated == {'r5': 'r4'} and not crossing
    partition = [record_id for group in ids.values() for record_id in group] + list(excluded) + list(repeated)
    assert Counter(partition) == Counter(row[0] for row in rows)
    print('Lesson example:', stages, ids, excluded, repeated)
    maps = 0
    for names in product(splits, repeat=len(assignment)):
        candidate = dict(zip(assignment, names))
        assigned, _, _, _ = data_package(rows, candidate)
        groups = [{group for _, group in records} for records in assigned.values()]
        assert all(left.isdisjoint(right) for left, right in combinations(groups, 2))
        maps += 1
    assert maps == 81
    print('Lesson derivation:', maps, 'fixed maps tested with no overlapping group')

    cases = [('a', 'G', 2), ('b', '', 4), ('c', 'H', -1), ('d', 'H', True)]
    outcomes = [validate(case) for case in cases]
    assert outcomes == ['ok', 'missing group', 'negative', 'invalid type']
    assert validate(('z', 'H', 0)) == 'ok'
    print('DE-E01:', outcomes, 'zero accepted')

    amounts = quantities([('2', 's'), ('750', 'ms'), ('1.25', 's')])
    assert amounts == [2000, 750, 1250] and sum(amounts) == 4000
    try:
        quantities([('5', 'ticks')])
    except KeyError:
        print('DE-E02:', list(map(int, amounts)), int(sum(amounts)), 'unknown unit rejected')
    else:
        raise AssertionError('unknown unit accepted')

    records = [('A-07', 9), ('A-07', 9), ('B-01', 4), ('B-01', 6), ('C-11', 3)]
    classes = classify_by_key(records)
    assert classes == ([1, 5], [2], [3, 4])
    assert sum(map(len, classes)) == len(records) == 5
    print('DE-E03:', classes, 'kept, duplicate, conflict')

    train, test = {'s1', 's2', 's3'}, {'s2', 's4'}
    overlap = train & test
    test -= overlap
    assert overlap == {'s2'} and test == {'s4'} and train.isdisjoint(test)
    print('DE-E04:', sorted(overlap), 'before;', sorted(train), sorted(test), 'after')

    weights = dict(A=4, B=3, C=2, D=1)
    counts = Counter()
    for group, size in weights.items():
        counts[assignment[group]] += size
    total = sum(counts.values())
    ratios = [Fraction(counts[name], total) for name in splits]
    assert ratios == [Fraction(7, 10), Fraction(1, 5), Fraction(1, 10)]
    assert Fraction(15, 100) * total == Fraction(3, 2)
    print('DE-E05:', [counts[name] for name in splits], ratios, '15% requires 3/2 rows')

    first, second = b'id,value\nx,1\n', b'id,value\nx,2\n'
    hashes = [sha256(value).hexdigest() for value in (first, second, first)]
    assert hashes[0] == hashes[2] and hashes[0] != hashes[1]
    assert hashes[0] == 'f2e9291cd48d649c861ced06a2545e8937f0f7d0aaeeea23b68b5946c6471b5f'
    assert hashes[1] == 'd7b290461f633e30bcb28c8df8de78659872997ba7a5f77fdbc324c3e70e7b99'
    assert all(len(value) == 64 and int(value, 16) >= 0 for value in hashes)
    print('DE-E06:', hashes)

    train_values, eval_values = [2, 4, 6], [100, 102]
    mixed = train_values + eval_values
    averages = Fraction(sum(train_values), len(train_values)), Fraction(sum(mixed), len(mixed))
    centered = tuple(eval_values[0] - average for average in averages)
    assert averages == (4, Fraction(214, 5)) and centered == (96, Fraction(286, 5))
    print('DE-E07:', averages, centered)

    batches = [(2, 100), (3, 20)]
    rates = [Fraction(*batch) for batch in batches]
    pooled = Fraction(*(sum(values) for values in zip(*batches)))
    cutoff = Fraction(5, 100)
    flags = [rate > cutoff for rate in [*rates, pooled]]
    equal_weight = sum(rates) / len(rates)
    assert rates == [Fraction(2, 100), Fraction(15, 100)] and pooled == Fraction(1, 24)
    assert flags == [False, True, False] and equal_weight == Fraction(85, 1000)
    assert round(float(100 * pooled), 2) == 4.17
    print('DE-E08:', rates, pooled, equal_weight, flags)

    a, b = 'ABAAC', 'AAABC'
    disagreement = [i for i, (left, right) in enumerate(zip(a, b), 1) if left != right]
    agreement = Fraction(len(a) - len(disagreement), len(a))
    assert disagreement == [2, 4] and agreement == Fraction(3, 5)
    print('DE-E09:', agreement, disagreement)

    old, new = Fraction(12, 20), Fraction(7, 20)
    assert (old, new, new - old) == (Fraction(3, 5), Fraction(7, 20), -Fraction(1, 4))
    print('DE-E10:', old, new, (new - old) * 100, 'percentage points')

    events = [('e1', 2, 5), ('e2', 3, 3), ('e3', 5, 5)]
    as_of = [name for name, event, available in events if event <= 4 and available <= 4]
    event_only = [name for name, event, _ in events if event <= 4]
    assert as_of == ['e2'] and event_only == ['e1', 'e2']
    print('DE-E11:', as_of, 'event only', event_only)

    old_hits, new_hits = Fraction(8, 10), Fraction(6, 10)
    delta = new_hits - old_hits
    assert delta == -Fraction(1, 5)
    print('DE-E12:', old_hits, new_hits, delta * 100, 'percentage-point observed change')

    assert package == data_package(list(rows), assignment.copy())
    extra = ('r9', 'D', 'u', 8)
    assert data_package(rows + [extra], assignment)[3] == {'u'}
    print('Project:', 'identical rerun; cross-group content alert', {'u'})


if __name__ == '__main__':
    main()
