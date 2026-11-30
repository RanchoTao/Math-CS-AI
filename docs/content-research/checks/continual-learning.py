"""Recompute the original continual-learning metrics and toy experiments."""
from fractions import Fraction as Q
from math import log


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def compromise(a, b, weight):
    return Q(b + weight*a, 1 + weight)


def scores(theta, a, b):
    return Q((theta-a)**2, 2), Q((theta-b)**2, 2)


def mean(xs):
    xs = tuple(xs)
    return Q(sum(xs), len(xs))


def dot(x, y):
    return sum(a*b for a, b in zip(x,y))


def main():
    theta = compromise(0, 3, 2)
    check('主例 参数与测试损失', (theta, scores(theta, 0, 3), scores(3, 0, 3)),
          (1, (Q(1,2), 2), (Q(9,2), 0)))
    cases = [(True, 2, False), (False, 6, True), (False, 2, False)]
    predictions = ['任务增量' if task_id else ('类增量' if infer_task else '域增量')
                   for task_id, _, infer_task in cases]
    check('CL-E01 三个评估场景', predictions, ['任务增量','类增量','域增量'])
    r = [[Q(v,100) for v in row] for row in ((90,45,30),(80,85,60),(70,75,95))]
    init = [None, Q(40,100), Q(50,100)]
    acc = mean(r[-1])
    bwt = mean(r[-1][i]-r[i][i] for i in range(len(r)-1))
    fwt = mean(r[i-1][i]-init[i] for i in range(1,len(r)))
    check('CL-E02 ACC、BWT、FWT', (acc,bwt,fwt), (Q(4,5),Q(-3,20),Q(3,40)))
    series = [Q(8,10),Q(9,10),Q(7,10)]
    check('CL-E03 历史遗忘与相对对角变化', (max(series)-series[-1],series[-1]-series[0]), (Q(1,5),Q(-1,10)))
    a, b, f, lam = (1,-1), (3,3), (1,0), 2
    check('CL-E04 对角保持最优及曲率', (tuple(compromise(ai,bi,lam*fi) for ai,bi,fi in zip(a,b,f)),
          tuple(1+lam*fi for fi in f)), ((Q(5,3),3),(3,1)))
    g = [1,-2,3]
    fisher = mean(t*t for t in g)
    check('CL-E05 平方均值、惩罚及均值的平方', (fisher,Q(1,2)*fisher/2,mean(g)**2), (Q(14,3),Q(7,6),Q(4,9)))
    alpha, target = Q(1,4), 4
    theta = alpha*0+(1-alpha)*target
    check('CL-E06 回放混合最优与损失', (theta,scores(theta,0,target)), (3,(Q(9,2),Q(1,2))))
    budget = 14
    old_cap = budget // 2
    new_cap, spare = divmod(budget,5)
    check('CL-E07 旧配额、新配额、新用量、空余', (old_cap,new_cap,new_cap*5,spare), (7,2,10,4))
    groups = [[(0,0),(2,0)],[(4,2),(4,0)]]
    prototypes = [tuple(mean(axis) for axis in zip(*group)) for group in groups]
    query = 3,0
    distances = [sum((a-b)**2 for a,b in zip(point,query)) for point in prototypes]
    choice = min(range(len(distances)), key=distances.__getitem__)
    check('CL-E08 原型、平方距离、选择', (prototypes,distances,'AB'[choice]), ([(1,0),(4,1)],[4,2],'B'))
    g, h = (1,2),(-1,0)
    projection = tuple(gi-Q(dot(g,h),dot(h,h))*hi for gi,hi in zip(g,h))
    check('CL-E09 原内积、投影、投影后内积', (dot(g,h),projection,dot(projection,h)), (-1,(0,2),0))
    probabilities = [(0.4,0.6),(0.1,0.9)]
    estimates = tuple((round(-sum(p*log(p) for p in ps),4),round(-log(ps[0]),4),
                       max(range(len(ps)),key=ps.__getitem__)) for ps in probabilities)
    check('CL-E10 适应前后熵、真值损失与类别', estimates, ((0.6730,0.9163,1),(0.3251,2.3026,1)))
    check('CL-E11 固定字节的两个容量', tuple(160//size for size in (20,32)), (8,5))
    labels = 0,1,1,0
    old_predictions, leaked = (0,0,1,1),(0,1,1,0)
    check('CL-E12 严格时序与回测的正确数', tuple(sum(y == p for y,p in zip(labels, ps))
          for ps in (old_predictions,leaked)), (2,4))


if __name__ == '__main__':
    main()
