"""Verify the model-based RL examples by exact small-state calculations."""
from fractions import Fraction as F
from itertools import accumulate, product


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def dot(probability, values):
    return sum(p*v for p,v in zip(probability,values))


def tv(p, q):
    return sum(abs(x-y) for x,y in zip(p,q))/2


def solve_two_state(transition, rewards, gamma):
    coefficients = [[F(i==j)-gamma*transition[i][j] for j in range(2)] for i in range(2)]
    (a,b),(c,d) = coefficients
    r0,r1 = rewards
    determinant = a*d-b*c
    return ((d*r0-b*r1)/determinant,(a*r1-c*r0)/determinant)


def roll_plan(x):
    results = []
    for actions in product((-1,0,1),repeat=2):
        states = tuple(accumulate(actions,initial=x))[1:]
        results.append((sum(s*s for s in states),actions,states))
    return min(results)


def mean(xs):
    return F(sum(xs),len(xs))


def main():
    gamma = F(4,5)
    true = ((F(3,4),F(1,4)),(0,1))
    model = ((F(1,2),F(1,2)),(0,1))
    true_value = solve_two_state(true,(0,1),gamma)
    model_value = solve_two_state(model,(0,1),gamma)
    max_tv = max(tv(p,q) for p,q in zip(true,model))
    bound = gamma*max_tv/(1-gamma)**2
    show("example true/model state values, sup error, transition TV and bound",
         (true_value,model_value,max(abs(a-b) for a,b in zip(true_value,model_value)),max_tv,bound),
         ((F(5,2),5),(F(10,3),5),F(5,6),F(1,4),5))

    counts = (5,3,0)
    raw = tuple(F(k,sum(counts)) for k in counts)
    smoothed = tuple(F(k+1,sum(counts)+len(counts)) for k in counts)
    assert sum(raw)==sum(smoothed)==1
    show("MB-E01 empirical and add-one probabilities",(raw,smoothed),
         ((F(5,8),F(3,8),0),(F(6,11),F(4,11),F(1,11))))

    p_a,p_b = ((F(3,4),F(1,4)),(F(1,4),F(3,4)))
    after = [dot(p,(2,6)) for p in (p_a,p_b)]
    action_values = [reward+F(9,10)*v for reward,v in zip((1,0),after)]
    show("MB-E02 successor means, action values and selected action",
         (after,action_values,"AB"[action_values.index(max(action_values))]),
         ([3,5],[F(37,10),F(9,2)],"B"))

    q = F(0)
    updates = []
    for reward,after_value in ((2,1),(1,2)):
        target = reward+F(1,2)*after_value
        q += F(1,2)*(target-q)
        updates.append((target,q))
    show("MB-E03 real and imagined TD targets and updates",updates,[(F(5,2),F(5,4)),(2,F(13,8))])

    one = [sum(F(3,4)**step*r for step,r in enumerate(rewards[:1])) for rewards in ((2,0),(0,4))]
    two = [sum(F(3,4)**step*r for step,r in enumerate(rewards[:2])) for rewards in ((2,0),(0,4))]
    show("MB-E04 one-step, two-step and preferred indices",
         (one,two,one.index(max(one)),two.index(max(two))),([2,0],[2,3],0,1))

    cost,actions,_ = initial = roll_plan(2)
    actual_after = 2+actions[0]-2
    new = roll_plan(actual_after)
    stale_next = actual_after+actions[1]
    show("MB-E05 initial plan, observed state, replanned result and stale cost",
         (initial,actual_after,new,stale_next**2),((1,(-1,-1),(1,0)),-1,(0,(1,0),(0,0)),4))

    value,learned = F(0),F(0)
    differences = []
    for _ in range(4):
        value *= 2
        learned = 2*learned+F(1,10)
        differences.append(learned-value)
    show("MB-E06 rollout errors",differences,[F(1,10),F(3,10),F(7,10),F(3,2)])

    v_true,v_model = (F(9,10)*dot((p,1-p),(4,0)) for p in (F(2,5),F(4,5)))
    safe = 2
    assert v_model > safe > v_true
    show("MB-E07 true and model risky values, real regret",
         (v_true,v_model,safe-v_true),(F(36,25),F(72,25),F(14,25)))

    p = (F(1,2),F(3,10),F(1,5))
    q = (F(1,4),F(7,20),F(2,5))
    f = (0,2,4)
    expected_values = (dot(p,f),dot(q,f))
    show("MB-E08 TV, expectations, gap and bound",
         (tv(p,q),expected_values,abs(expected_values[1]-expected_values[0]),tv(p,q)*(max(f)-min(f))),
         (F(1,4),(F(7,5),F(23,10)),F(9,10),1))

    summaries = []
    for predictions in ((1,2,4),(2,2,3)):
        center = mean(predictions)
        variance = mean([(x-center)**2 for x in predictions])
        summaries.append((center,variance,center-variance))
    show("MB-E09 ensemble means, variances and scores",summaries,
         [(F(7,3),F(14,9),F(7,9)),(F(7,3),F(2,9),F(19,9))])

    forecasts = (("1","1.9","2.6","3.2"),(".8","1.8","2.8","3.8"))
    scores = []
    for sequence in forecasts:
        errors = [abs(F(p)-y) for p,y in zip(sequence,(1,2,3,4))]
        scores.append((errors,mean(errors)))
    show("MB-E10 per-step and mean absolute errors",scores,
         [([0,F(1,10),F(2,5),F(4,5)],F(13,40)),([F(1,5)]*4,F(1,5))])

    a_steps,a_model,a_time,b_steps,b_time = 1500,6000,60,3000,40
    show("MB-E11 real sample ratio, saving, time ratio, model/real count",
         (F(a_steps,b_steps),b_steps-a_steps,F(a_time,b_time),F(a_model,a_steps)),
         (F(1,2),1500,F(3,2),4))

    transitions = {
        "A": (("stop",2,"T"),("go",0,"B")),
        "B": (("stop",5,"T"),("stay",1,"B")),
    }
    values = dict.fromkeys(("A","B","T"),F(0))
    sweeps = []
    for _ in range(3):
        new = {"T": F(0)}
        actions = {}
        for state, options in transitions.items():
            new[state],actions[state] = max((reward+values[successor]/2,action)
                                             for action,reward,successor in options)
        sweeps.append((tuple(new[k] for k in ("A","B")),actions))
        values = new
    show("MB-E12 first sweeps and fixed point",sweeps,
         [((2,5),{"A":"stop","B":"stop"}),((F(5,2),5),{"A":"go","B":"stop"}),
          ((F(5,2),5),{"A":"go","B":"stop"})])


if __name__ == "__main__":
    main()
