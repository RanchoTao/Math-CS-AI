"""Independently evaluate finite toy transition models and Hoare examples."""
from collections import deque
from itertools import permutations, product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def reach(start, neighbors):
    depth, queue = {start: 0}, deque([start])
    while queue:
        state = queue.popleft()
        for nxt in neighbors(state):
            if nxt not in depth:
                depth[nxt] = depth[state]+1
                queue.append(nxt)
    return depth


def least_eventually(graph, target, universally):
    """Least fixed point for EF or AF in a finite total transition system."""
    current = set(target)
    while True:
        updated = current | {s for s, ns in graph.items()
                             if (all if universally else any)(n in current for n in ns)}
        if updated == current:
            return current
        current = updated


def prefix_witness(start, graph, bound, bad):
    """Enumerate exactly the paths in the bounded reachability formula."""
    paths = [(start,)]
    for _ in range(bound):
        paths = [(*path,next_state) for path in paths for next_state in graph[path[-1]]]
    return next((path for path in paths if any(bad(s) for s in path)), None)


def main():
    def transfer(state):
        x, y = state
        yield state
        if x > 0:
            yield x-1,y+1
        if y > 0:
            yield x+1,y-1

    depth = reach((2,0),transfer)
    graph = {s: list(transfer(s)) for s in depth}
    target = {(0,2)}
    check('主例 最短深度、边、EF 与 AF',
          (depth,sum(map(len,graph.values())),(2,0) in least_eventually(graph,target,False),
           (2,0) in least_eventually(graph,target,True)),
          ({(2,0):0,(1,1):1,(0,2):2},7,True,False))
    check('FV-E01 整数替换的边界', tuple((x-2,x-2 >= 0) for x in (1,2)), ((-1,False),(0,True)))
    check('FV-E02 两次赋值和前置阈值',
          (next(x for x in range(-10,10) if 2*(x+2)>=10), (3+2,2*(3+2))), (3,(5,10)))
    i, accumulator, n = 0,0,4
    variants = [n-i]
    while i < n:
        i += 1
        accumulator += i
        variants.append(n-i)
        assert accumulator == i*(i+1)//2
    check('FV-E03 终态与变元序列', (i,accumulator,variants), (4,10,[4,3,2,1,0]))
    loop = 1
    witness = []
    for _ in range(3):
        witness.append(loop)
    check('FV-E04 状态自环与另一输入的停止条件', (witness,loop>0,-1<=0), ([1,1,1],True,True))
    graph = {0:[1],1:[2],2:[2],3:[4],4:[4]}
    reachable = set(reach(0, graph.__getitem__))
    step_failures = [(s,t) for s,ns in graph.items() for t in ns if s != 4 and t == 4]
    check('FV-E05 可达性检查与归纳失败边', (reachable,4 not in reachable,step_failures), ({0,1,2},True,[(3,4)]))
    graph = {'s':['w','d'],'w':['w'],'d':['d']}
    reachable = set(reach('s',graph.__getitem__))
    ef, af = [least_eventually(graph,{'d'},flag) for flag in (False,True)]
    check('FV-E06 AG p、EF q、AF q 及 AG EF q',
          (reachable <= graph.keys(),'s' in ef,'s' in af,reachable <= ef), (True,True,False,False))
    graph = {'idle':['idle']}
    request_nodes = set()
    response = least_eventually(graph,set(),True)
    check('FV-E07 蕴含与触发覆盖', (all(s not in request_nodes or s in response for s in graph),
          'idle' in least_eventually(graph,request_nodes,False)), (True,False))
    graph = {0:[1],1:[2],2:[3],3:[3]}
    check('FV-E08 步界 2 与 3 的证据',
          tuple(prefix_witness(0,graph,b,lambda s:s==3) for b in (2,3)), (None,(0,1,2,3)))
    states, ends = {(0,0)}, set()
    orders = list(permutations(range(2)))
    for order in orders:
        mark = [0,0]
        for i in order:
            mark[i] = 1
            states.add(tuple(mark))
        ends.add(tuple(mark))
    check('FV-E09 调度数、状态数与终态', (len(orders),len(states),ends), (2,4,{(1,1)}))
    model = {'w':['w','d'],'d':['d']}
    lasso = [('w','w')]
    unfair = all('d' in model[s] for s,_ in lasso) and not any(t == 'd' for _,t in lasso)
    check('FV-E10 自环证据和连续使能', ('w' not in least_eventually(model,{'d'},True),unfair), (True,True))
    cycle = {s:[(s+1)%4] for s in range(4)}
    depth = reach(0,cycle.__getitem__)
    check('FV-E11 两个界、完整搜索与最短坏路径',
          (prefix_witness(0,cycle,2,lambda s:s>2),prefix_witness(0,cycle,3,lambda s:s>2),len(depth),depth[3]),
          (None,(0,1,2,3),4,3))
    concrete = {0:[0],1:[2],2:[2]}
    mapping = {0:'A',1:'A',2:'B'}
    abstract = {'A':set(),'B':set()}
    for a,b in product(concrete,repeat=2):
        if b in concrete[a]:
            abstract[mapping[a]].add(mapping[b])
    check('FV-E12 抽象可达、具体可达', ('B' in reach('A',abstract.__getitem__),2 in reach(0,concrete.__getitem__)),
          (True,False))


if __name__ == '__main__':
    main()
