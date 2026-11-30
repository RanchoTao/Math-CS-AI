from fractions import Fraction as F
from math import cos, exp, isclose, log, pi, sin
from statistics import mean


def euler(initial, h, n, field):
    states = [initial]
    for k in range(n):
        states.append(states[-1] + h*field(k*h, states[-1]))
    return states


def near(actual, expected, tol=1e-10):
    assert isclose(actual, expected, rel_tol=0, abs_tol=tol), (actual, expected)


theta = log(2)
z = lambda t: 2*exp(theta*t)
objective = lambda a: (2*exp(a)-3)**2/2
a = lambda t: (z(1)-3)*exp(theta*(1-t))
quadrature = mean(z((i+0.5)/100)*a((i+0.5)/100) for i in range(100))
epsilon = 1e-6
difference = (objective(theta+epsilon)-objective(theta-epsilon))/(2*epsilon)
for actual, expected in [(z(1),4),(objective(theta),0.5),(a(0),2),(quadrature,4),(difference,4)]:
    near(actual, expected, 1e-8)
print('主例', z(1), objective(theta), a(0), quadrature, difference)

endpoint = euler(F(1), F(1,4), 4, lambda t,z: -z)[-1]
error = abs(endpoint-exp(-1))
assert endpoint == F(81,256)
near(error, 0.051473, 5e-7)
print('NO-E01', endpoint, exp(-1), error)

h = F(1,4)
k1 = -2
euler_step = 1+h*k1
k2 = -2*euler_step
heun_step = 1+h*(k1+k2)/2
exact = exp(-2*h)
assert (k1,euler_step,k2,heun_step) == (-2,F(1,2),-1,F(5,8))
near(abs(euler_step-exact), 0.106531, 5e-7)
near(abs(heun_step-exact), 0.018469, 5e-7)
print('NO-E02', euler_step, heun_step, exact, abs(euler_step-exact), abs(heun_step-exact))

test_steps = (F(1,10),F(3,10),F(1,4))
factors = tuple(euler(F(1),h,1,lambda t,z:-8*z)[-1] for h in test_steps)
assert factors == (F(1,5),F(-7,5),-1)
assert abs(factors[0])<1<abs(factors[1]) and abs(factors[2])==1
print('NO-E03', factors, '正步长范围 0 < h < 1/4')

end = euler(F(1),F(1),2,lambda t,z:3)[-1]
sensitivity = euler(F(0),F(1),2,lambda t,s:1)[-1]
loss = F((end-5)**2,2)
param_grad = (end-5)*sensitivity
assert (end,sensitivity,loss,param_grad) == (7,2,2,4)
print('NO-E04', end, sensitivity, loss, param_grad)


def euler_linear(n, theta):
    h = F(1,n)
    states = euler(F(1),h,n,lambda t,z:theta*z)
    adjoint, g = 1, 0
    for state in reversed(states[:-1]):
        g += adjoint*h*state
        adjoint *= 1+h*theta
    return states[-1], g


endpoint, grad = euler_linear(4,1)
assert (endpoint,grad) == (F(625,256),F(125,64))
near(exp(1), 2.718282, 5e-7)
print('NO-E05', endpoint, grad, exp(1))

errors = []
for n in (4,8,16):
    grad = euler_linear(n,1)[1]
    h = F(1,n)
    assert grad == (1+h)**(n-1)
    eps = 1e-5
    plus = euler_linear(n,1+eps)[0]
    minus = euler_linear(n,1-eps)[0]
    finite = (plus-minus)/(2*eps)
    near(finite, grad, 1e-7)
    errors.append(abs(grad-exp(1)))
    print('NO-E06', n, grad, finite, errors[-1])
assert errors[0] > errors[1] > errors[2]

true_endpoint = exp(-8)
perturbed_start = (true_endpoint+1e-4)*exp(8)
reverse_error = perturbed_start-1
near(reverse_error, 0.298096, 5e-7)
print('NO-E07', reverse_error)

atol, relative = F(1,10**6), F(1,10**3)
sizes = (2,F(1,10**4))
scaled = tuple(atol+relative*x for x in sizes)
assert scaled == (F(2001,10**6),F(11,10**7))
assert relative*sizes[0]>atol>relative*sizes[1]
print('NO-E08', scaled)

times, targets = (1,3),(4,4)
predictions = tuple(2+1*t for t in times)
residuals = tuple(p-y for p,y in zip(predictions,targets))
loss = sum(F(r*r,2) for r in residuals)
adj_before_adding_t1 = residuals[-1]
adj_after_adding_t1 = sum(residuals)
grad_direct = sum(r*t for r,t in zip(residuals,times))
grad_via_adjoint = (times[1]-times[0])*adj_before_adding_t1+times[0]*adj_after_adding_t1
assert predictions == (3,5) and residuals == (-1,1)
assert (loss,adj_before_adding_t1,adj_after_adding_t1,grad_direct,grad_via_adjoint) == (1,1,0,2,2)
print('NO-E09', predictions, loss, (adj_before_adding_t1,adj_after_adding_t1), grad_direct)

mapped = tuple((x*cos(pi),x*sin(pi)) for x in (-1,1))
for x, (u,v) in zip((-1,1),mapped):
    near(u,-x)
    near(v,0)
print('NO-E10', mapped)

cost_ratio = F(124,40)
error_ratio = F(4,10**5)/F(2,10**3)
assert (cost_ratio,error_ratio) == (F(31,10),F(1,50))
print('NO-E11', cost_ratio,error_ratio,'模拟数据')

times, targets = (F(1,2),F(2)), (2,3)
grad_slope = sum(t*t for t in times)
theta = sum(t*(y-1) for t,y in zip(times,targets))/grad_slope
predictions = tuple(1+theta*t for t in times)
residuals = tuple(p-y for p,y in zip(predictions,targets))
assert grad_slope > 0 and sum(t*r for t,r in zip(times,residuals)) == 0
loss = sum(r*r/2 for r in residuals)
assert (theta,predictions,residuals,loss) == (F(18,17),(F(26,17),F(53,17)),(F(-8,17),F(2,17)),F(2,17))
print('NO-E12', theta,predictions,residuals,loss)
