"""Numerically verify all model-compression worked results."""
from collections import Counter
from fractions import Fraction as F
from math import exp, log


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def clip(value, low, high):
    return min(high,max(low,value))


def encode(x, scale, zero, low, high):
    return clip(round(x/scale)+zero,low,high)


def decode(q, scale, zero):
    return scale*(q-zero)


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def binary_softmax(logits, temperature):
    exponentials = [exp(x/temperature) for x in logits]
    return tuple(x/sum(exponentials) for x in exponentials)


def cross_entropy(p, q):
    return -sum(x*log(y) for x,y in zip(p,q) if x)


def main():
    qx,qw,zx,zw = (10,5,8),(7,2,6),8,4
    sx,sw,sy,zy = F(1,4),F(1,2),F(1,2),5
    centered = dot([x-zx for x in qx],[w-zw for w in qw])
    expansion = dot(qx,qw)-zw*sum(qx)-zx*sum(qw)+len(qx)*zx*zw
    real = dot([decode(q,sx,zx) for q in qx],[decode(q,sw,zw) for q in qw])
    out = encode(centered*sx*sw,sy,zy,0,15)
    show("example raw dot and sums, centered and expansion, output and decoded",
         (dot(qx,qw),sum(qx),sum(qw),centered,expansion,real,out,decode(out,sy,zy)),
         (128,23,15,12,12,F(3,2),8,F(3,2)))

    values = tuple(map(F,("-1.2","-.6","0",".37",".9")))
    scale,zero = F(1,4),4
    preclip = tuple(round(x/scale)+zero for x in values)
    codes = tuple(encode(x,scale,zero,0,7) for x in values)
    outcomes = tuple(decode(q,scale,zero) for q in codes)
    errors = tuple(abs(x-y) for x,y in zip(values,outcomes))
    show("MC-E01 preclip, codes, decoded and abs errors",
         (preclip,codes,outcomes,errors),
         ((-1,2,4,5,8),(0,2,4,5,7),(-1,F(-1,2),0,F(1,4),F(3,4)),
          (F(1,5),F(1,10),0,F(3,25),F(3,20))))

    lo,hi = F(-3),F(5)
    s = (hi-lo)/15
    z = round(-lo/s)
    decoded_extremes = (decode(0,s,z),decode(15,s,z))
    show("MC-E02 scale, zero point, decoded range, endpoint gaps",
         (s,z,decoded_extremes,tuple(abs(x-y) for x,y in zip((lo,hi),decoded_extremes)),decode(z,s,z)),
         (F(8,15),6,(F(-16,5),F(24,5)),(F(1,5),F(1,5)),0))

    channels = ((F(1,10),F(1,5)),(F(1),F(7)))
    shared = max(abs(x) for channel in channels for x in channel)/7
    per_channel = tuple(max(map(abs,channel))/7 for channel in channels)
    for label, selected, expected in (
        ("shared",(shared,shared),[((0,0),(F(1,10),F(1,5))),((1,7),(0,0))]),
        ("per-channel",per_channel,[((4,7),(F(1,70),0)),((1,7),(0,0))]),
    ):
        summary = []
        for channel,s in zip(channels,selected):
            q = tuple(encode(x,s,0,-7,7) for x in channel)
            summary.append((q,tuple(abs(x-decode(c,s,0)) for x,c in zip(channel,q))))
        show("MC-E03 " + label + " codes and errors",summary,expected)
    show("MC-E03 scales", (shared,per_channel), (1,(F(1,35),1)))

    represented = tuple(F(a,8) for a in (13,-17))
    scale = F(1,5)
    out = tuple(encode(v,scale,0,-8,7) for v in represented)
    show("MC-E04 values, raw rounded and clipped outputs, absolute errors",
         (represented,tuple(round(v/scale) for v in represented),out,
          tuple(abs(v-decode(q,scale,0)) for v,q in zip(represented,out))),
         ((F(13,8),F(-17,8)),(8,-11),(7,-8),(F(9,40),F(21,40))))

    magnitude = 127*127
    maximum = 2**31-1
    count = maximum//magnitude
    assert count*magnitude<=maximum<(count+1)*magnitude
    show("MC-E05 product bound, length-4096 sum bound and maximum safe n",
         (magnitude,4096*magnitude,count),(16129,66_064_384,133_144))

    w = ((1,0,-2,F(1,2)),(0,3,F(-1,5),4))
    pruned = tuple(tuple(x if abs(x)>=1 else 0 for x in row) for row in w)
    x = (1,2,-1,1)
    predicted, predicted_pruned = [tuple(dot(row,x) for row in mat) for mat in (w,pruned)]
    nnz0,nnz1 = (sum(v!=0 for row in mat for v in row) for mat in (w,pruned))
    squares = sum((a-b)**2 for a,b in zip(predicted,predicted_pruned))
    show("MC-E06 matrix nnz, outputs and squared change",
         (nnz0,nnz1,predicted,predicted_pruned,squares,F(8-nnz1,8)),
         (6,4,(F(7,2),F(51,5)),(3,10),F(29,100),F(1,2)))

    csr = (nnz1+nnz1+len(pruned)+1)*4
    dense = sum(len(row) for row in pruned)*4
    show("MC-E07 dense, CSR and added bytes",(dense,csr,csr-dense),(32,44,12))

    before = (3*8*9,8*16)
    after = (3*6*9,6*16)
    drop = sum(before)-sum(after)
    show("MC-E08 parameter counts and relative reduction",
         (before,after,sum(before),sum(after),drop,F(drop,sum(before))),
         ((216,128),(162,96),344,258,86,F(1,4)))

    soft,hard = (F(1,4),F(3,4)),(F(0),F(1))
    mixture = tuple((a+b)/2 for a,b in zip(soft,hard))
    show("MC-E09 mixed target",mixture,(F(1,8),F(7,8)))
    for q in ((.2,.8),(.5,.5),(.8,.2)):
        assert abs((cross_entropy(soft,q)+cross_entropy(hard,q))/2-cross_entropy(mixture,q))<1e-12
        assert cross_entropy(mixture,mixture)<cross_entropy(mixture,q)

    for temperature,target,wanted in (
        (1,(.9,.1),(-.4,.4)),(2,(.75,.25),(-.5,.5)),
    ):
        p = binary_softmax((log(9),0),temperature)
        q = binary_softmax((0,0),temperature)
        derivative = tuple(temperature*(y-x) for x,y in zip(p,q))
        step = 1e-5
        numeric = []
        for i in range(2):
            plus = tuple(step if k==i else 0 for k in range(2))
            minus = tuple(-v for v in plus)
            cost_diff = cross_entropy(p,binary_softmax(plus,temperature))-cross_entropy(
                p,binary_softmax(minus,temperature))
            numeric.append(temperature**2*cost_diff/(2*step))
        assert all(abs(a-b)<1e-12 for a,b in zip(p,target))
        assert all(abs(a-b)<1e-12 for a,b in zip(derivative,wanted))
        assert all(abs(a-b)<1e-8 for a,b in zip(derivative,numeric))
        print(f"MC-E10 T={temperature} teacher p={target}, scaled gradient={wanted}")

    baseline = (F(4),90,12)
    variants = ((F(1),89,10),(F("1.2"),90,14))
    conditions = [(b<=F("1.3"),baseline[1]-acc<=1,p95<=12) for b,acc,p95 in variants]
    show("MC-E11 passing budgets and A relative file size",
         (conditions,variants[0][0]/baseline[0]),([(True,True,True),(True,True,False)],F(1,4)))

    status = Counter({(True,True):42,(True,False):3,(False,True):2,(False,False):3})
    pairs = [(a,b) for (a,b),n in status.items() for _ in range(n)]
    count = len(pairs)
    base_acc = F(sum(a for a,_ in pairs),count)
    student_acc = F(sum(b for _,b in pairs),count)
    disagreement = F(sum(a!=b for a,b in pairs),count)
    show("MC-E12 baseline, compressed, accuracy change and disagreement",
         (base_acc,student_acc,student_acc-base_acc,disagreement),
         (F(9,10),F(22,25),F(-1,50),F(1,10)))


if __name__ == "__main__":
    main()
