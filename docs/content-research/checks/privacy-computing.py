from collections import Counter
from fractions import Fraction as F
from math import exp, isclose, isqrt, sqrt


def split(values,masks,p):
    return tuple((x-r)%p for x,r in zip(values,masks,strict=True))


values,masks,p=(4,9,12),(11,17,22),31
other=split(values,masks,p)
left,right=sum(masks)%p,sum(other)%p
combined=(left+right)%p
assert other==(24,23,21) and (sum(masks),sum(other))==(50,68)
assert (left,right,combined)==(19,6,25) and combined==sum(values)
print('主例',other,left,right,combined)

p=7
full=Counter(range(p))
for secret in range(p):
    pairs=[(r,(secret-r)%p) for r in range(p)]
    assert Counter(s for _,s in pairs)==full
    assert all((r+s)%p==secret for r,s in pairs)
    assert sum(s==2 for r,s in pairs)==1
print('PC-E01','每个秘密的第二份直方图',full)


def is_prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))


maximum=4*20
selected=next(p for p in range(maximum+1,2*maximum) if is_prime(p))
possible_sum=tuple(x for x in range(maximum+1) if x%17==60%17)
assert (maximum,selected,60%17)==(80,83,9)
assert 9 in possible_sum and 60 in possible_sum
print('PC-E02',maximum,selected,possible_sum)

p=13
x,y,a,b=5,7,2,4
c=a*b%p
d,e=(x-a)%p,(y-b)%p
terms=(c,d*b,e*a,d*e)
output=sum(terms)%p
assert terms==(8,12,6,9) and d==e==3
assert sum(terms)==35 and output==x*y%p==9
print('PC-E03',d,e,terms,output)


def sample_role_views(values,masks,modulo):
    complement=split(values,masks,modulo)
    result=(sum(masks)+sum(complement))%modulo
    return {
        'A': {'shares':masks,'subtotal':sum(masks)%modulo},
        'B': {'shares':complement,'subtotal':sum(complement)%modulo},
        'receiver':{'sum':result,'n':len(values)},
    }


for data,r in (((4,9,12),(11,17,22)),((6,8,11),(7,16,8))):
    view=sample_role_views(data,r,31)
    assert set(view)=={'A','B','receiver'}
    assert set(view['A'])==set(view['B'])=={'shares','subtotal'}
    assert view['receiver']=={'sum':25,'n':3}
    assert all(v['shares']!=data for k,v in view.items() if k!='receiver')
print('PC-E04','两组同总和输入，三角色字段与发布结果符合样例约定')

epsilon=F(1,4)
count_delta=max(abs(int(a)-0) for a in (0,1))
average_delta=max(F(abs(a-b),20) for a in (0,10) for b in (0,10))
scales=tuple(d/epsilon for d in (count_delta,average_delta))
assert (count_delta,average_delta,scales)==(1,F(1,2),(4,2))
print('PC-E05',count_delta,average_delta,scales,'E[|noise|]',scales)

def laplace_density(y, center, scale):
    return exp(-abs(y-center)/scale)/(2*scale)


ratios=tuple(laplace_density(y,4,2)/laplace_density(y,5,2) for y in (3,6))
assert isclose(ratios[0],exp(F(1,2))) and isclose(ratios[1],exp(F(-1,2)))
assert all(abs(abs(y-5)-abs(y-4))<=1 for y in (F(i,10) for i in range(-1000,1001)))
print('PC-E06',ratios,'最大界',exp(F(1,2)))

ledger=((F(3,10),F(1,10**6)),(F(1,2),F(2,10**6)))
budget=tuple(sum(col) for col in zip(*ledger))
assert budget==(F(4,5),F(3,10**6))
print('PC-E07',budget,'确定后处理增加 (0, 0)')

p,s,a=17,6,4
abscissas=(1,2,3)
points=tuple((x,(s+a*x)%p) for x in abscissas)
(x1,y1),(x3,y3)=points[0],points[-1]
recovered_a=((y3-y1)*pow(x3-x1,-1,p))%p
recovered_s=(y1-recovered_a*x1)%p
assert tuple(y for _,y in points)==(10,14,1)
assert (recovered_a,recovered_s)==(4,6) and pow(2,-1,p)==9
for secret in range(p):
    for x in abscissas:
        assert Counter((secret+r*x)%p for r in range(p))==Counter(range(p))
print('PC-E08',points,recovered_a,recovered_s)

sizes,updates=(20,30,50),(1,-2,3)
weighted=F(sum(n*w for n,w in zip(sizes,updates)),sum(sizes))
uniform=F(sum(updates),len(updates))
survivors=F(sum(n*w for n,w in zip(sizes[:2],updates[:2])),sum(sizes[:2]))
assert weighted==F(11,10) and uniform==F(2,3) and survivors==F(-4,5)
print('PC-E09',weighted,uniform,survivors)

p=19
values=(4,6,5)
masks={(0,1):3,(0,2):2,(1,2):7}
masked=list(values)
for (i,j),m in masks.items():
    masked[i]+=m
    masked[j]-=m
masked=tuple(z%p for z in masked)
full_sum=sum(masked)%p
surviving=sum(masked[:2])%p
unused=sum(m for (i,j),m in masks.items() if j==2)
assert masked==(9,10,15) and full_sum==sum(values)%p==15
assert surviving==0 and unused==9 and (surviving-unused)%p==sum(values[:2])==10
print('PC-E10',masked,full_sum,surviving,unused)

point=(3,4)
length=sqrt(sum(x*x for x in point))
q=tuple(v*F(2,5) for v in point)
assert length==5 and q==(F(6,5),F(8,5)) and sum(v*v for v in q)==4
a,b=(2,0),(-2,0)
diff=tuple(F(u-v,5) for u,v in zip(a,b))
assert sqrt(sum(x*x for x in diff))==float(F(4,5))
print('PC-E11',length,q,'范数 2，灵敏度',F(4,5))

cap,each=F(1),F(12,100)
limit=cap//each
allow=lambda used:used+each<=cap
assert limit==8 and limit*each==F(96,100) and (limit+1)*each==F(108,100)
assert (allow(F(84,100)),allow(F(96,100)))==(True,False)
print('PC-E12',limit,limit*each,(limit+1)*each,'边界通过、拒绝')
