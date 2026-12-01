from fractions import Fraction as F
from math import cos, cosh, exp, isclose, log, pi, sin, sinh, sqrt


def differentiate(coeffs):
    return tuple(i*a for i,a in enumerate(coeffs) if i)


def polynomial(coeffs,x):
    return sum(a*x**i for i,a in enumerate(coeffs))


def integral(coeffs,left=F(0),right=F(1)):
    return sum(F(a,i+1)*(right**(i+1)-left**(i+1)) for i,a in enumerate(coeffs))


def multiply(a,b):
    coeffs=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            coeffs[i+j]+=u*v
    return tuple(coeffs)


def quad(func, left, right, n=4096):
    step = (right-left)/n
    return step*sum(func(left+(i+0.5)*step) for i in range(n))


u=(0,1,0,-1)
du=differentiate(u)
assert tuple(-v for v in differentiate(du))==(0,6)
assert polynomial(u,0)==polynomial(u,1)==0 and polynomial(u,F(1,2))==F(3,8)
left_energy=integral(multiply(du,du))
right_energy=integral(multiply((0,6),u))
assert left_energy==right_energy==F(4,5)
print('主例',u,polynomial(u,F(1,2)),left_energy,right_energy)


def discriminant(a,b,c):
    return b*b-a*c


deltas = tuple(discriminant(*coeff) for coeff in ((2,2,2),(1,0,-2)))
tricomi = tuple(discriminant(y,0,1) for y in (1,-1,0))
assert deltas==(0,2) and tricomi==(-1,1,0)
print('PDE-E01',deltas,tricomi)

outputs=[]
for x,t in ((4,1),(1,1)):
    label=x-3*t
    u_x=2*label-1
    u_t=-3*u_x
    assert u_t+3*u_x==0
    outputs.append((label,label**2-label))
assert outputs==[(1,0),(-2,6)]
print('PDE-E02',outputs)


def half_line(x,t):
    if x>=2*t:
        return x-2*t
    return t-F(x,2)


a,b=half_line(3,1),half_line(1,2)
assert (a,b)==(1,F(3,2))
assert half_line(2,1)==0 and 1-F(2,2)==0
assert (-2)+2*1==0 and 1+2*F(-1,2)==0
print('PDE-E03',a,b,'拼接值 0，导数',1,F(-1,2))

t=log(2)/2
mode_factors=tuple(exp(-2*n*n*t) for n in (1,3))
u=3*mode_factors[0]*sin(pi/2)-mode_factors[1]*sin(3*pi/2)
assert isclose(mode_factors[0],F(1,2)) and isclose(mode_factors[1],F(1,512))
assert isclose(u,F(769,512))
print('PDE-E04',mode_factors,u,F(769,512))

kt=log(2)/8
kappa=2
heat=lambda x:2*exp(-4*kt)*sin(2*x)
heat_dx=lambda x:4*exp(-4*kt)*cos(2*x)
computed_energy=quad(lambda x: heat(x)**2/2,0,pi)
computed_decay=-kappa*quad(lambda x:heat_dx(x)**2,0,pi)
assert isclose(computed_energy,pi/2) and isclose(computed_decay,-8*kappa*computed_energy)
print('PDE-E05',computed_energy,computed_decay)

x,t,c=0,pi/4,2
lo,hi=x-c*t,x+c*t
wave_output=(cos(lo)+cos(hi))/2+quad(lambda _:3,lo,hi)/(2*c)
interval=(1-2*c,1+2*c)
assert isclose(wave_output,3*pi/4) and interval==(-3,5)
print('PDE-E06',wave_output,interval)

for t, expected in ((0,(0,pi)),(pi/4,(pi,0))):
    kinetic=quad(lambda x:(-2*sin(2*t)*sin(2*x))**2/2,0,pi)
    potential=quad(lambda x:(2*cos(2*t)*cos(2*x))**2/2,0,pi)
    assert isclose(kinetic,expected[0],abs_tol=1e-12)
    assert isclose(potential,expected[1],abs_tol=1e-12)
    assert isclose(kinetic+potential,pi)
    print('PDE-E07',t,kinetic,potential,kinetic+potential)

rect=lambda x,y:sin(2*x)*sinh(2*y)/sinh(2)
point=rect(pi/4,0.5)
assert isclose(point,1/(2*cosh(1))) and isclose(point,0.324027,abs_tol=5e-7)
assert all(isclose(rect(x,1),sin(2*x),abs_tol=1e-12) and isclose(rect(x,0),0,abs_tol=1e-12) for x in (0,pi/4,pi/2))
assert all(isclose(rect(x,0.5),0,abs_tol=1e-12) for x in (0,pi))
print('PDE-E08',point)

disk=lambda x,y:2+x*x-y*y
cardinal=tuple(disk(x,y) for x,y in ((1,0),(-1,0),(0,1),(0,-1)))
assert (min(cardinal),max(cardinal),disk(0,0))==(1,3,2)
print('PDE-E09',min(cardinal),max(cardinal),disk(0,0))

rhs=(-1,2)
u=(F(-1,12),0,F(1,2),F(-1,3))
du=differentiate(u)
assert integral((1,))==1 and integral(rhs)==0
assert tuple(-v for v in differentiate(du))==rhs and integral(u)==0
assert polynomial(du,0)==polynomial(du,1)==0
endpoints=(polynomial(u,0),polynomial(u,1))
assert endpoints==(F(-1,12),F(1,12))
print('PDE-E10',integral((1,)),integral(rhs),endpoints)

dv=(0,-2)
first=integral(dv,F(-1),F(0))
second=integral(dv,F(0),F(1))
assert (first,second,first-second)==(1,-1,2)
print('PDE-E11',first,second,first-second)

initial_norm=sqrt(pi/2)
for n,expected in ((1,2.718),(3,8103.084)):
    terminal_norm=exp(-n*n)*sqrt(quad(lambda x:sin(n*x)**2,0,pi))
    magnification=initial_norm/terminal_norm
    assert isclose(magnification,exp(n*n)) and isclose(magnification,expected,rel_tol=0,abs_tol=5e-4)
    print('PDE-E12',n,initial_norm,terminal_norm,magnification)
