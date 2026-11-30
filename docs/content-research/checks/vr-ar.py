"""Verify illustrative coordinate transforms, frame timing and interaction metrics."""
from fractions import Fraction as F
from math import ceil, isclose, sqrt
from statistics import median


ROTATE_Y_POS = ((0,0,1),(0,1,0),(-1,0,0))
ROTATE_Y_NEG = tuple(zip(*ROTATE_Y_POS))
IDENTITY = ((1,0,0),(0,1,0),(0,0,1))


def vector_add(a, b):
    return tuple(x+y for x,y in zip(a,b))


def vector_sub(a, b):
    return tuple(x-y for x,y in zip(a,b))


def rotate(rotation, x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in rotation)


def to_world(point, rotation, translation):
    return vector_add(rotate(rotation,point),translation)


def from_world(point, rotation, translation):
    return rotate(zip(*rotation),vector_sub(point,translation))


def horizontal_hit(origin, direction, height):
    if direction[1] == 0:
        return None
    t = (height-origin[1])/direction[1]
    if t < 0:
        return None
    return t,vector_add(origin,tuple(t*x for x in direction))


def visibility(virtual_depth, real_depth, tolerance):
    if real_depth is None:
        return 'unknown'
    return 'visible' if virtual_depth <= real_depth+tolerance else 'occluded'


def label(n, *items):
    print(f'XR-E{n:02d}', *items)


def main():
    world = to_world((1,F(1,2),-2),ROTATE_Y_POS,(2,0,1))
    eye = from_world(world,IDENTITY,(0,0,1))
    assert world == (0,F(1,2),0) and eye == (0,F(1,2),-1)
    assert to_world(eye,IDENTITY,(0,0,1)) == world
    print('Example',world,eye,-eye[2])
    displacement = F('.2')
    encoded = [displacement if detects_translation else None for detects_translation in (False,True)]
    assert encoded == [None,F(1,5)]
    label(1,(3,6),encoded)
    local,translation = (0,0,-2),(1,1,2)
    point = to_world(local,ROTATE_Y_NEG,translation)
    assert point == (3,1,2) and from_world(point,ROTATE_Y_NEG,translation) == local
    assert to_world((0,0,0),ROTATE_Y_NEG,translation) == translation
    second = (3,F(1,2),7)
    assert from_world(to_world(second,ROTATE_Y_NEG,translation),ROTATE_Y_NEG,translation) == second
    label(2,point,from_world(point,ROTATE_Y_NEG,translation))
    eyes = (F('-.032'),F('.032'))
    pixels = [tuple(320+500*(0-e)/depth for e in eyes) for depth in (2,4)]
    disparities = [left-right for left,right in pixels]
    assert pixels == [(328,312),(324,316)] and disparities == [16,8]
    label(3,pixels,disparities)
    period = F(1000,90)
    latency = sum((2,4,6,3))
    assert period == F(100,9) and latency == 15
    label(4,period,latency)
    increments = [F(15,1000)*speed for speed in (120,80)]
    assert increments == [F('1.8'),F('1.2')] and abs(increments[0]-increments[1]) == F('.6')
    label(5,increments,abs(increments[0]-increments[1]))
    origin,direction = (0,F('1.5'),0),(0,-F(1,2),-1)
    hits = [horizontal_hit(origin,direction,h) for h in (0,F(1,2))]
    nearest = min(hits,key=lambda hit:hit[0])
    distance = nearest[0]*sqrt(sum(v*v for v in direction))
    assert hits == [(3,(0,0,-3)),(2,(0,F(1,2),-2))] and isclose(distance,sqrt(5))
    assert horizontal_hit(origin,direction,2) is None
    assert horizontal_hit(origin,(0,0,-1),0) is None
    label(6,hits,nearest,distance)
    anchors = [(1,0,-2),(F('1.15'),0,F('-1.9'))]
    offset = tuple(F(v) for v in ('.1','.4','-.2'))
    points = [vector_add(anchor,offset) for anchor in anchors]
    assert points == [(F('1.1'),F('.4'),F('-2.2')),(F('1.25'),F('.4'),F('-2.1'))]
    assert all(vector_sub(point,anchor) == offset for point,anchor in zip(points,anchors))
    label(7,points,offset)
    flags = [visibility(F('1.5'),d,F('.05')) for d in (F('1.2'),F('2.1'),None)]
    assert flags == ['occluded','visible','unknown']
    label(8,flags)
    states = {'tracked':('show',True,'tracked'),
              'inferred':('preview',False,'limited tracking'),
              'invalid':('hide',False,'no position')}
    hit_pending = True
    if states['invalid'][0] == 'hide':
        hit_pending = False
    assert [value[1] for value in states.values()] == [True,False,False] and not hit_pending
    label(9,states,hit_pending)
    error_samples = [(1,4,2,7),(2,2,3,3)]
    means = [F(sum(s),len(s)) for s in error_samples]
    within = [F(sum(v<=3 for v in s),len(s)) for s in error_samples]
    assert means == [F('3.5'),F('2.5')] and within == [F(1,2),1]
    label(10,means,within)
    samples = sorted((9,10,10,11,12,14,18,28))
    rank = ceil(F(95,100)*len(samples))
    missed_budget = F(sum(t>period for t in samples),len(samples))
    assert (median(samples),rank,samples[rank-1],missed_budget) == (11.5,8,28,F(1,2))
    label(11,median(samples),rank,samples[rank-1],missed_budget)
    time_a,time_b = [35,40,45,50],[30,39,37,46]
    means = [F(sum(s),len(s)) for s in (time_a,time_b)]
    paired = [a-b for a,b in zip(time_a,time_b)]
    mean_delta = F(sum(paired),len(paired))
    assert means == [F('42.5'),38] and paired == [5,1,8,4] and mean_delta == F('4.5')
    label(12,means,paired,mean_delta,'completed counts with one additional A:',(5,4))


if __name__ == '__main__':
    main()
