"""Run with Python 3 to reproduce the lesson and all exercise results."""

from collections import deque
from fractions import Fraction
from random import Random


class RingQueue:
    def __init__(self, capacity):
        self.slots = [None] * capacity
        self.head = 0
        self.size = 0

    def items(self):
        return [self.slots[(self.head + i) % len(self.slots)] for i in range(self.size)]

    def push(self, value):
        if self.size == len(self.slots):
            self.slots = self.items() + [None] * self.size
            self.head = 0
        position = (self.head + self.size) % len(self.slots)
        self.slots[position] = value
        self.size += 1

    def pop(self):
        if self.size == 0:
            raise IndexError("empty queue")
        value = self.slots[self.head]
        self.slots[self.head] = None
        self.head = (self.head + 1) % len(self.slots)
        self.size -= 1
        return value


def append_cost(num_items):
    capacity = 1
    copied = []
    trigger = []
    for size in range(num_items):
        if size == capacity:
            copied.append(size)
            trigger.append(size + 1)
            capacity *= 2
    return trigger, copied, capacity, sum(copied) + num_items


def first_error(text):
    expected = {")": "(", "]": "["}
    stack = []
    for i, ch in enumerate(text):
        if ch in "([":
            stack.append(ch)
        else:
            if not stack or stack[-1] != expected[ch]:
                return i
            stack.pop()
    return len(text) if stack else None


def reverse_chain(head):
    prev = None
    current = head
    while current is not None:
        following = current["next"]
        current["next"] = prev
        prev, current = current, following
    return prev


def bst_add(tree, key):
    if tree is None:
        return key, None, None
    value, left, right = tree
    if key < value:
        return value, bst_add(left, key), right
    if key > value:
        return value, left, bst_add(right, key)
    return tree


def bst_find(tree, key):
    path = []
    while tree is not None:
        value, left, right = tree
        path.append(value)
        if value == key:
            return path, True
        tree = left if key < value else right
    return path, False


def inorder(tree):
    if tree is None:
        return []
    value, left, right = tree
    return inorder(left) + [value] + inorder(right)


def valid_bst(tree, lower=None, upper=None):
    if tree is None:
        return True
    key, left, right = tree
    if (lower is not None and key <= lower) or (upper is not None and key >= upper):
        return False
    return valid_bst(left, lower, key) and valid_bst(right, key, upper)


def heap_push(heap, item, key):
    heap.append(item)
    trace = []
    child = len(heap) - 1
    while child > 0:
        parent = (child - 1) // 2
        if key(heap[parent]) >= key(heap[child]):
            break
        heap[parent], heap[child] = heap[child], heap[parent]
        trace.append((child, parent, heap[:]))
        child = parent
    return trace


def heap_pop(heap, key):
    largest = heap[0]
    last = heap.pop()
    if not heap:
        return largest, [], []
    heap[0] = last
    after_replacement = heap[:]
    trace = []
    parent = 0
    while 2 * parent + 1 < len(heap):
        child = 2 * parent + 1
        if child + 1 < len(heap) and key(heap[child + 1]) > key(heap[child]):
            child += 1
        if key(heap[parent]) >= key(heap[child]):
            break
        heap[parent], heap[child] = heap[child], heap[parent]
        trace.append((parent, child, heap[:]))
        parent = child
    return largest, after_replacement, trace


