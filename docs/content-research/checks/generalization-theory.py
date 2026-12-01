"""Check the original finite-sample, optimization, and margin examples."""
from fractions import Fraction as Q
from itertools import product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def mean(values):
    values = tuple(values)
    return sum(values,Q(0))/len(values)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def main():
    samples = tuple(product(range(2),repeat=4))
    risks = []
    stable = Q(0)
    for s in samples:
        w = mean(s)
        risks.append((mean(abs(w-z) for z in (0,1)),mean(abs(w-z) for z in s)))
        for i,z in product(range(4),(0,1)):
            neighbor = list(s)
            neighbor[i] ^= 1
            stable = max(stable,abs(abs(w-z)-abs(mean(neighbor)-z)))
    population, training = map(mean,zip(*risks))
    check('主例 总体、训练、期望差及稳定性', (population,training,population-training,stable),
          (Q(1,2),Q(3,8),Q(1,8),Q(1,4)))
    train, test = mean(Q(i,10) for i in (1,2,3)),mean(Q(i,10) for i in (2,4,6))
    check('GG-E01 训练、留出、差', (train,test,test-train), (Q(1,5),Q(2,5),Q(1,5)))
    all_labels = list(product(range(3),repeat=2))
    random_acc = mean(int(y == prediction) for y,prediction in all_labels)
    check('GG-E02 随机测试准确率与误差', (random_acc,1-random_acc), (Q(1,3),Q(2,3)))
    old = tuple(Q(i,4) for i in range(4))
    revised = (Q(1),*old[1:])
    check('GG-E03 两均值和 z=0 损失差', (mean(old),mean(revised),abs(mean(revised))-abs(mean(old))),
          (Q(3,8),Q(5,8),Q(1,4)))
    def shift(a,b):
        value = Q(0)
        for index in (a,b):
            value = Q(3,4)*value+Q(index == 0,4)
        return value
    check('GG-E04 一步和两步期望差', (mean(Q(i == 0,4) for i in range(5)),
          mean(shift(a,b) for a,b in product(range(5),repeat=2))), (Q(1,20),Q(7,80)))
    x, y = (1,2),3
    minimal = tuple(Q(y*a,dot(x,x)) for a in x)
    for exercise, initial, expected in (
        ('GG-E05',(0,0),((Q(3,5),Q(6,5)),3,Q(9,5))),
        ('GG-E06',(2,-1),((Q(13,5),Q(1,5)),3,Q(34,5))),
    ):
        assert dot(initial,x) == 0
        limit = tuple(a+b for a,b in zip(initial,minimal))
        estimate = initial
        for _ in range(25):
            residual = dot(x,estimate)-y
            estimate = tuple(a-Q(1,10)*residual*b for a,b in zip(estimate,x))
        assert abs(dot(x,estimate)-y) <= Q(1,10_000_000)
        check(f'{exercise} 极限、预测和范数平方', (limit,dot(limit,x),dot(limit,limit)), expected)
    outputs = tuple((3*max(0,2*v),Q(3,4)*max(0,8*v)) for v in (-1,2))
    check('GG-E07 探点输出及新旧范数乘积', (outputs,2*3,8*Q(3,4)), (((0,0),(12,12)),6,6))
    logits = 2,0,1
    margins = [scale*(logits[0]-max(logits[1:])) for scale in (1,3)]
    check('GG-E08 原始和归一化间隔', (margins,[Q(m,2*s) for m,s in zip(margins,(1,3))]), ([1,3],[Q(1,2),Q(1,2)]))
    capacity = [2,4,8,16,32,64]
    train = [31,12,0,0,0,0]
    held = [35,22,41,28,19,17]
    peak = max(range(len(held)),key=held.__getitem__)
    check('GG-E09 首次插值、峰和峰后变化',
          (capacity[train.index(0)],capacity[peak],Q(held[-1]-held[peak],100)), (8,8,Q(-6,25)))
    normalized = [Q(v,10) for v in (2,5,11,15)]
    check('GG-E10 低间隔比例', tuple(mean(int(x<=gamma) for x in normalized) for gamma in (Q(1,2),Q(6,5))),
          (Q(1,2),Q(3,4)))
    paired = [Q(a-b,100) for a,b in zip((30,28,32),(24,33,29))]
    check('GG-E11 配对改善、均值、改善占比', (paired,mean(paired),mean(int(d>0) for d in paired)),
          ([Q(3,50),Q(-1,20),Q(3,100)],Q(1,75),Q(2,3)))
    error = {0:0,1:1}
    risks = [dot([1-p,p],[error[0],error[1]]) for p in (Q(1,10),Q(3,5))]
    check('GG-E12 两域风险与差', (risks,risks[1]-risks[0]), ([Q(1,10),Q(3,5)],Q(1,2)))


if __name__ == '__main__':
    main()
