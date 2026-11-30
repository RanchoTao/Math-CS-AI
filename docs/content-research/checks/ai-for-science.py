"""Recompute the illustrative trajectory, reference metrics and study comparisons."""
from fractions import Fraction as F
from math import floor, sqrt


def rollout(step,start,count):
    trajectory = []
    for _ in range(count):
        start = step(start)
        trajectory.append(start)
    return trajectory


def bound(initial,lipschitz,defect,steps):
    return lipschitz**steps*initial+defect*sum(lipschitz**k for k in range(steps))


def differences(observed,reference):
    return [a-r for a,r in zip(observed,reference)]


def mae(observed,reference):
    errors = differences(observed,reference)
    return sum(abs(x) for x in errors)/len(errors)


def weighted_mean_square(errors,weights):
    return sum(w*e*e for w,e in zip(weights,errors))/sum(weights)


def label(n,*items):
    print(f'SC-E{n:02d}',*items)


def main():
    slope,defect = F(3,4),F(1,5)
    target = rollout(lambda x:slope*x,4,3)
    predicted = rollout(lambda x:slope*x+defect,4,3)
    error = differences(predicted,target)
    limits = [bound(0,slope,defect,t) for t in (1,2,3)]
    assert target==[3,F('2.25'),F('1.6875')] and predicted==[F('3.2'),F('2.6'),F('2.15')]
    assert error==limits==[F('.2'),F('.35'),F('.4625')]
    print('Example',target,predicted,error,limits)
    centimetres = 50
    metres = F(centimetres,100)
    area = 3*metres**2
    coefficient = F(3,100**2)
    scale_error = F(3*centimetres**2,area)
    assert (area,coefficient,scale_error)==(F(3,4),F('.0003'),10000)
    label(1,area,coefficient,scale_error)
    points,shift = ((0,1),(3,5)),(2,-1)

    def distance_squared(a,b):
        return sum((x-y)**2 for x,y in zip(a,b))

    moved = [tuple(a+b for a,b in zip(point,shift)) for point in points]
    distances = [distance_squared(*pair) for pair in (points,moved,moved[::-1])]
    assert moved == [(2,0),(5,4)] and distances == [25]*3
    label(2,moved,distances)
    errors = [1,3]
    weighted = weighted_mean_square(errors,(F(1),F(1,2)))
    flat = weighted_mean_square(errors,(F(1),F(1)))
    assert (weighted,flat)==(F(11,3),5)
    assert (round(sqrt(weighted),6),round(sqrt(flat),6))==(1.914854,2.236068)
    label(3,weighted,flat,sqrt(weighted),sqrt(flat))
    bad_train,bad_test = set(range(7)),set(range(6,10))
    train,valid,test = set(range(6)),{6},set(range(7,10))
    assert bad_train&bad_test=={6}
    assert len(train|valid|test)==len(train)+len(valid)+len(test)==10
    label(4,sorted(bad_train&bad_test),sorted(train),sorted(valid),sorted(test))
    six_step = bound(F('.1'),1,F('.05'),6)
    assert six_step==F('.4')
    label(5,six_step)
    truth = [(1,2),(1,2,3,4)]
    predicts = [[F(v) for v in ary] for ary in (('1.1','1.8'),('1.1','1.8','3.3','3.6'))]
    ratios = [(sum(x*x for x in differences(y,t)),sum(x*x for x in t)) for y,t in zip(predicts,truth)]
    relative = [sqrt(F(num,den)) for num,den in ratios]
    assert ratios==[(F('.05'),5),(F('.30'),30)] and relative==[.1,.1]
    label(6,ratios,relative)
    direct,per_case,setup = 5,F('.25')+F('1.5'),200
    break_even = setup/(direct-per_case)
    first_win = floor(break_even)+1
    assert break_even==F(800,13) and first_win==62
    assert setup+first_win*per_case<first_win*direct
    assert setup+(first_win-1)*per_case>(first_win-1)*direct
    label(7,per_case,break_even,first_win)
    a,b = ([F(x) for x in group] for group in (('.43','.64'),('.46','.54')))
    observation = [F('.4'),F('.6')]
    defects = [abs(sum(v)-1) for v in (a,b)]
    feasible = [v<=F('.01') for v in defects]
    errors = [mae(v,observation) for v in (a,b)]
    assert defects==[F('.07'),0] and feasible==[False,True] and errors==[F('.035'),F('.06')]
    label(8,defects,feasible,errors)
    covers = [F(count,20) for count in (17,10)]
    assert covers==[F('.85'),F('.5')] and covers[0]-covers[1]==F('.35')
    label(9,covers,covers[0]-covers[1])
    gains = [F('.3'),F('.24'),F('.9')]
    values = [gain/cost for gain,cost in zip(gains,(2,1,6))]
    best = values.index(max(values))
    assert values==[F('.15'),F('.24'),F('.15')] and best==1
    label(10,values,'ABC'[best])
    def f(x):
        return x*x

    def g(x):
        return f(x)+x*(x-1)*(x-2)

    assert all(f(x)==g(x) for x in (0,1,2)) and (f(3),g(3))==(9,15)
    label(11,[(f(x),g(x)) for x in range(4)])
    simulation = [2,4,6]
    prediction = [F(v) for v in ('2.1','3.9','6.1')]
    observation = [F(v) for v in ('2.3','4.4','5.8')]
    metrics = mae(prediction,simulation),mae(prediction,observation)
    assert metrics==(F(1,10),F(1,3))
    label(12,metrics)


if __name__ == '__main__':
    main()
