from collections import Counter
from fractions import Fraction as F
from heapq import heappop, heappush


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def shortest(edges, start, goal):
    queue = [(0, (start,))]
    visited = set()
    while queue:
        cost, path = heappop(queue)
        node = path[-1]
        if node in visited:
            continue
        visited.add(node)
        if node == goal:
            return cost, path
        for target, weight in edges.get(node, []):
            heappush(queue, (cost+weight, path+(target,)))
    return None


def main():
    edges = {'A': [('B', 1), ('C', 2), ('S', 2)], 'B': [('G', 3)], 'C': [('G', 1)], 'S': [('A', 2), ('G', 8)]}
    cost, path = shortest(edges, 'A', 'G')
    show('主例', (cost, path, 2+cost), (3, ('A', 'C', 'G'), 5))
    confirmed = (True, None)
    goal_status = False if False in confirmed else None if None in confirmed else True
    show('PL-E01', goal_status, None)
    receipts = [(1, True), (2, False), (3, True)]
    show('PL-E02', (sum(ok for _, ok in receipts), [i for i, ok in receipts if not ok]), (2, [2]))
    finish_a, finish_b = 2, 3
    finish_c = finish_a+4
    show('PL-E03', max(finish_b, finish_c)+1, 7)
    print('PL-E04: 无已完成项时两项均无合法的第一步')
    edges['C'] = []
    cost, path = shortest(edges, 'A', 'G')
    show('PL-E05', (path, 2+cost), (('A', 'B', 'G'), 6))
    show('PL-E06', (5-2, cost, cost<=5-2), (3, 4, False))
    show('PL-E07', (3+3*2, 3+2*2), (9, 7))
    show('PL-E08', (3*F(2, 3)+1)/4, F(3, 4))
    reports = [(5, 'success'), (5, 'success')]
    show('PL-E09', len({i for i, state in reports if state == 'success'}), 1)
    print('PL-E10: 搜索副本与正式状态分离，执行后读取回执')
    pairs = Counter([(True, True)]*5 + [(True, False)] + [(False, True)]*3 + [(False, False)])
    gain = F(pairs[False, True]-pairs[True, False], pairs.total())
    show('PL-E11', (pairs[True, False], pairs[False, True], pairs[False, False], gain), (1, 3, 1, F(1, 5)))
    print('PL-E12: 人工核对三种策略的等预算、配对扰动与终止口径')


if __name__ == '__main__':
    main()
