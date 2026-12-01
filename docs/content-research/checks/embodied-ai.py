"""Recompute all values in the original bounded embodied-AI examples."""
from collections import deque
from fractions import Fraction as Q
from itertools import product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def posterior(prior, likelihood):
    mass = tuple(p*l for p,l in zip(prior,likelihood))
    total = sum(mass)
    return total, tuple(p / total for p in mass)


def shortest(start, goal, cells):
    queue, seen = deque([(start,0)]), {start}
    while queue:
        (x,y), length = queue.popleft()
        if (x,y) == goal:
            return length
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            next_cell = x+dx,y+dy
            if next_cell in cells and next_cell not in seen:
                seen.add(next_cell)
                queue.append((next_cell,length+1))
    raise ValueError('no path')


def spl(success, reference, length):
    return Q(success*reference,max(reference,length))


def main():
    mass, b = posterior((Q(7,10),Q(3,10)),(Q(1,5),Q(4,5)))
    check('主例 提示概率、后验和锁定', (mass,b,b[1]>=Q(2,3)), (Q(19,50),(Q(7,19),Q(12,19)),False))
    input_features = {'局部帧','指令','动作反馈'}
    world_only = {'全局格子','真实 ID'}
    check('EB-E01 可见来源与评估字段交集', input_features & world_only, set())
    likelihood = Q(3,4),Q(1,4)
    _, first = posterior((Q(1,2),Q(1,2)),likelihood)
    _, second = posterior(first,likelihood)
    check('EB-E02 两次 P(A)', (first[0],second[0]), (Q(3,4),Q(9,10)))
    prior, t = (Q(3,4),Q(1,4)), [(Q(4,5),Q(1,5)),(Q(2,5),Q(3,5))]
    prediction = tuple(sum(b*p for b,p in zip(prior,col)) for col in zip(*t))
    _, unchanged = posterior(prediction,(Q(1,2),Q(1,2)))
    check('EB-E03 动作预测与校正', (prediction,unchanged), ((Q(7,10),Q(3,10)),)*2)
    lower, upper, count, action = -1,1,8,Q(36,100)
    width = Q(upper-lower,count)
    code = (action-lower)//width
    reconstructed = lower+(code+Q(1,2))*width
    check('EB-E04 区间编号、中心和误差', (code,reconstructed,abs(action-reconstructed),width/2),
          (5,Q(3,8),Q(3,200),Q(1,8)))
    candidates = [(Q(9,10),Q(7,10),False),(Q(6,10),Q(5,10),True),(Q(2,10),Q(9,10),True)]
    admitted = {i: r*p for i,(r,p,a) in enumerate(candidates,1) if a}
    check('EB-E05 合法分数与选择', (admitted,max(admitted,key=admitted.get)), ({2:Q(3,10),3:Q(9,50)},2))
    cells = set(product(range(3),range(2))) - {(1,0)}
    ref = shortest((0,0),(2,0),cells)
    sample = [(0,0),(0,1),(1,1),(0,1),(1,1),(2,1),(2,0)]
    assert all(p in cells for p in sample)
    assert all(sum(abs(x-y) for x,y in zip(l,r)) == 1 for l,r in zip(sample,sample[1:]))
    check('EB-E06 最短路、示例轨迹及 SPL', (ref,len(sample)-1,spl(1,ref,len(sample)-1)), (4,6,Q(2,3)))
    stats = [(1,2,2),(1,3,6),(0,4,4)]
    entries = [spl(*entry) for entry in stats]
    check('EB-E07 成功率和逐回合及总体 SPL',
          (Q(sum(s for s,_,_ in stats),len(stats)),entries,sum(entries)/len(entries)),
          (Q(2,3),[1,Q(1,2),0],Q(1,2)))
    recognized, inside = {'b'},{'r'}
    flags = 'b' in recognized, bool(inside), 'b' in inside
    check('EB-E08 部分目标和全任务', (Q(sum(flags),len(flags)),int(all(flags))), (Q(2,3),0))
    p = Q(4,5)
    check('EB-E09 开环、闭环两步成功率', (p**2,(1-(1-p)**2)**2), (Q(16,25),Q(576,625)))
    control, randomization = (Q(9,10),Q(5,10)),(Q(9,10),Q(8,10))
    check('EB-E10 两组下降和留出差',
          (control[0]-control[1],randomization[0]-randomization[1],randomization[1]-control[1]),
          (Q(2,5),Q(1,10),Q(3,10)))
    levels = [Q(0)]
    for observation in (4,2):
        levels.append(Q(3,4)*levels[-1]+Q(1,4)*observation)
    check('EB-E11 两次适应与下一步残差', (levels[1],levels[2],3-levels[2]), (1,Q(5,4),Q(7,4)))
    accepted, rejected, stopped = [], [], False
    for event in ('A','stop','B','stop'):
        if event == 'stop':
            stopped = True
        elif stopped:
            rejected.append(event)
        else:
            accepted.append(event)
    check('EB-E12 接收、拒绝和重复终止状态', (accepted,rejected,stopped), (['A'],['B'],True))


if __name__ == '__main__':
    main()
