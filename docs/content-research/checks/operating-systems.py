"""Reproduce the numerical examples and finite OS model traces."""

from collections import deque
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import os


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def resolve(entry, offset, page_size, operation):
    if entry is None:
        return 'unmapped', None
    frame, permissions = entry
    if operation not in permissions:
        return 'permission', None
    return 'ok', frame * page_size + offset


def translate(pages, address, page_size, operation='r'):
    page, offset = divmod(address, page_size)
    status, physical = resolve(pages.get(page), offset, page_size, operation)
    return page, offset, status, physical


def tlb_trace(tables, accesses, page_size, flush_on_switch):
    cache = {}
    prior_space = None
    outputs = []
    for space, address, operation in accesses:
        if flush_on_switch and space != prior_space:
            cache.clear()
        prior_space = space
        page, offset = divmod(address, page_size)
        key = (space, page)
        hit = key in cache
        if hit:
            entry = cache[key]
        else:
            entry = tables[space].get(page)
            if entry is not None:
                cache[key] = entry
        status, physical = resolve(entry, offset, page_size, operation)
        outputs.append((space, page, offset, hit, status, physical))
    return outputs


def round_robin(jobs, quantum):
    pending = deque(jobs.items())
    time = 0
    finish = {}
    timeline = []
    while pending:
        job, left = pending.popleft()
        duration = min(left, quantum)
        timeline.append((job, time, time + duration))
        time += duration
        if left == duration:
            finish[job] = time
        else:
            pending.append((job, left - duration))
    return timeline, finish


def page_trace(accesses, capacity, lru):
    queue = deque()
    trace = []
    for page in accesses:
        hit = page in queue
        if hit and lru:
            queue.remove(page)
            queue.append(page)
        if not hit:
            if len(queue) == capacity:
                queue.popleft()
            queue.append(page)
        trace.append((hit, list(queue)))
    return trace


def simple_buffer(actions, capacity):
    values = deque()
    results = []
    for command, value in actions:
        if command == 'put':
            if len(values) == capacity:
                results.append('WAIT')
            else:
                values.append(value)
                results.append('OK')
        elif values:
            results.append(values.popleft())
        else:
            results.append('WAIT')
    return results


def replay_creation(state, logged, committed, name):
    return state | {name} if logged and committed else state.copy()


