from fractions import Fraction as F
from math import log2


def collide(m_a,m_b,u_a,u_b,e):
    relative = u_b-u_a
    j = -(1+e)*relative / (1/m_a+1/m_b) if relative < 0 else F(0)
    return j, (u_a-j/m_a,u_b+j/m_b)


def momentum(masses, velocities):
    return sum(m*v for m,v in zip(masses,velocities))


def energy(masses, velocities):
    return sum(m*v*v/2 for m,v in zip(masses,velocities))


masses=(F(2),F(1))
pre=(F(3),F(0))
j,after=collide(*masses,*pre,F(1,2))
p_old,p_new=(momentum(masses,v) for v in (pre,after))
e_old,e_new=(energy(masses,v) for v in (pre,after))
assert j==3 and after==(F(3,2),3)
assert after[1]-after[0]==F(3,2) and p_old==p_new==6
assert (e_old,e_new,e_old-e_new)==(9,F(27,4),F(9,4))
print('主例',j,after,p_old,p_new,e_old,e_new)

x,v,a,h=F(3),F(1),F(-10),F(1,10)
updated=v+h*a
positions=(x+h*v,x+h*updated,x+h*v+a*h*h/2)
assert updated==0 and positions==(F(31,10),3,F(61,20))
print('PS-E01',updated,positions)

x,v,h,k=F(1),F(0),F(1,4),4
ex=(x+h*v,v-h*k*x)
semi=(x+h*ex[1],ex[1])
denominator=1+k*h*h
implicit=((x+h*v)/denominator,(v-h*k*x)/denominator)
def oscillator_energy(state):
    x,v=state
    return (v*v+k*x*x)/2
energies=tuple(oscillator_energy(s) for s in ((x,v),ex,semi,implicit))
assert ex==(1,-1) and semi==(F(3,4),-1) and implicit==(F(4,5),F(-4,5))
assert implicit[0]==x+h*implicit[1] and implicit[1]==v-h*k*implicit[0]
assert energies==(2,F(5,2),F(13,8),F(8,5))
print('PS-E02',ex,semi,implicit,energies)

xa,xb,va,vb=0,F(3,2),0,-1
rest,stiffness,damping=1,8,2
stretch=(xb-xa)-rest
elastic=stiffness*stretch
damp=damping*(vb-va)
force=(elastic+damp,-elastic-damp)
accelerations=(force[0]/F(1),force[1]/F(2))
assert (stretch,elastic,damp,force,accelerations)==(F(1,2),4,-2,(2,-2),(2,-1))
print('PS-E03',stretch,elastic,damp,force,accelerations)

masses=(F(1),F(1))
before=(F(2),F(-1))
states=tuple(collide(*masses,*before,e)[1] for e in (F(1),F(0)))
assert states==((-1,2),(F(1,2),F(1,2)))
assert all(momentum(masses,s)==1 for s in (before,*states))
energies=tuple(energy(masses,s) for s in (before,*states))
assert energies==(F(5,2),F(5,2),F(1,4)) and energies[0]-energies[-1]==F(9,4)
print('PS-E04',states,energies)

r,j=(1,0),(0,6)
torque=r[0]*j[1]-r[1]*j[0]
linear=tuple(F(component,2) for component in j)
angular=F(torque,4)
assert (linear,torque,angular)==((0,3),6,F(3,2))
print('PS-E05',linear,torque,angular)

mg=F(2)*10
max_friction=F(3,10)*mg
kinetic=F(1,5)*mg
friction = tuple(-applied if applied<=max_friction else -kinetic for applied in (5,7))
accel = tuple((applied+f)/F(2) for applied,f in zip((5,7),friction))
assert (mg,max_friction,kinetic,friction,accel)==(20,6,4,(-5,-4),(0,F(3,2)))
print('PS-E06',mg,max_friction,kinetic,friction,accel)


def sweep_1d(y0,v,lower,upper,h):
    if v==0:
        return (F(0),h) if lower<=y0<=upper else None
    entry,exit = sorted(((lower-y0)/v,(upper-y0)/v))
    lo,hi=max(F(0),entry),min(h,exit)
    return (lo,hi) if lo<=hi else None


y0,v,lower,upper,h=F(3,10),-5,F(0),F(1,20),F(1,10)
segment=sweep_1d(y0,v,lower,upper,h)
end=y0+h*v
assert end==F(-1,5) and not lower<=y0<=upper and not lower<=end<=upper
assert segment==(F(1,20),F(3,50))
assert y0+v*segment[0]==upper
assert sweep_1d(y0,v,lower,upper,F(1,100)) is None
assert sweep_1d(F(0),0,lower,upper,h)==(0,h)
print('PS-E07',end,segment,h-segment[0])

old=(0,2,4,6)
move=F(1,4)
advected=tuple((1-move)*q+move*old[i-1] for i,q in enumerate(old))
assert advected==(F(3,2),F(3,2),F(7,2),F(11,2))
assert sum(advected)==sum(old)==12 and max(advected)<max(old)
print('PS-E08',advected,sum(advected))


def div(u):
    return tuple(u[(i+1)%len(u)]-value for i,value in enumerate(u))


def grad(p):
    return tuple(value-p[i-1] for i,value in enumerate(p))


def linear_solve(rows,right):
    augmented = [list(map(F,(*row,b))) for row,b in zip(rows,right)]
    size=len(augmented)
    for c in range(size):
        r=next(r for r in range(c,size) if augmented[r][c])
        augmented[c],augmented[r]=augmented[r],augmented[c]
        pivot=augmented[c][c]
        augmented[c]=[a/pivot for a in augmented[c]]
        for r in range(size):
            if r!=c:
                scale=augmented[r][c]
                augmented[r]=[a-scale*b for a,b in zip(augmented[r],augmented[c])]
    return tuple(r[-1] for r in augmented)


u_star=(3,-1,1)
rhs=div(u_star)
p=linear_solve(((-2,1,1),(1,-2,1),(1,1,1)), (*rhs[:2],0))
correction=grad(p)
new=tuple(u-g for u,g in zip(u_star,correction))
assert rhs==(-4,2,2) and p==(F(4,3),F(-2,3),F(-2,3))
assert sum(p)==0 and div(correction)==rhs and correction==(2,-2,0)
assert new==(1,1,1) and div(new)==(0,0,0)
print('PS-E09',rhs,p,correction,new,div(new))

dx=F(1,20)
speed=F(5,2)
max_step=dx/speed
steps=(F(3,100),F(1,100))
numbers=tuple(speed*dt/dx for dt in steps)
assert max_step==F(1,50) and numbers==(F(3,2),F(1,2))
assert 1-numbers[0]==F(-1,2) and 1-numbers[1]==F(1,2)
print('PS-E10',max_step,numbers)


fixed=F(0)
predicted=F(5,4)
max_length=F(11,10)
corrected=fixed+min(max_length,predicted-fixed)
delta=corrected-predicted
assert (fixed,corrected,delta)==(0,F(11,10),F(-3,20))
print('PS-E11',fixed,corrected,delta)

steps=(F(1,10),F(1,20),F(1,40))
errors=(F(8,100),F(4,100),F(2,100))
orders=tuple(log2(e0/e1)/log2(h0/h1) for e0,e1,h0,h1 in zip(errors,errors[1:],steps,steps[1:]))
assert orders==(1,1)
print('PS-E12',steps,errors,orders)
