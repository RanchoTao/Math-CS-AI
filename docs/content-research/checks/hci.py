"""Recompute the HCI lesson and exercise fixtures without participant data."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from statistics import median


def average(values):
    return F(sum(values), len(values))


def order_means(records):
    by_order = defaultdict(list)
    for order, a_time, b_time in records:
        by_order[order].append(a_time - b_time)
    return {order: average(differences) for order, differences in by_order.items()}


def summarize_events(events):
    by_subject = defaultdict(list)
    for subject, time, event in events:
        by_subject[subject].append((time, event))
    durations, errors, timeouts = [], 0, 0
    for activity in by_subject.values():
        start_time, first = activity[0]
        assert first == 'start'
        end_time, last = activity[-1]
        if last == 'confirm':
            durations.append(end_time - start_time)
        timeouts += last == 'timeout'
        errors += sum(event == 'error' for _, event in activity)
    return durations, errors, timeouts


def tabs_to_confirm(controls):
    for offset, control in enumerate(controls, 1):
        if control == 'confirm':
            return offset
    return None


def feedback(events):
    messages = {
        'pending': 'saving',
        'complete': 'saved',
        'error': 'save failed',
    }
    state = 'idle'
    transitions = {'idle': {'pending'}, 'pending': {'complete', 'error'}}
    history = []
    for event in events:
        if event not in transitions.get(state, set()):
            raise ValueError(f'bad transition: {state} -> {event}')
        state = event
        history.append(messages[state])
    return state == 'complete', history


def main():
    lesson_records = [('AB', 18, 12), ('AB', 20, 14),
                      ('BA', 15, 13), ('BA', 17, 15)]
    example = order_means(lesson_records)
    delta = (example['AB'] + example['BA']) / 2
    order_effect = (example['BA'] - example['AB']) / 2
    assert example == {'AB': 6, 'BA': 2}
    assert (delta, order_effect) == (4, -2)
    assert (delta - order_effect, delta + order_effect) == (6, 2)
    print('Lesson example:', example, delta, order_effect, 'seconds')

    schedule = [('13:30', False), ('14:00', True), ('15:00', True)]
    first_available = min(time for time, available in schedule if available)
    assert first_available == '14:00'
    print('HC-E01:', first_available)

    item, active, archived = 'fictional booking', {'fictional booking'}, set()
    active.remove(item)
    archived.add(item)
    actual = item in active, item in archived
    expected_permanent = False, False
    assert actual == (False, True) and expected_permanent != actual
    print('HC-E02:', actual, 'actual vs expected', expected_permanent)

    states_after_submit = [feedback(('pending', end)) for end in ('complete', 'error')]
    assert [result for result, _ in states_after_submit] == [True, False]
    try:
        feedback(('pending', 'pending'))
    except ValueError as error:
        print('HC-E03:', states_after_submit, 'duplicate while pending rejected:', str(error))
    else:
        raise AssertionError('a duplicate was started while the previous save was pending')

    successful = [24, 35, 37, 54]
    ratio = F(len(successful), len(successful) + 1)
    duration_median = median(successful)
    assert ratio == F(4, 5) and duration_median == 36
    print('HC-E04:', ratio * 100, '%;', duration_median, 'seconds; a 120-second timeout excluded from median')

    logs = [('P', 0, 'start'), ('P', 9, 'error'), ('P', 30, 'confirm'),
            ('Q', 0, 'start'), ('Q', 30, 'timeout')]
    durations, errors, timeouts = summarize_events(logs)
    assert durations == [30] and errors == timeouts == 1
    print('HC-E05:', len(durations), 'successful;', durations, errors, timeouts)

    ab, ba = 7, 3
    condition_delta, delta_second = F(ab + ba, 2), F(ba - ab, 2)
    assert condition_delta == 5 and delta_second == -2
    print('HC-E06:', condition_delta, delta_second)

    groups = ([6, 6, 6], [2])
    combined = average(groups[0] + groups[1])
    balanced = average([average(group) for group in groups])
    assert combined == 5 and balanced == 4
    print('HC-E07:', combined, balanced)

    costs = {'M': F('1.35'), 'P': F('1.10'), 'K': F('0.25')}
    lengths = tuple(sum(costs[action] for action in path) for path in ('MPKK', 'MKKK'))
    saving = lengths[0] - lengths[1]
    assert lengths == (F('2.95'), F('2.10')) and saving == F('0.85')
    print('HC-E08:', *map(float, (*lengths, saving)))

    old_keyboard = ('search', 'details')
    updated_keyboard = (*old_keyboard, 'confirm')
    assert tabs_to_confirm(old_keyboard) is None and tabs_to_confirm(updated_keyboard) == 3
    print('HC-E09:', tabs_to_confirm(old_keyboard), tabs_to_confirm(updated_keyboard))

    assert states_after_submit == [(True, ['saving', 'saved']), (False, ['saving', 'save failed'])]
    print('HC-E10:', states_after_submit)

    balance = Counter(order for order, *_ in lesson_records)
    assert balance == Counter({'AB': 2, 'BA': 2})
    assert all(a_time > 0 and b_time > 0 for _, a_time, b_time in lesson_records)
    print('HC-E11:', balance, 'all participants have both timestamps in the fixture')

    observed = [True, True, False, False, False]
    wording = [True, False, True, True, True]
    frequencies = F(sum(observed), len(observed)), F(sum(wording), len(wording))
    assert frequencies == (F(2, 5), F(4, 5))
    priorities = sorted([('cannot confirm', True), ('minor wording', False)], key=lambda item: not item[1])
    assert priorities[0][0] == 'cannot confirm'
    print('HC-E12:', frequencies, priorities)

    conditions = ['AB', 'AB', 'BA', 'BA']
    base_b = [14, 16, 13, 15]
    recreated = []
    for order, base in zip(conditions, base_b):
        current_a, current_b = base + delta, base
        if order == 'AB':
            current_b += order_effect
        else:
            current_a += order_effect
        recreated.append((order, current_a, current_b))
    assert recreated == lesson_records
    print('Project:', recreated, 'agrees with both order means, feedback and keyboard fixtures')


if __name__ == '__main__':
    main()
