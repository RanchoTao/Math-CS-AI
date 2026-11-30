"""Check tensor shapes, memory traffic, layout, and numerical comparison."""
from fractions import Fraction as F
from itertools import product
from statistics import median
from struct import pack, unpack


def int_ceil(n,d):
    return (n+d-1)//d


def f32(x):
    return unpack('<f',pack('<f',x))[0]


def label(n,*items):
    print(f'AC-E{n:02d}',*items)


def main():
    x = [-2,-1,0,1,3]
    u = [2*v+1 for v in x]
    separate = [max(v,0) for v in u]
    fused = [max(2*v+1,0) for v in x]
    counts = len(x)*4*4,len(x)*4*2
    assert u == [-3,-1,1,3,7] and separate == fused == [0,0,1,3,7]
    assert counts == (80,40)
    print('Example',u,fused,counts)

    shape = (2,3)
    axis = 1
    legal_last = [size==1 or size==shape[axis] for size in (3,2)]
    legal_first = 2==shape[0]
    assert legal_last == [True,False] and legal_first
    label(1,shape,legal_last,legal_first)
    m,n,k = 3,2,4
    iterations = list(product(range(m),range(n),range(k)))
    maps = [((i,r),(r,j),(i,j)) for i,j,r in iterations]
    unique_outputs = {(i,j) for _,_,(i,j) in maps}
    assert len(maps)==24 and len(unique_outputs)==m*n==6
    label(2,(m,n),len(maps),sorted(unique_outputs))
    elem,amount = 4,10
    before = sum(elem*amount for _ in ('read x','write u','read u for g','write y','read u for sum'))+elem
    after = sum(elem*amount for _ in ('read x','write u','write y','read u for sum'))+elem
    assert (before,after,before-after)==(204,164,40)
    label(3,before,after,before-after)
    size = 64
    live_allocations = [('a',),('a','b'),('a','b','c'),('c',)]
    live_reuse = [('a',),('a','b'),('a','b'),('b',)]
    usage = [max(len(items) for items in trace)*size for trace in (live_allocations,live_reuse)]
    assert usage == [192,128]
    label(4,usage)
    shape,tile = (130,75),(32,16)
    grid = tuple(int_ceil(n,t) for n,t in zip(shape,tile))
    slots = ((bi*tile[0]+i,bj*tile[1]+j)
             for bi,bj in product(*(range(n) for n in grid))
             for i,j in product(*(range(n) for n in tile)))
    coordinates = list(slots)
    valid = {(i,j) for i,j in coordinates if i<shape[0] and j<shape[1]}
    ratio = F(len(valid),len(coordinates))
    assert grid==(5,5) and len(valid)==9750 and len(coordinates)==12800 and ratio==F(195,256)
    label(5,grid,grid[0]*grid[1],len(valid),len(coordinates),ratio)
    buffer = [10,11,12,20,21,22]
    transposed_shape,transposed_strides = (3,2),(1,3)

    def access(i,j):
        return buffer[i*transposed_strides[0]+j*transposed_strides[1]]

    selected = [access(i,j) for i,j in ((0,0),(1,1),(2,0))]
    materialized = [access(i,j) for i,j in product(*(range(n) for n in transposed_shape))]
    assert selected == [10,21,12] and materialized == [10,20,11,21,12,22]
    label(6,transposed_shape,transposed_strides,selected,materialized)
    length,width = 18,8
    groups = int_ceil(length,width)
    start = (groups-1)*width
    mask = [start+i<length for i in range(width)]
    assert (groups,start,mask)==(3,16,[True,True,False,False,False,False,False,False])
    label(7,groups,start,mask,list(range(18,24)))
    a,b,c = map(f32,(2**24,1,-2**24))
    mid1,mid2 = f32(a+b),f32(b+c)
    result1,result2 = f32(mid1+c),f32(a+mid2)
    assert (mid1,mid2,result1,result2)==(16777216,-16777215,0,1)
    label(8,mid1,mid2,result1,result2)
    measurements = [(8,9,23),(10,10,11),(7,8,8)]
    errors = [F(0),F('.005'),F('.03')]
    medians = [median(sample) for sample in measurements]
    feasible = [i for i,error in enumerate(errors) if error<=F('.01')]
    selected = min(feasible,key=lambda i:medians[i])
    assert medians==[9,10,8] and feasible==[0,1] and selected==0
    label(9,medians,feasible,'ABC'[selected],max(measurements[selected]))
    baseline,optimized,compile_cost = F('.7'),F('.55'),18
    equality = compile_cost/(baseline-optimized)
    strict = equality+1
    assert equality==120 and strict==121
    assert baseline*equality==compile_cost+optimized*equality
    assert baseline*strict>compile_cost+optimized*strict
    label(10,equality,strict)
    ref = [F(v) for v in ('0','.1','1000')]
    tested = [F(v) for v in ('.00002','.1002','1000.05')]
    absolute = [abs(a-b) for a,b in zip(ref,tested)]
    tolerance = [F('.0001')*(1+abs(v)) for v in ref]
    accepted = [a<=t for a,t in zip(absolute,tolerance)]
    assert absolute==[F('.00002'),F('.0002'),F('.05')]
    assert tolerance==[F('.0001'),F('.00011'),F('.1001')] and accepted==[True,False,True]
    label(11,absolute,tolerance,accepted)
    measurements = [[F(v) for v in run] for run in (('2','2.1','2.4'),('1.4','1.6','2.8'))]
    medians = [median(sample) for sample in measurements]
    maxima = [max(sample) for sample in measurements]
    speedup = medians[0]/medians[1]
    assert medians==[F('2.1'),F('1.6')] and maxima==[F('2.4'),F('2.8')]
    assert speedup==F(21,16)
    label(12,medians,maxima,speedup)


if __name__ == '__main__':
    main()
