"""Check the simulated data governance exercises and all lesson calculations."""

from collections import defaultdict
from fractions import Fraction
from itertools import product


def reachable(start, adjacency):
    seen, pending = set(), list(adjacency.get(start, ()))
    while pending:
        item = pending.pop()
        if item not in seen:
            seen.add(item)
            pending.extend(adjacency.get(item, ()))
    return seen


def ancestors_without_inputs(version, inputs):
    return {item for item in reachable(version, inputs) | {version} if not inputs.get(item)}


def purposes_allowed(roots, evidence):
    return set.intersection(*(set(evidence[root]) for root in sorted(roots)))


def decide(states):
    if 'deny' in states:
        return 'deny'
    if 'pending' in states:
        return 'pending'
    return 'allow'


def inspect_version(evidence, version, day):
    if version not in evidence:
        return 'pending'
    start, end = evidence[version]
    if day < start:
        return 'not yet valid'
    return 'allow' if day < end else 'expired'


def main():
    example_inputs = {'C-v1': ('X-v1', 'B-v2'), 'X-v1': ('A-v1',)}
    roots = ancestors_without_inputs('C-v1', example_inputs)
    assert roots == {'A-v1', 'B-v2'} and len(roots) == 2
    whitelist = {'A-v1': {'eval', 'train'}, 'B-v2': {'eval', 'publish'}}
    purposes = ('eval', 'train', 'publish')
    example = [purpose in purposes_allowed(roots, whitelist) for purpose in purposes]
    assert example == [True, False, False]
    print('Lesson example:', sorted(roots), dict(zip(purposes, example)))

    power_set = [{p for p, include in zip(purposes, bits) if include}
                 for bits in product((False, True), repeat=len(purposes))]
    checked = 0
    for left, right in product(power_set, repeat=2):
        options = {'A-v1': left, 'B-v2': right}
        found = purposes_allowed(roots, options)
        direct = {purpose for purpose in purposes if all(purpose in options[root] for root in roots)}
        assert found == direct
        checked += 1
    assert checked == 64
    print('Lesson derivation:', checked, 'whitelist pairs, set and per-source decisions match')

    codes = {'S17': 'Fictional person'}
    can_link = 'S17' in codes
    assert can_link
    print('DG-E01:', can_link, 'link through separate authorized map')

    sample = [
        ('day1', 'network', 'p@example.invalid', 'A', 22),
        ('day1', 'network', 'q@example.invalid', 'B', 24),
        ('day1', 'storage', 'r@example.invalid', 'C', 35),
    ]
    counts = defaultdict(int)
    for date, category, *_ in sample:
        counts[date, category] += 1
    columns = 'date', 'category', 'count'
    rows = [(date, category, count) for (date, category), count in sorted(counts.items())]
    assert len(columns) == 3 and rows == [('day1', 'network', 2), ('day1', 'storage', 1)]
    print('DG-E02:', columns, rows, '(synthetic sample)')

    access = {'analyst': {'detail'}, 'reporter': {'summary'}}
    requests = [('analyst', 'detail'), ('reporter', 'detail'),
                ('reporter', 'summary'), ('external', 'summary')]
    permissions = [target in access.get(role, ()) for role, target in requests]
    assert permissions == [True, False, True, False]
    print('DG-E03:', permissions)

    start, duration = 2, 7
    end = start + duration
    retention = [start <= day < end for day in (1, 2, 8, 9)]
    assert end == 9 and retention == [False, True, True, False]
    print('DG-E04:', end, retention)

    whitelists = {'A': set(purposes), 'B': {'train', 'eval'}, 'C': {'eval', 'publish'}}
    first = whitelists['A'] & whitelists['B']
    intersection = purposes_allowed(set(whitelists), whitelists)
    assert first == {'train', 'eval'} and intersection == {'eval'}
    print('DG-E05:', sorted(first), sorted(intersection), len(intersection), 'passing')

    leaf_status = ['allow', 'pending', 'deny']
    decisions = decide(leaf_status), decide(leaf_status[:2])
    assert decisions == ('deny', 'pending')
    assert decide(['allow', 'allow']) == 'allow'
    print('DG-E06:', leaf_status, decisions)

    adjacency = {'A': ('X', 'Y'), 'B': ('Y',), 'X': ('M',), 'Y': ('N',)}
    affected = reachable('A', adjacency)
    assert affected == {'X', 'Y', 'M', 'N'} and 'B' not in affected
    print('DG-E07:', sorted(affected))

    disposition = ['allow', 'deny', 'allow', 'deny', 'allow']
    rejected = disposition.count('deny')
    rejection_rate = Fraction(rejected, len(disposition))
    assert (rejected, len(disposition), rejection_rate) == (2, 5, Fraction(2, 5))
    print('DG-E08:', rejected, '/', len(disposition), '=', rejection_rate * 100, '%')

    group_counts = [2, 8]
    visible = [count for count in group_counts if count >= 3]
    total = sum(group_counts)
    recovered = total - visible[0]
    assert visible == [8] and total == 10 and recovered == 2
    print('DG-E09:', visible, 'published alone;', recovered, 'inferable from total')

    evidence = {'v1': (2, 5)}
    versions = [('v1', 2), ('v1', 5), ('v2', 3), ('v1', 4)]
    decisions = [inspect_version(evidence, version, day) for version, day in versions]
    assert decisions == ['allow', 'expired', 'pending', 'allow']
    print('DG-E10:', decisions)

    documentation = [('R1', 'v1', True, True), ('R2', 'v2', True, False)]
    eligible = [record for record, _, fields, digest in documentation if fields and digest]
    pending = [(record, version) for record, version, fields, digest in documentation if not (fields and digest)]
    assert eligible == ['R1'] and pending == [('R2', 'v2')]
    print('DG-E11:', len(eligible), 'eligible;', len(pending), 'pending;', pending)

    reviewed = [True] * 6 + [False] * 4
    output = [True] * 5 + [False, True] + [False] * 3
    wrong_rejections = sum(expected and not granted for expected, granted in zip(reviewed, output))
    wrong_allows = sum(not expected and granted for expected, granted in zip(reviewed, output))
    false_reject_rate = Fraction(wrong_rejections, sum(reviewed))
    false_allow_rate = Fraction(wrong_allows, len(reviewed) - sum(reviewed))
    assert len(reviewed) == len(output) == 10
    assert (false_reject_rate, false_allow_rate) == (Fraction(1, 6), Fraction(1, 4))
    print('DG-E12:', false_reject_rate, false_allow_rate)

    audit_evidence = {'A-v1': (1, 4), 'B-v2': (2, 5)}
    assert all(inspect_version(audit_evidence, root, 2) == 'allow' for root in roots)
    assert inspect_version(audit_evidence, 'A-v1', 4) == 'expired'
    assert reachable('A-v1', {'A-v1': ('X-v1',), 'X-v1': ('C-v1',)}) == {'X-v1', 'C-v1'}
    print('Project: eval allowed at day 2; source A-v1 expired at day 4; review X-v1 and C-v1')


if __name__ == '__main__':
    main()
