from fractions import Fraction as F
from math import exp, isclose, log, pi, prod
from statistics import mean


def near(actual, expected, tol=1e-10):
    assert isclose(actual, expected, abs_tol=tol, rel_tol=0), (actual, expected)


def det2(matrix):
    (a,b),(c,d) = matrix
    return a*d-b*c


def pair_forward(z):
    z1,z2 = z
    scale = 2.0**z1
    return (z1,scale*z2+z1), z1*log(2)


def pair_inverse(x):
    x1,x2 = x
    return (x1,(x2-x1)*2.0**(-x1)), -x1*log(2)


main_z = (1,2)
point, ldet = pair_forward(main_z)
back, ildet = pair_inverse(point)
base_log_prob = -log(2*pi)-sum(z*z for z in main_z)/2
forward_log_prob = base_log_prob-ldet
inverse_log_prob = base_log_prob+ildet
assert point == (1,5) and back == main_z
near(exp(ldet),2)
near(forward_log_prob,inverse_log_prob)
near(forward_log_prob,-log(4*pi)-F(5,2))
near(forward_log_prob,-5.031024,5e-7)
print('主例', point,back,exp(ldet),forward_log_prob)

support = tuple(3*z-2 for z in (0,1))
density = F(1,support[1]-support[0])
lo,hi = (-1,0)
p_interval = density*(hi-lo)
inverse_interval = tuple(F(x+2,3) for x in (lo,hi))
assert support == (-2,1) and inverse_interval == (F(1,3),F(2,3))
assert p_interval == inverse_interval[1]-inverse_interval[0] == F(1,3)
print('NF-E01', support,density,inverse_interval,p_interval)

at_x = 1
source = F(3-at_x,2)
p_left = exp(-source)
x_density = p_left/abs(-2)
assert source == 1
near(x_density,0.183940,5e-7)
near(p_left,0.367879,5e-7)
print('NF-E02', 'X <= 3',source,x_density,p_left)


def matvec(matrix, vector):
    return tuple(sum(a*b for a,b in zip(row,vector)) for row in matrix)


def matmul(left,right):
    columns = tuple(zip(*right))
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in columns) for row in left)


def inverse2(m):
    (a,b),(c,d) = m
    delta = det2(m)
    return ((F(d,delta),F(-b,delta)),(F(-c,delta),F(a,delta)))


g1 = ((2,0),(1,1))
swap = ((0,1),(1,0))
g2 = ((1,0),(1,3))
stages = []
state = (1,2)
for layer in (g1,swap,g2):
    state = matvec(layer,state)
    stages.append(state)
determinants = tuple(det2(layer) for layer in (g1,swap,g2))
combined = matmul(matmul(g2,swap),g1)
back = matvec(inverse2(combined),state)
assert tuple(stages) == ((2,3),(3,2),(3,9))
assert determinants == (2,-1,3) and det2(combined) == prod(determinants) == -6
assert back==(1,2)
near(sum(log(abs(d)) for d in determinants),log(6))
print('NF-E03', stages,determinants,det2(combined),log(6),back)

hold_first = ((1,0),(1,1))
hold_second = ((1,1),(0,1))
p = matvec(hold_first,(1,2))
s = matvec(hold_second,p)
assert p==(1,3) and s==(4,3)
assert det2(matmul(hold_second,hold_first)) == 1
print('NF-E04', p,s,0)

channel_map = ((1,2),(3,1))
channel = matvec(channel_map,(1,2))
single = det2(channel_map)
block_abs = abs(prod([single]*3))
assert (channel,single,block_abs)==((5,5),-5,125)
near(log(block_abs),3*log(5))
print('NF-E05', channel,single,block_abs,log(block_abs))

z = (1,-1,2)
x1 = z[0]+1
x2 = 2*z[1]+x1
x3 = 3*z[2]-x2
x = (x1,x2,x3)
inverse = (x1-1,F(x2-x1,2),F(x3+x2,3))
diag_product = prod((1,2,3))
assert x==(2,0,6) and inverse==z and diag_product==6
print('NF-E06', x,inverse,diag_product)

expected_pairs = (((0,-1),(0,-1)),((1,2),(1,5)),((-1,3),(-1,F(1,2))))
for initial, expected_x in expected_pairs:
    point, forward_logdet = pair_forward(initial)
    recovered, inverse_logdet = pair_inverse(point)
    assert point == expected_x
    near(forward_logdet,initial[0]*log(2),1e-12)
    near(inverse_logdet,-point[0]*log(2),1e-12)
    near(forward_logdet+inverse_logdet,0,1e-12)
    for a,b in zip(initial,recovered):
        near(a,b,1e-12)
    print('NF-E07', initial,point,recovered,forward_logdet,inverse_logdet)

eps = 1e-5
derivative_cols = []
for i in (0,1):
    plus = tuple(x + eps*(i==j) for j,x in enumerate(main_z))
    minus = tuple(x - eps*(i==j) for j,x in enumerate(main_z))
    y_plus,y_minus = pair_forward(plus)[0], pair_forward(minus)[0]
    derivative_cols.append(tuple((a-b)/(2*eps) for a,b in zip(y_plus,y_minus)))
numerical_jac = tuple(zip(*derivative_cols))
analytic = ((1,0),(1+4*log(2),2))
for row, reference in zip(numerical_jac,analytic):
    for actual, expected in zip(row,reference):
        near(actual,expected,1e-8)
near(det2(numerical_jac),2,1e-8)
print('NF-E08', numerical_jac,det2(numerical_jac))

samples = (-1,3)
constant = log(2*pi)/2


def nll(mu,sigma):
    zs = tuple(F(x-mu,sigma) for x in samples)
    mean_sq = mean(z*z for z in zs)
    return zs,mean_sq,constant+mean_sq/2+log(sigma)


a,b = nll(0,1),nll(1,2)
assert a[:2]==((-1,3),5) and b[:2]==((-1,1),1)
near(a[-1]-b[-1],2-log(2))
near(a[-1]-b[-1],1.306853,5e-7)
print('NF-E09', a,b,a[-1]-b[-1])

mass = F(2**3-1**3,8)
midpoint = 3*F(3,2)**2/8
expected_log = log(6)-2
log_bound = log(mass)
def log_density(q):
    return log(3*q*q/8)
numerical_mean = mean(log_density(1+(i+0.5)/5000) for i in range(5000))
assert mass == F(7,8) and midpoint == F(27,32) and expected_log < log_bound
near(expected_log,numerical_mean,1e-8)
print('NF-E10', mass,midpoint,expected_log,log_bound)

nlls = [n*log(2) for n in (6,10)]
bpd = sum(nlls)/(2*len(nlls)*log(2))
near(bpd,4)
print('NF-E11', bpd)

scales = (-50,-5)
results = tuple((s,exp(s),1+exp(s),((1+exp(s))-1)/exp(s)) for s in scales)
assert results[0][2:]==(1.0,0.0)
near(results[1][2],1.006738,5e-7)
near(results[1][3],1)
near(results[0][1]/1e-22,1.93,0.005)
for s, size, x2, back in results:
    print('NF-E12', s,size,x2,back,'logdet',s,-s,'error',abs(back-1))