def main():
    a = {2: (6, 'r')}
    b = {2: (4, 'r')}
    check('Lesson | two mappings and unmapped access',
          [translate(a, 2789, 1024), translate(b, 2789, 1024), translate(a, 3120, 1024)],
          [(2, 741, 'ok', 6885), (2, 741, 'ok', 4837), (3, 48, 'unmapped', None)])
    check('Lesson | reverse each physical address into frame and offset',
          [divmod(address, 1024) for address in (6885, 4837)], [(6, 741), (4, 741)])
    for exponent in (2, 4, 8, 10):
        page_size = 1 << exponent
        for address in range(3 * page_size):
            page, offset = divmod(address, page_size)
            assert (page, offset) == (address >> exponent, address & (page_size-1))
            assert divmod(7 * page_size + offset, page_size) == (7, offset)
    print('Lesson | quotient, mask and offset invariance spot checks passed')

    threads = {'T1': 'running', 'T2': 'ready'}
    threads.update(T1='blocked', T2='running')
    after_read = dict(threads)
    threads['T1'] = 'ready'
    check('OS-E01 | blocking on read and device wake-up', (after_read, threads),
          ({'T1': 'blocked', 'T2': 'running'}, {'T1': 'ready', 'T2': 'running'}))

    service = {'A': 5, 'B': 3, 'C': 1}
    timeline, completed = round_robin(service, quantum=2)
    wait = {job: completed[job] - duration for job, duration in service.items()}
    check('OS-E02 | schedule, completion, waits and average',
          (timeline, completed, wait, Fraction(sum(wait.values()), len(wait))),
          ([('A', 0, 2), ('B', 2, 4), ('C', 4, 5), ('A', 5, 7), ('B', 7, 8), ('A', 8, 9)],
           {'A': 9, 'B': 8, 'C': 5}, {'A': 4, 'B': 5, 'C': 4}, Fraction(13, 3)))

    holders = {'L': 'T1', 'R': 'T2'}
    requested = {'T1': 'R', 'T2': 'L'}
    wait_for = {thread: holders[key] for thread, key in requested.items()}
    ascending = [(thread, other) for thread, other in wait_for.items()
                 if next(key for key, holder in holders.items() if holder == thread) < requested[thread]]
    check('OS-E03 | wait graph before and after rejecting descending acquisition',
          (wait_for, ascending), ({'T1': 'T2', 'T2': 'T1'}, [('T1', 'T2')]))

    actions = [('put', 'A'), ('put', 'B'), ('put', 'C'), ('get', None),
               ('put', 'C'), ('get', None), ('get', None), ('get', None)]
    check('OS-E04 | bounded FIFO status and contents returned', simple_buffer(actions, 2),
          ['OK', 'OK', 'WAIT', 'A', 'OK', 'B', 'C', 'WAIT'])

    page, offset, status, physical = translate({6: (9, 'r')}, 1543, 256)
    check('OS-E05 | page, offset, status, decimal and padded hexadecimal address',
          (page, offset, status, physical, f'0x{physical:04x}'), (6, 7, 'ok', 2311, '0x0907'))

    pages = {1: (5, 'r')}
    printed = [translate(pages, address, 256, action) for address, action in
               ((272, 'r'), (272, 'w'), (530, 'r'))]
    check('OS-E06 | successful read, permission, missing mapping',
          printed, [(1, 16, 'ok', 1296), (1, 16, 'permission', None), (2, 18, 'unmapped', None)])

    sequence = [0, 1, 2, 0, 3, 0, 4, 2, 3]
    for name, lru, expected_hit, expected_faults in (
        ('FIFO', False, [4], 8), ('LRU', True, [4, 6], 7),
    ):
        details = page_trace(sequence, 3, lru)
        steps_hit = [i for i, (hit, _) in enumerate(details, 1) if hit]
        check(f'OS-E07 | {name} hit positions, faults, final order',
              (steps_hit, len(sequence)-len(steps_hit), details[-1][1]),
              (expected_hit, expected_faults, [4, 2, 3]))
        print(f'OS-E07 | {name} all steps:', details)

    hit, miss = 4 + 90, 4 + 2*90
    expected = Fraction(9, 10)*hit + Fraction(1, 10)*miss
    check('OS-E08 | hit, miss and average latency in ns', (hit, miss, expected), (94, 184, 103))

    block, address_length, direct = 256, 4, 3
    indirect = block // address_length
    logical, offset = divmod(1000, block)
    check('OS-E09 | indirect addresses, total data blocks, bytes, indirect index, offset',
          (indirect, direct+indirect, block*(direct+indirect), logical-direct, offset),
          (64, 67, 17152, 0, 232))

    before_commit = replay_creation(set(), True, False, 'n')
    before_home_write = replay_creation(set(), True, True, 'n')
    after_second_replay = replay_creation(before_home_write, True, True, 'n')
    check('OS-E10 | recovery before and after commit and second replay',
          (before_commit, before_home_write, after_second_replay), (set(), {'n'}, {'n'}))

    directory = {'p': 7, 'q': 7}
    open_inode = 7
    links = [len(directory)]
    for name in ('p', 'q'):
        directory.pop(name)
        links.append(len(directory))
    accessible = open_inode == 7  # The handle still owns a reference.
    open_inode = None
    check('OS-E11 | counts and access before/after handle closes',
          (links, accessible, open_inode == 7), ([2, 1, 0], True, False))
    if os.name == 'posix':
        with TemporaryDirectory() as temp:
            first = Path(temp) / 'p'
            second = Path(temp) / 'q'
            first.write_bytes(b'inode')
            os.link(first, second)
            with first.open('rb') as source:
                first.unlink()
                second.unlink()
                check('OS-E11 | POSIX open-handle read after both unlinks', source.read(), b'inode')

    tables = {'A': a, 'B': b}
    accesses = [('A', 2789, 'r'), ('A', 2800, 'r'), ('B', 2789, 'r'), ('B', 2800, 'r'), ('A', 2789, 'r')]
    for flush, hits in [(False, [False, True, False, True, True]),
                        (True, [False, True, False, True, False])]:
        records = tlb_trace(tables, accesses, 1024, flush)
        check(f'OS-E12 | flush_on_switch={flush}, addresses and hit flags',
              ([r[-1] for r in records], [r[3] for r in records]),
              ([6885, 6896, 4837, 4848, 6885], hits))

    project_accesses = accesses + [('A', 2790, 'w'), ('A', 3120, 'r')]
    runs = [tlb_trace(tables, project_accesses, 1024, flush) for flush in (False, True)]
    check('Project | both schemes agree on translations and failures',
          ([row[-2:] for row in runs[0]], [row[-2:] for row in runs[1]]),
          ([('ok', 6885), ('ok', 6896), ('ok', 4837), ('ok', 4848), ('ok', 6885),
            ('permission', None), ('unmapped', None)],)*2)
    check('Project | page-table checks under tagged and flushed models',
          [sum(not entry[3] for entry in run) for run in runs], [3, 4])
    print('PASS: lesson, all 12 exercises and the virtual address simulator')


if __name__ == '__main__':
    main()
