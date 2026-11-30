from collections import Counter
from itertools import combinations, pairwise
from statistics import median
from fractions import Fraction


def messages(cores, other_sharers):
    return dict(directory=2 + 2*other_sharers, broadcast_copy=2 + 2*(cores-1))


main = messages(8, 3)
assert main == {'directory': 8, 'broadcast_copy': 16}
assert main['broadcast_copy'] - main['directory'] == 8
print('主例', main)


def mesi_trace(initial, operations):
    state = ['I', 'I']
    memory = initial
    dirty_value = None
    trace = []
    for core, action, argument in operations:
        other = 1 - core
        if action == 'read':
            if state[core] == 'I':
                if state[other] == 'M':
                    memory = dirty_value
                    dirty_value = None
                if state[other] == 'I':
                    state[core] = 'E'
                else:
                    state[core] = state[other] = 'S'
            value = dirty_value if state[core] == 'M' else memory
        else:
            state[core] = 'M'
            state[other] = 'I'
            dirty_value = value = argument
        assert 'M' not in state or state[1-state.index('M')] == 'I'
        trace.append((tuple(state), value, memory))
    return trace


trace = mesi_trace(7, [(0, 'read', None), (1, 'read', None), (1, 'write', 11), (0, 'read', None)])
assert trace == [(('E','I'), 7, 7), (('S','S'), 7, 7), (('I','M'), 11, 7), (('S','S'), 11, 11)]
print('MCA-E01', trace)


def ownership_changes(addresses, writes, line_size=64):
    owned = {}
    invalidations = 0
    for core in writes:
        address = addresses[core]
        line = address // line_size
        assert (address+7)//line_size == line
        invalidations += line in owned and owned[line] != core
        owned[line] = core
    return invalidations


shared = (0x1000, 0x1038)
padded = (0x1000, 0x1040)
seq = [0, 1] * 3
assert divmod(shared[1], 64)[1] == 56
assert divmod(padded[1], 64)[0] - divmod(padded[0], 64)[0] == 1
assert (ownership_changes(shared, seq), ownership_changes(padded, seq)) == (5, 0)
print('MCA-E02', ownership_changes(shared, seq), ownership_changes(padded, seq))

big = messages(16, 5)
assert big == {'directory': 12, 'broadcast_copy': 32}
assert big['broadcast_copy'] - big['directory'] == 20
print('MCA-E03', big, '节省 20 份')

directory_bytes = tuple(4096*cores//8 for cores in (64, 128))
assert directory_bytes == (32768, 65536)
assert tuple(b//1024 for b in directory_bytes) == (32, 64)
print('MCA-E04', directory_bytes, '32/64 KiB')


def directory_shared_read(memory, current_owner, cache, requester):
    events = [('forward', current_owner), ('supply', cache[current_owner])]
    latest = events[-1][1]
    memory = latest
    events.extend((('memory_update', memory), ('grant_read', requester)))
    return events, latest, memory, {current_owner, requester}


events, value, memory, shared_by = directory_shared_read(4, 2, {2: 9}, 5)
assert events == [('forward',2), ('supply',9), ('memory_update',9), ('grant_read',5)]
assert (value, memory, shared_by) == (9, 9, {2, 5})
print('MCA-E05', events, shared_by)


def interleavings(left, right):
    size = len(left) + len(right)
    for left_places in combinations(range(size), len(left)):
        left_iter, right_iter = iter(left), iter(right)
        yield tuple(next(left_iter) if i in left_places else next(right_iter) for i in range(size))


def sc_result(trace):
    memory = {}
    result = {}
    for action, address, value_or_core in trace:
        if action == 'W':
            memory[address] = value_or_core
        else:
            result[value_or_core] = memory.get(address, 0)
    return tuple(result[i] for i in sorted(result))


left = [('W','x',1), ('R','y',0)]
right = [('W','y',1), ('R','x',1)]
outcomes = Counter(map(sc_result, interleavings(left, right)))
assert outcomes == {(0,1):1, (1,0):1, (1,1):4}
print('MCA-E06', sorted(outcomes.items()))

producer = [('W','D',5), ('W','F',1)]
consumer = [('R','F',0), ('R','D',1)]
fenced = set(map(sc_result, interleavings(producer, consumer)))
assert {data for flag, data in fenced if flag == 1} == {5}
assert {data for flag, data in fenced if flag == 0} == {0, 5}
print('MCA-E07', 'flag=1 时 D 的值', 5)


global_memory = {'X':0, 'Y':0}
buffers = [{'X':1}, {'Y':1}]
reads = tuple(buffers[0].get(address, global_memory[address]) for address in ('X','Y'))
for buffer in buffers:
    global_memory.update(buffer)
assert reads == (1, 0) and global_memory == {'X':1, 'Y':1}
print('MCA-E08', reads, global_memory)


def xy_path(start, end):
    path = [start]
    for dimension in (0, 1):
        while path[-1][dimension] != end[dimension]:
            step = list(path[-1])
            step[dimension] += 1 if step[dimension] < end[dimension] else -1
            path.append(tuple(step))
    return tuple(path)


forward = xy_path((0,0), (2,1))
backward = xy_path((2,1), (0,0))
hops = sum(1 for path in (forward, backward) for _ in pairwise(path))
assert forward == ((0,0), (1,0), (2,0), (2,1)) and backward == ((2,1), (1,1), (0,1), (0,0))
assert hops == 6 and 2*hops+8 == 20
print('MCA-E09', forward, backward, '20 ns')

cut = [((x,y),(x+1,y)) for x in range(3) for y in range(4) if x < 2 <= x+1]
capacity = 16*len(cut)
backlog = 0
for _ in range(10):
    backlog = max(backlog + 100 - capacity, 0)
assert len(cut) == 4 and capacity == 64 and backlog == 360
print('MCA-E10', len(cut), capacity, backlog)


def counter_interleaving(operations):
    counter = 0
    reads = {}
    for core, operation in operations:
        if operation == 'read':
            reads[core] = counter
        elif operation == 'write':
            counter = reads[core] + 1
        else:
            reads[core] = counter
            counter += 1
    return counter, tuple(reads.values())


split = [(0,'read'), (1,'read'), (0,'write'), (1,'write')]
rmw = [(0,'fetch_add'), (1,'fetch_add')]
assert counter_interleaving(split) == (1, (0,0))
assert counter_interleaving(rmw) == (2, (0,1))
print('MCA-E11', counter_interleaving(split), counter_interleaving(rmw))

same_time = median((80,81,100,82,79))
separate_time = median((38,41,39,40,70))
ratio = Fraction(same_time, separate_time)
assert (same_time, separate_time, ratio) == (81, 40, Fraction(81,40))
print('MCA-E12', same_time, separate_time, float(ratio), '模拟数据')
