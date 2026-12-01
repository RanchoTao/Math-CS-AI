"""Recompute the model predictive control worked example and exercises."""
from fractions import Fraction as F
from itertools import product


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def rollout(initial, controls, amplitude=F(1)):
    positions = []
    current = initial
    for u in controls:
        current = amplitude*current + u
        positions.append(current)
    return tuple(positions)


def one_step(x, a, input_weight, terminal_weight, bound=None, terminal=None):
    u = -F(terminal_weight)*a*x/(input_weight+terminal_weight)
    if bound is not None or terminal is not None:
        ranges = []
        if bound is not None:
            ranges.append((-bound,bound))
        if terminal is not None:
            ranges.append((-terminal-a*x,terminal-a*x))
        low = max(lo for lo,_ in ranges)
        high = min(hi for _,hi in ranges)
        if low>high:
            return None
        u = min(max(u,low),high)
    next_state = a*x+u
    cost = x*x + input_weight*u*u + terminal_weight*next_state*next_state
    return u,next_state,cost


def main():
    first = one_step(F(2),F(1),1,2,bound=1,terminal=1)
    second = one_step(first[1],F(1),1,2,bound=1,terminal=1)
    shifted_cost = sum(x*x for x in (first[1],-first[1]))
    former_stage = 2**2+first[0]**2
    show("example two steps (u,x+,V), shifted cost and comparison",
         (first,second,shifted_cost,first[-1]-former_stage),
         ((-1,1,7),(F(-2,3),F(1,3),F(5,3)),2,2))
    assert second[-1]<=shifted_cost

    show("PC-E01 minimizer, successor and value",one_step(F(4),F(1,2),3,2),
         (F(-4,5),F(6,5),F(104,5)))

    act = F(3,5)
    feasible_region = 1+act
    def feasible_inputs(x):
        lo,hi = max(-act,-1-x),min(act,1-x)
        return (lo,hi) if lo<=hi else None

    for x in (F(-2),-feasible_region,F(0),feasible_region,F(2)):
        assert (feasible_inputs(x) is not None)==(abs(x)<=feasible_region)
    show("PC-E02 two input intervals and absolute feasible bound",
         ([feasible_inputs(x) for x in (F(9,5),F(3,2))],feasible_region),
         ([None,(F(-3,5),F(-1,2))],F(8,5)))

    x0, u0, u1, a = 2,F(0),F(-1,4),F(1,2)
    by_substitution = (a*x0+u0,a*a*x0+a*u0+u1)
    show("PC-E03 direct recurrence and substituted states",
         (rollout(x0,(u0,u1),a),by_substitution),((1,F(1,4)),(1,F(1,4))))

    def qp_cost(u0,u1):
        return sum(x*x for x in (1,*rollout(1,(u0,u1))))+u0*u0+u1*u1

    h00 = qp_cost(1,0)+qp_cost(-1,0)-2*qp_cost(0,0)
    h11 = qp_cost(0,1)+qp_cost(0,-1)-2*qp_cost(0,0)
    h01 = qp_cost(1,1)-qp_cost(1,0)-qp_cost(0,1)+qp_cost(0,0)
    g0 = F(qp_cost(1,0)-qp_cost(-1,0),2)
    g1 = F(qp_cost(0,1)-qp_cost(0,-1),2)
    det = h00*h11-h01*h01
    optimum = ((-g0*h11+h01*g1)/det,(-h00*g1+g0*h01)/det)
    show("PC-E04 Hessian, linear term, determinant, joint optimum, states and cost",
         (((h00,h01),(h01,h11)),(g0,g1),det,optimum,rollout(1,optimum),qp_cost(*optimum)),
         (((6,2),(2,4)),(4,2),20,(F(-3,5),F(-1,5)),(F(2,5),F(1,5)),F(8,5)))

    x = F(1,2)
    u = -F(3,10)*x
    end = F(4,5)*x+u
    change = 2*(end**2-x**2)
    stage = x**2+u**2
    assert abs(u)<=F(1,5) and abs(end)<=x and change<=-stage
    show("PC-E05 terminal input, state, value difference and stage cost",
         (u,end,change,stage),(F(-3,20),F(1,4),F(-3,8),F(109,400)))

    plan = (-1,-1,F(-1,2))
    nominal = rollout(F(5,2),plan)
    shifted = (*plan[1:],-nominal[-1])
    good = rollout(nominal[0],shifted)
    observed = nominal[0]+F(3,2)
    invalid = rollout(observed,shifted)
    recovered = rollout(observed,(-1,-1,-1))
    assert abs(good[-1])<=1 and abs(invalid[-1])>1 and abs(recovered[-1])<=1
    show("PC-E06 nominal, shifted nominal, observed, shifted disturbed and replan",
         (nominal,good,observed,invalid,recovered),
         ((F(3,2),F(1,2),0),(F(1,2),0,0),3,(2,F(3,2),F(3,2)),(2,1,0)))

    def slack_cost(u):
        eps = max(0,abs(F(9,5)+u)-1)
        return u*u+10*eps, u, eps

    optimum = min(slack_cost(F(i,50)) for i in range(-30,31))
    assert 2*(-F(3,5))+10>0
    show("PC-E07 smallest cost, input, slack",optimum,(F(59,25),F(-3,5),F(1,5)))

    grid = [F(i,5) for i in range(-5,6)]
    slew = F(2,5)
    options = [(rollout(2,(u,v))[-1]**2,(u,v)) for u,v in product(grid,repeat=2)
               if abs(u)<=slew and abs(v-u)<=slew]
    show("PC-E08 optimum with rate constraints",min(options),(F(16,25),(F(-2,5),F(-4,5))))

    plans = ((1,0),(F(1,2),F(1,2)))
    def tracking_cost(w, plan):
        return sum((x-1)**2 for x in rollout(0,plan))+w*sum(u*u for u in plan)

    values = [tuple(tracking_cost(weight,plan) for plan in plans) for weight in (F(1,5),F(1),F(1,2))]
    show("PC-E09 comparisons at 1/5, 1, 1/2",values,
         [(F(1,5),F(7,20)),(1,F(3,4)),(F(1,2),F(1,2))])

    x, w_max = F(9,10), F(1,5)
    interval = [(x+u-w_max,x+u+w_max) for u in (F(1,10),F(-1,10))]
    show("PC-E10 nominal bound and disturbed intervals",(1-w_max,interval),
         (F(4,5),[(F(4,5),F(6,5)),(F(3,5),1)]))

    times = (6,8,10,13,15)
    ok = sum(t<=10 for t in times)
    show("PC-E11 deadline successes and fraction",(ok,F(ok,len(times))),(3,F(3,5)))

    def enumeration(n):
        candidates = []
        for u in product((-1,0,1),repeat=n):
            trajectory = (2,*rollout(2,u))
            if trajectory[-1]!=0 or max(map(abs,trajectory))>2:
                continue
            candidates.append((sum(x*x+a*a for x,a in zip(trajectory,u)),u))
        return sorted(candidates)

    results = [enumeration(n) for n in (1,2,3)]
    show("PC-E12 feasible plans and costs by horizons",
         results,[[],[(7,(-1,-1))],[(7,(-1,-1,0)),(8,(-1,0,-1)),(11,(0,-1,-1))]])


if __name__ == "__main__":
    main()
