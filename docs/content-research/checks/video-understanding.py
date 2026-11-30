"""Recompute the synthetic video recognition, localization and sampling examples."""
from collections import Counter
from fractions import Fraction as F
from math import prod
from statistics import median


def comparisons(frames, patches):
    queries = frames*patches
    return queries, queries*(queries+1), queries*(frames+patches+2)


def tiou(a, b):
    if a[0] >= a[1] or b[0] >= b[1]:
        raise ValueError('Intervals must have positive lengths')
    overlap = max(0,min(a[1],b[1])-max(a[0],b[0]))
    union = a[1]-a[0]+b[1]-b[0]-overlap
    return F(overlap,union)


def average_precision(candidates, truth, threshold):
    remaining = set(range(len(truth)))
    flags = []
    for interval in candidates:
        match = max(remaining, key=lambda j:tiou(interval,truth[j]), default=None)
        hit = match is not None and tiou(interval,truth[match]) >= threshold
        if hit:
            remaining.remove(match)
        flags.append(hit)
    positives = [sum(flags[:i]) for i in range(1,len(flags)+1)]
    precision = [F(v,i) for i,v in enumerate(positives,1)]
    envelope = [max(precision[i:]) for i in range(len(flags))]
    area = sum((p/len(truth) for p,hit in zip(envelope,flags) if hit), F(0))
    return flags,precision,area


def deltas(frames):
    return [b-a for a,b in zip(frames,frames[1:])]


def label(i, *result):
    print(f'VU-E{i:02d}', *result)


def main():
    queries,joint,divided = comparisons(6,4*4)
    assert (queries,joint,divided) == (96,9312,2304) and F(joint,divided) == F(97,24)
    print('Example',queries,joint,divided,F(joint,divided))

    first,stride,count,fps = 12,3,8,30
    indices = [first+k*stride for k in range(count)]
    start,end = F(indices[0],fps),F(indices[-1],fps)
    step = F(stride,fps)
    results = indices[-1],start,end,1/step,end-start,count*step
    assert results == (33,F('.4'),F('1.1'),10,F('.7'),F('.8'))
    label(1,indices,results)
    frames = [0,2,1]
    reversed_frames = frames[::-1]
    means = [F(sum(clip),len(clip)) for clip in (frames,reversed_frames)]
    shifts = [clip[-1]-clip[0] for clip in (frames,reversed_frames)]
    assert means == [1,1] and shifts == [1,-1]
    label(2,means,shifts)
    lengths,kernel,padding,strides = (16,32,32),(3,5,5),(1,2,2),(2,2,2)
    axes = tuple((n+2*p-k)//s+1 for n,p,k,s in zip(lengths,padding,kernel,strides))
    shape = (8,)+axes
    weights = 4*8*prod(kernel)
    assert shape == (8,8,16,16) and weights == 2400 and weights+8 == 2408
    label(3,shape,weights,weights+8)
    slow,fast = [list(range(0,32,s)) for s in (8,2)]
    common = sorted(set(slow)&set(fast))
    rates = F(32,8),F(32,2)
    last_times = F(slow[-1],32),F(fast[-1],32)
    assert slow == common == [0,8,16,24] and fast[-1] == 30 and len(fast) == 16
    assert rates == (4,16) and last_times == (F('.75'),F('.9375'))
    label(4,slow,fast,rates,last_times,common)
    motion = [(2,1),(4,1),(2,1)]
    center = tuple(median(v) for v in zip(*motion))
    residuals = [tuple(v-m for v,m in zip(p,center)) for p in motion]
    channels = 5*len(center)
    assert center == (2,1) and residuals == [(0,0),(2,0),(0,0)] and channels == 10
    label(5,channels,center,residuals)
    rgb = [F(x) for x in ('.65','.25','.10')]
    flow = [F(x) for x in ('.20','.75','.05')]
    fused = [[w*a+(1-w)*b for a,b in zip(rgb,flow)] for w in (F('.6'),F('.5'))]
    winners = [pred.index(max(pred))+1 for pred in fused]
    assert fused == [[F('.47'),F('.45'),F('.08')],[F('.425'),F('.5'),F('.075')]]
    assert winners == [1,2] and all(sum(values)==1 for values in fused)
    label(6,fused,winners)
    frames,patches = 8,9
    q,joint,divided = comparisons(frames,patches)
    assert (q,joint,divided,joint//q,divided//q,q,frames+patches) == (72,5256,1368,73,19,72,17)
    label(7,q,joint,divided,joint//q,divided//q,q,frames+patches)
    overlaps = [tiou((2,6),x) for x in ((4,9),(6,8))]
    assert overlaps == [F(2,7),0] and all(v<F('.3') for v in overlaps)
    label(8, overlaps,[v>=F('.3') for v in overlaps])
    truth = [(0,4),(10,14)]
    proposals = [(1,4),(0,4),(10,13)]
    lower,upper = [average_precision(proposals,truth,t) for t in (F('.5'),F('.8'))]
    assert lower[0] == [True,False,True] and lower[2] == F(5,6)
    assert upper[0] == [False,True,False] and upper[2] == F(1,4)
    label(9,lower,upper)
    pairs = [(F('.6'),F('.4')),(F('.2'),F('.8')),(F('.3'),F('.7'))]
    aggregate = [sum(values)/len(pairs) for values in zip(*pairs)]
    assert aggregate == [F(11,30),F(19,30)] and pairs[0][0]>pairs[0][1]
    label(10,aggregate,pairs[0],2,1)
    counts = [(18,18),(21,15)]
    rates = [tuple(F(n,24) for n in row) for row in counts]
    gaps = [one-two for one,two in rates]
    assert rates == [(F(3,4),F(3,4)),(F(7,8),F(5,8))] and gaps == [0,F(1,4)]
    label(11,rates,gaps)
    truth = [1,3,5,7]
    other = [1,5,3,7]
    assert Counter(truth) == Counter(other)
    target = deltas(truth)
    summaries = [(deltas(clip), F(sum((a-b)**2 for a,b in zip(deltas(clip),target)),len(target)))
                 for clip in (truth,other)]
    assert summaries == [([2,2,2],0),([4,-2,4],8)]
    label(12,Counter(truth),summaries)


if __name__ == '__main__':
    main()