def is_max_heap(heap):
    return all(heap[(i - 1) // 2] >= heap[i] for i in range(1, len(heap)))


class ChainedMap:
    def __init__(self, capacity):
        self.buckets = [[] for _ in range(capacity)]

    def locate(self, key):
        bucket = self.buckets[key % len(self.buckets)]
        for i, (stored, _) in enumerate(bucket):
            if stored == key:
                return bucket, i, i + 1
        return bucket, None, len(bucket)

    def set(self, key, value):
        bucket, index, _ = self.locate(key)
        if index is None:
            bucket.append((key, value))
        else:
            bucket[index] = key, value

    def get(self, key):
        bucket, index, comparisons = self.locate(key)
        return (None if index is None else bucket[index][1]), comparisons

    def delete(self, key):
        bucket, index, _ = self.locate(key)
        if index is None:
            raise KeyError(key)
        del bucket[index]

    def load(self):
        return Fraction(sum(map(len, self.buckets)), len(self.buckets))


def bfs(adjacency, source):
    distance = [None] * len(adjacency)
    parent = [None] * len(adjacency)
    distance[source] = 0
    queue = deque([source])
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor in adjacency[vertex]:
            if distance[neighbor] is None:
                distance[neighbor] = distance[vertex] + 1
                parent[neighbor] = vertex
                queue.append(neighbor)
    return order, distance, parent


def main():
    for n in range(1, 257):
        _, copied, _, writes = append_cost(n)
        assert sum(copied) < 2 * n and writes < 3 * n
    print("lesson doubling: verified copy bound for n=1..256")

    ring = RingQueue(5)
    linear = deque()
    for value in "ABCD":
        ring.push(value)
        linear.append(value)
    for value in "ABC":
        assert ring.pop() == linear.popleft() == value
    for value in "EFG":
        ring.push(value)
        linear.append(value)
    initial = (ring.slots[:], ring.items(), ring.head)
    assert initial == (["F", "G", None, "D", "E"], list("DEFG"), 3)
    next_value = ring.pop()
    assert next_value == linear.popleft() == "D"
    assert ring.items() == list(linear) == list("EFG") and ring.head == 4
    print("lesson circular queue:", initial, next_value, ring.items(), ring.head)

    trigger, copied, _, _ = append_cost(5)
    assert trigger[-1] == 5 and copied[-1] == 4
    invalid = (8, (4, None, (11, None, None)), None)
    assert not valid_bst(invalid)
    assert is_max_heap([20, 14, 17]) and [20, 14, 17] != [20, 17, 14]
    assert 7 % 5 == 12 % 5 == 2
    print("misconceptions: copies at 5th append=4; invalid BST; unsorted heap; bucket 2")

    array = [15, 21, 8, 34, 55, None, None, None]
    n = 5
    insertion_moves = 0
    for i in range(n, 1, -1):
        array[i] = array[i - 1]
        insertion_moves += 1
    array[1] = 5
    n += 1
    after_insert = array[:n]
    deletion_moves = 0
    for i in range(3, n - 1):
        array[i] = array[i + 1]
        deletion_moves += 1
    n -= 1
    array[n] = None
    assert after_insert == [15, 5, 21, 8, 34, 55]
    assert array[:n] == [15, 5, 21, 34, 55]
    assert (insertion_moves, deletion_moves) == (4, 2)
    print("DS-E01:", after_insert, insertion_moves, array[:n], deletion_moves)

    grow = append_cost(13)
    assert grow == ([2, 3, 5, 9], [1, 2, 4, 8], 16, 28)
    assert sum(grow[1]) == 15
    print("DS-E02:", grow, "total copied", sum(grow[1]))

    errors = [first_error(s) for s in ("([[]])([)]", "([]", "", "]")]
    assert errors == [8, 3, None, 0] and first_error("([])[]") is None
    print("DS-E03:", errors)

    nodes = [{"value": value} for value in (4, 9, 2, 9)]
    for i, node in enumerate(nodes):
        node["next"] = nodes[i + 1] if i + 1 < len(nodes) else None
    reversed_head = reverse_chain(nodes[0])
    reversed_values = []
    for original_node in reversed(nodes):
        assert reversed_head is original_node
        reversed_values.append(reversed_head["value"])
        reversed_head = reversed_head["next"]
    assert reversed_values == [9, 2, 9, 4]
    assert reversed_head is None and reverse_chain(None) is None
    print("DS-E04:", reversed_values, "same four objects and empty check")

    queue = RingQueue(4)
    for value in (16, 27, 35):
        queue.push(value)
    assert [queue.pop(), queue.pop()] == [16, 27] and (queue.head, queue.size) == (2, 1)
    for value in (48, 52, 63):
        queue.push(value)
    full = (queue.slots[:], queue.items())
    assert full == ([52, 63, 35, 48], [35, 48, 52, 63])
    queue.push(71)
    assert queue.head == 0
    expanded = queue.slots[:]
    out = [queue.pop() for _ in range(5)]
    assert expanded == [35, 48, 52, 63, 71, None, None, None]
    assert out == [35, 48, 52, 63, 71]
    try:
        queue.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("empty pop must raise")
    rng = Random(49)
    linear.clear()
    for step in range(300):
        if linear and rng.randrange(2):
            assert queue.pop() == linear.popleft()
        else:
            queue.push(step)
            linear.append(step)
        assert queue.items() == list(linear)
    print("DS-E05:", full, expanded, out, "300 independent queue comparisons")

    keys = [10, 4, 15, 2, 7, 13, 19, 6]
    tree = None
    for value in keys:
        tree = bst_add(tree, value)
    paths = bst_find(tree, 6), bst_find(tree, 9)
    assert paths == (([10, 4, 7, 6], True), ([10, 4, 7], False))
    inorder_keys = inorder(tree)
    assert inorder_keys == [2, 4, 6, 7, 10, 13, 15, 19] == sorted(keys)
    print("DS-E06:", paths, inorder_keys)

    trees = (
        (8, (4, None, (11, None, None)), (12, None, None)),
        (8, (4, None, (6, None, None)), (12, None, None)),
        (8, None, (8, None, None)),
        None,
    )
    checks = [valid_bst(tree) for tree in trees]
    assert checks == [False, True, False, True]
    print("DS-E07:", checks)

    def identity(value):
        return value

    heap = [20, 14, 17, 5, 8, 16]
    swaps_up = heap_push(heap, 22, identity)
    assert swaps_up == [
        (6, 2, [20, 14, 22, 5, 8, 16, 17]),
        (2, 0, [22, 14, 20, 5, 8, 16, 17]),
    ]
    assert is_max_heap(heap)
    largest, replacement, swaps_down = heap_pop(heap, identity)
    assert largest == 22 and replacement == [17, 14, 20, 5, 8, 16]
    assert swaps_down == [(0, 2, [20, 14, 17, 5, 8, 16])] and is_max_heap(heap)
    print("DS-E08:", swaps_up, largest, replacement, swaps_down)

    def priority(entry):
        return entry[:2]

    def scheduled_names(tasks):
        queue = []
        for i, (value, name) in enumerate(tasks):
            heap_push(queue, (value, -i, name), priority)
        return [heap_pop(queue, priority)[0][2] for _ in range(len(tasks))]

    tasks = [(2, "灯"), (5, "闸"), (5, "泵"), (3, "铃")]
    scheduled = scheduled_names(tasks)
    assert scheduled == ["闸", "泵", "铃", "灯"]
    assert scheduled_names([(5, "丙"), (5, "甲"), (5, "甲")]) == ["丙", "甲", "甲"]
    extra_tasks = [(rng.randrange(6), i) for i in range(100)]
    expected_names = [name for _, name in sorted(extra_tasks, key=lambda item: -item[0])]
    assert scheduled_names(extra_tasks) == expected_names
    print("DS-E09:", scheduled, "100 tasks agree with stable sort")

    table = ChainedMap(5)
    assert len({id(bucket) for bucket in table.buckets}) == 5
    for key, value in ((12, "a"), (7, "b"), (3, "c"), (17, "d"), (7, "B")):
        table.set(key, value)
    before = (table.buckets[2][:], table.buckets[3][:], table.load())
    assert before == ([(12, "a"), (7, "B"), (17, "d")], [(3, "c")], Fraction(4, 5))
    missing = table.get(22)
    assert missing == (None, 3)
    table.delete(12)
    after = (table.buckets[2][:], table.load(), table.get(17))
    assert after == ([(7, "B"), (17, "d")], Fraction(3, 5), ("d", 2))
    print("DS-E10:", before, missing, after)

    edges = ((0, 1), (0, 3), (1, 3), (2, 0), (3, 2))
    matrix = [[0] * 5 for _ in range(5)]
    adjacency = [[] for _ in range(5)]
    for source, target in edges:
        matrix[source][target] = 1
        adjacency[source].append(target)
    assert adjacency == [[1, 3], [3], [0], [2], []]
    assert matrix == [[0, 1, 0, 1, 0], [0, 0, 0, 1, 0], [1, 0, 0, 0, 0],
                      [0, 0, 1, 0, 0], [0, 0, 0, 0, 0]]
    total_cells = sum(map(len, matrix))
    total_neighbors = sum(map(len, adjacency))
    isolated = [i for i, row in enumerate(adjacency) if not row and not any(matrix[j][i] for j in range(5))]
    assert (total_cells, total_neighbors, len(adjacency), isolated) == (25, 5, 5, [4])
    print("DS-E11:", adjacency, matrix, total_cells, total_neighbors, isolated)

    graph = [[1, 2], [3], [1, 3, 4], [0, 4], [], []]
    route = bfs(graph, 0)
    assert route == ([0, 1, 2, 3, 4], [0, 1, 1, 2, 2, None], [None, 0, 0, 1, 2, None])
    order, distances, parents = route
    assert len(order) == len(set(order))
    for vertex in order[1:]:
        pred = parents[vertex]
        assert vertex in graph[pred] and distances[vertex] == distances[pred] + 1
    print("DS-E12:", route)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
