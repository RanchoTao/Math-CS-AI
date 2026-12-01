"""Check PE timing, byte accounting, precision and synthetic performance figures."""
from fractions import Fraction as F


def waves(rows, columns, reduction):
    return [(i+j+k,i,j,k) for i in range(rows) for j in range(columns) for k in range(reduction)]


def gemm_systolic(a,b):
    timeline = sorted(waves(len(a),len(b[0]),len(b)))
    output = [[0]*len(b[0]) for _ in a]
    for _,i,j,k in timeline:
        output[i][j] += a[i][k]*b[k][j]
    return output,timeline[-1][0]


def roofline(peak, bandwidth, intensity):
    return min(peak,bandwidth*intensity)


def label(n,*result):
    print(f'AA-E{n:02d}',*result)


def main():
    events = waves(3,2,4)
    last = max(t for t,*_ in events)
    cycles = last+1
    utilization = F(len(events),3*2*cycles)
    assert (last,cycles,len(events),utilization) == (6,7,24,F(4,7))
    assert round(100*float(utilization),2)==57.14
    print('Example',last,cycles,len(events),utilization)
    m,n,k = 24,10,16
    macs = m*n*k
    assert (m,n,macs,2*macs)==(24,10,3840,7680)
    label(1,(m,n),macs,2*macs)
    align = 8
    m,n = 9,13
    blocks = ((m+align-1)//align,(n+align-1)//align)
    allocated = blocks[0]*blocks[1]*align*align
    share = F(m*n,allocated)
    assert blocks==(2,2) and allocated==256 and share==F(117,256)
    assert round(100*float(share),2)==45.70
    label(2,blocks,m*n,allocated,share)
    a = ((1,2,3),(0,-1,2))
    b = ((2,1),(1,0),(-1,4))
    output,end = gemm_systolic(a,b)
    expected = [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    assert output==expected==[[1,13],[-3,8]] and end==4
    label(3,output,end,end+1)
    size = 32
    fields = (size**2,size**2,4*size**2)
    single = sum(fields)
    double = 2*sum(fields[:2])+fields[2]
    capacity = 7*1024
    assert (single,double,capacity)==(6144,8192,7168) and single<=capacity<double
    label(4,fields,single,double,capacity)
    m,n,k = 32,64,16
    inputs = (m*k,n*k)
    bytes_ = [sum(inputs)+width*m*n for width in (4,1)]
    ops = 2*m*n*k
    intensities = [F(ops,v) for v in bytes_]
    assert inputs==(512,1024) and bytes_==[9728,3584] and ops==65536
    assert intensities==[F(128,19),F(128,7)]
    label(5,inputs,bytes_,ops,intensities)
    peak,bandwidth = 24*10**12,600*10**9
    ridge = F(peak,bandwidth)
    roofs = [F(roofline(peak,bandwidth,i),10**12) for i in (16,52)]
    assert ridge==40 and roofs==[F('9.6'),24] and F(bandwidth*52,10**12)==F('31.2')
    label(6,ridge,roofs)
    weights,per_tile,tiles = 256,128+64,4
    reread = tiles*(weights+per_tile)
    once = weights+tiles*per_tile
    savings = reread-once
    assert (reread,once,savings,F(savings,reread))==(1792,1024,768,F(3,7))
    label(7,reread,once,savings,F(savings,reread))
    term = 127*127
    bound = term*384
    bits = 1+bound.bit_length()
    assert (term,bound,bits)==(16129,6193536,24)
    assert 2**22-1<bound<=2**23-1 and bound<=2**31-1
    label(8,term,bound,bits)
    a,b = (2,-3,1),(4,1,-2)
    dot = sum(x*y for x,y in zip(a,b))
    dequantized = dot*F(1,4)*F(1,8)
    biased = dequantized+F(1,32)
    output = biased/F(1,16)
    assert (dot,dequantized,biased,output)==(3,F(3,32),F(1,8),2)
    label(9,dot,dequantized,biased,output)
    dense,header,pair_bytes,nz = 24,4,2,6
    sparse = header+pair_bytes*nz
    break_even = F(dense-header,pair_bytes)
    saved = F(dense-sparse,dense)
    assert (sparse,break_even,saved)==(16,10,F(1,3))
    label(10,sparse,saved,break_even)
    energy = [8*external+sram+F(4096,4) for external,sram in ((1200,1800),(800,2600))]
    assert energy==[12424,10024] and energy[0]-energy[1]==2400
    label(11,4096*F(1,4),energy,energy[0]-energy[1])
    ops,traffic = 1200*10**6,120*10**6
    compute_ms = F(1000*ops,6*10**12)
    memory_ms = F(1000*traffic,400*10**9)
    overlapping,serial = max(compute_ms,memory_ms),compute_ms+memory_ms
    measured = F('.6')
    assert (compute_ms,memory_ms,overlapping,serial,measured)==(F('.2'),F('.3'),F('.3'),F('.5'),F('.6'))
    label(12,compute_ms,memory_ms,overlapping,serial,measured)


if __name__ == '__main__':
    main()
