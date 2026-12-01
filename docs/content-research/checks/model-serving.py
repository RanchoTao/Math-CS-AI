"""Recompute the serving and deployment worked results with Python 3."""
from fractions import Fraction as F
from math import ceil, floor


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def ready_route(weights, loaded, ready):
    return all(p==0 or version in loaded & ready for version,p in weights.items())


def percentile(samples, p):
    return sorted(samples)[ceil(len(samples)*p)-1]


def main():
    total = 20_000
    share = F(1,20)
    old_rate, new_rate, max_rate = F(2,1000),F(2,100),F(5,1000)
    counts = ((1-share)*total,share*total)
    errors = (counts[0]*old_rate,counts[1]*new_rate)
    mixed = sum(errors)/total
    limit = (max_rate-old_rate)/(new_rate-old_rate)
    assert (1-limit)*old_rate+limit*new_rate==max_rate
    show("example counts, errors, mixture, cap",
         (counts,errors,mixed,limit),((19000,1000),(38,20),F(29,10000),F(1,6)))

    old_shape, new_shape, batch = 4,6,3
    show("SV-E01 raw bytes and shape-compatible",
         (batch*old_shape*4,batch*new_shape*4,old_shape==new_shape),(48,72,False))

    model_version_policy = {7,8}
    stages = ({"stable":7,"canary":8},{"stable":8,"canary":8},{"stable":7})
    assert all(set(s.values())<=model_version_policy for s in stages)
    show("SV-E02 stable sequence and concurrent loaded targets",
         ([s["stable"] for s in stages],model_version_policy),([7,8,7],{7,8}))

    desired, rate = 7,F(1,4)
    unavailable, surge = floor(desired*rate),ceil(desired*rate)
    show("SV-E03 unavailable, surge, min available, max counted replicas",
         (unavailable,surge,desired-unavailable,desired+surge),(1,2,6,9))

    run = 0
    first_ready = None
    for moment, pass_ in zip((0,5,10,15),(False,False,True,True)):
        run = run+1 if pass_ else 0
        if run>=2:
            first_ready = moment
            break
    show("SV-E04 first ready time seconds",first_ready,15)

    current, metric, target = 4,90,60
    hpa = ceil(F(current*metric,target))
    recovery_need = 360
    old_available = 4*60
    delta = recovery_need-old_available
    show("SV-E05 desired replica count, available capacity, deficit, extra pods",
         (hpa,old_available,delta,ceil(F(delta,60))),(6,240,120,2))

    stable,candidate = [10]*90,[100]*10
    combined = stable + candidate
    q = F(95,100)
    per_version = (percentile(stable,q),percentile(candidate,q))
    invalid_average = F(9,10)*per_version[0]+F(1,10)*per_version[1]
    show("SV-E06 combined p90 and p95, version p95s and invalid weighted average",
         (percentile(combined,F(9,10)),percentile(combined,q),per_version,invalid_average),(10,100,(10,100),19))

    def bucket_route(bucket):
        return "candidate" if bucket<10 else "stable"

    routes = [bucket_route(k) for k in (0,1,9,10,50,99)]
    show("SV-E07 fixed bucket routes and fraction",
         (routes,F(routes.count("candidate"),len(routes))),(["candidate"]*3+["stable"]*3,F(1,2)))

    rate, fraction = 100,F(1,5)
    cleave, mirror = (rate*(1-fraction),rate*fraction),(rate,rate*fraction)
    show("SV-E08 traffic split and shadow including total",
         (cleave,sum(cleave),mirror,sum(mirror)),((80,20),100,(100,20),120))

    q = F(1,20)
    upper = 1-float(q)**(1/200)
    assert abs(100*upper-1.4867)<5e-5
    n = 0
    while F(99,100)**n > q:
        n += 1
    assert F(99,100)**(n-1)>q>=F(99,100)**n
    show("SV-E09 minimum number with zero errors",n,299)
    print(f"SV-E09 upper error bound with n=200: {upper:.10%}")

    live = {7,8}
    traffic = {7:F(9,10),8:F(1,10)}
    cases = (ready_route(traffic,live,{7}),ready_route(traffic,live,{7,8}),
             ready_route({7:1,8:0},live,{8}))
    show("SV-E10 route permissions",cases,(False,True,False))

    normalized = tuple(F(5-center,scale) for center,scale in ((3,2),(8,3)))
    show("SV-E11 normalized values and classifier flags",
         (normalized,tuple(x>=0 for x in normalized)),((1,-1),(True,False)))

    def gate(n, failures, p95):
        observed = F(failures,n)
        if n<100:
            return "hold",observed
        if observed>F(1,100) or p95>30:
            return "rollback",observed
        return "promote",observed

    stages = [gate(*row) for row in ((80,0,24),(120,1,25),(160,4,35))]
    show("SV-E12 decisions and per-stage error rates",
         stages,[("hold",0),("promote",F(1,120)),("rollback",F(1,40))])


if __name__ == "__main__":
    main()
