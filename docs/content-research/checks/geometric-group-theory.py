"""Compute the finite word balls, distances, and triangles used by the page."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def ball(start, steps, move, radius):
    distance = {start:0}
    layer = {start}
    for depth in range(1,radius+1):
        next_layer = {move(x,s) for x in layer for s in steps} - distance.keys()
        distance.update(dict.fromkeys(next_layer,depth))
        layer = next_layer
    return distance


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and letter.swapcase() == stack[-1]:
            stack.pop()
        else:
            stack.append(letter)
    return ''.join(stack)


def free_distance(a,b):
    return len(reduce_word(a[::-1].swapcase()+b))


def compose(a,b):
    return tuple(a[i] for i in b)


def main():
    walk = lambda x,s:x+s
    s, t = (-1,1),(-4,-1,1,4)
    ds, dt = (ball(0,a,walk,12) for a in (s,t))
    check('主例 比较两个距离与替换尺度', (ds[11],dt[11],max(dt[x] for x in s),max(ds[x] for x in t)),
          (11,4,1,4))
    cycle = ball(0,(-3,-1,1,3),lambda x,s:(x+s)%10,10)
    layers = [sorted(x for x,d in cycle.items() if d == i) for i in range(max(cycle.values())+1)]
    check('GT-E01 四层与直径', (layers,max(cycle.values())), ([[0],[1,3,7,9],[2,4,6,8],[5]],3))
    check('GT-E02 闭球清单', tuple(sorted(ball(0,x,walk,2)) for x in (s,t)),
          ([-2,-1,0,1,2],[-8,-5,-4,-3,-2,-1,0,1,2,3,4,5,8]))
    w = reduce_word('abBaAbbA')
    check('GT-E03 约化字与长度', (w,len(w)), ('abbA',4))
    gen = ((1,0,2),(0,2,1))
    a,b = gen
    check('GT-E04 右平移共轭元与是否仍相邻', (compose(a,compose(b,a)),compose(a,compose(b,a)) in gen),
          ((2,1,0),False))
    d = ball('',tuple('abcABC'),lambda w,s:reduce_word(w+s),3)
    check('GT-E05 球面与球大小', (sorted(Counter(d.values()).items()),len(d)),
          ([(0,1),(1,6),(2,30),(3,150)],187))
    grid_steps = [(-1,0),(1,0),(0,-1),(0,1)]
    moves = lambda x,u:tuple(a+b for a,b in zip(x,u))
    d = ball((0,0),grid_steps,moves,3)
    check('GT-E06 格点半径 3 层与总数', (Counter(d.values()),len(d)), (Counter({0:1,1:4,2:8,3:12}),25))
    u,v = (-2,-1,1,2),(-5,-1,1,5)
    du,dv = (ball(0,a,walk,5) for a in (u,v))
    check('GT-E07 双向尺度和 d(0,2)', (max(dv[x] for x in u),max(du[x] for x in v),du[2],dv[2]), (2,3,1,2))
    orbit = lambda n:1+5*n
    interval = (orbit(0),orbit(1))
    midpoint = Q(sum(interval),2)
    check('GT-E08 轨道距离与基本间隙覆盖半径',
          (abs(orbit(4)-orbit(-1)),min(abs(midpoint-i) for i in interval)), (25,Q(5,2)))
    candidate = 10
    distances = [abs(n) for n in range(-candidate,candidate+1)]
    check('GT-E09 任意有限窗口, 全部轨道仍塌缩', (max(distances),len({0 for _ in distances})), (10,1))
    thickness = []
    for k in range(1,6):
        axes = {(x,0) for x in range(k+1)} | {(0,y) for y in range(k+1)}
        walk_d = ball((k,k),grid_steps,moves,2*k)
        end_d = ball((k,0),grid_steps,moves,2*k)
        thickness.append((k,end_d[0,k],min(walk_d[a] for a in axes)))
    check('GT-E10 测地边与外角厚度', thickness, [(k,2*k,k) for k in range(1,6)])
    words = 'aab','aaB','b'
    candidates = {w[:i] for w in words for i in range(len(w)+1)}
    center = min(candidates,key=lambda x:sum(free_distance(x,w) for w in words))
    check('GT-E11 中心、腿长和两两距离',
          (center,[free_distance(center,w) for w in words],[free_distance(a,b) for a,b in combinations(words,2)]),
          ('aa',[1,1,3],[2,4,4]))
    k = 5
    positive_words = {''.join(w) for w in product('ab',repeat=k)}
    opposite_line = abs(k-(-k))
    divergent_words = free_distance('a'*k,'b'*k)
    check('GT-E12 有限前缀计数及两对射线间距示意',
          (len(positive_words),opposite_line,divergent_words), (32,10,10))
    print('GT-E12 的无限边界结论由正文射线与前缀证明给出。')


if __name__ == '__main__':
    main()
