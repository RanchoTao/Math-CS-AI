"""Reproduce synthetic measurements and defensive policy checks."""
from fractions import Fraction
from hashlib import sha256


def pcr(events):
    value = bytes(32)
    for event in events:
        value = sha256(value + sha256(event).digest()).digest()
    return value


def check_report(events, expected, algorithm, required, reference=None):
    if algorithm != required:
        return 'profile mismatch'
    if pcr(events) != expected:
        return 'measurement mismatch'
    if reference is not None and events != reference:
        return 'reference mismatch'
    return 'pass'


def fresh(expected, actual, issued, received, window):
    return expected == actual and 0 <= received - issued <= window


def label(index, *result):
    print(f'TC-E{index:02d}', *result)


def main():
    reference = (b'FW', b'OS')
    full = pcr(reference)
    fingerprints = tuple(pcr(seq).hex() for seq in (reference[:1], reference, reference[::-1]))
    assert fingerprints == (
        '5508ba92b8d8aa5033bbfd2e9270d6ffe145ca2e4ab5d9fda11acb19f61a52a7',
        'e436ec6476baa2c72bf6891a720a0b0d67ab3cfb7de8248b08451528dddaa8c2',
        '114792fed038d90f9986795f518724cd43c089416958cfd3133008cbc9adf4a6',
    )
    print('Example', *fingerprints)

    dependencies = {'payload': {'loader', 'policy', 'checked-execution-path'},
                    'loader': {'root'}, 'root': {'root-keys'}}
    needed = {'payload'}
    while True:
        extension = needed | set().union(*(dependencies.get(x, set()) for x in needed))
        if needed == extension:
            break
        needed = extension
    assert needed - {'payload'} == {'root', 'root-keys', 'loader', 'policy', 'checked-execution-path'}
    label(1, sorted(needed - {'payload'}))
    accepted = [valid and image in {'A', 'B'} and image not in {'B'}
                for image, valid in [('A', True), ('B', True), ('C', True)]]
    assert accepted == [True, False, False] and sum(accepted) == 1
    label(2, accepted, sum(accepted), len(accepted)-sum(accepted))

    observed = [pcr(seq).hex() for seq in ((b'A',), (b'A', b'B'), (b'A', b'A'))]
    assert [s[:8] for s in observed] == ['fc1ce47c', '86f38b45', '1943d78f']
    label(3, observed)
    outcomes = [check_report(events, full, alg, required) for events, alg, required in (
        (reference, 'sha256', 'sha256'),
        (reference[:1], 'sha256', 'sha256'),
        (reference, 'sha256', 'other'),
    )]
    assert outcomes == ['pass', 'measurement mismatch', 'profile mismatch']
    label(4, outcomes)
    observations = [('N1', 59), ('N1', 61), ('N0', 53)]
    delays = [time - 50 for _, time in observations]
    outcomes = [fresh('N1', nonce, 50, time, 10) for nonce, time in observations]
    assert delays == [9, 11, 3] and outcomes == [True, False, False]
    assert fresh('N1', 'N1', 50, 60, 10)
    label(5, delays, outcomes)
    outcomes = [('compliant', audience == 'data' and can_read)
                for audience, can_read in [('data', True), ('other', True), ('data', False)]]
    assert outcomes == [('compliant', True), ('compliant', False), ('compliant', False)]
    label(6, outcomes)
    constraints = {'confidentiality': {'isolation', 'valid-boundary-code'},
                   'purpose': {'inside-authorization', 'bounded-outputs'},
                   'availability': {'host-schedules'}}
    assumptions = {'isolation', 'valid-boundary-code'}
    guaranteed = [goal for goal, requirements in constraints.items() if requirements <= assumptions]
    assert guaranteed == ['confidentiality']
    label(7, guaranteed, sorted(set(constraints) - set(guaranteed)))
    means = [Fraction(sum(samples), len(samples)) for samples in ((4, 4, 5), (8, 9, 8))]
    assert means == [Fraction(13, 3), Fraction(25, 3)] and means[1] - means[0] == 4
    label(8, means, means[1] - means[0])
    images = [(6, True), (8, True), (9, False)]
    permitted = [version for version, signed in images if signed and version >= 7]
    assert permitted == [8]
    label(9, permitted)
    newer = (b'FW', b'OS2')
    outcomes = [check_report(events, report, 'sha256', 'sha256', reference)
                for events, report in [(reference, full), (reference[:1], full), (newer, pcr(newer))]]
    assert pcr(newer).hex().startswith('69dc85b2')
    assert outcomes == ['pass', 'measurement mismatch', 'reference mismatch']
    label(10, outcomes, pcr(newer).hex())
    collect_challenge_sign = [(0, 1, 3), (2, 1, 3)]
    assert all(receive < signed for _, receive, signed in collect_challenge_sign)
    assert [collect < receive for collect, receive, _ in collect_challenge_sign] == [True, False]
    label(11, collect_challenge_sign, 'both sign after the challenge')
    rates = (Fraction(18, 20), Fraction(20-18, 20), Fraction(1, 10), Fraction(0, 5))
    assert rates == (Fraction('0.9'), Fraction('0.1'), Fraction('0.1'), 0)
    label(12, *rates)


if __name__ == '__main__':
    main()
