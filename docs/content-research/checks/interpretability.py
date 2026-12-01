"""Check the interpretability example and exercises with Python 3."""
from fractions import Fraction as F
from math import sqrt


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def integrate_simpson(fn, steps=20):
    endpoint_sum = F(fn(F(0))) + F(fn(F(1)))
    interior_sum = sum((4 if i % 2 else 2) * fn(F(i, steps)) for i in range(1, steps))
    return (endpoint_sum + interior_sum) / (3 * steps)


def integrated_gradients(gradient, baseline, target):
    baseline = tuple(map(F, baseline))
    displacement = tuple(F(x)-r for x,r in zip(target,baseline))
    result = []
    for i, step in enumerate(displacement):
        integral = integrate_simpson(
            lambda alpha: gradient(*(r+alpha*d for r,d in zip(baseline,displacement)))[i])
        result.append(step*integral)
    return tuple(result)


def accuracy(labels, predictions):
    return F(sum(a==b for a,b in zip(labels,predictions)),len(labels))


def permute(rows, columns, order):
    return [tuple(rows[order[i]][j] if j in columns else v for j,v in enumerate(row))
            for i,row in enumerate(rows)]


def patch(clean, corrupted, indices):
    return tuple(clean[i] if i in indices else x for i,x in enumerate(corrupted))


def main():
    def f(x, y):
        return 3*x+2*x*y-y*y

    gradient = lambda x,y:(3+2*y, 2*x-2*y)
    a = integrated_gradients(gradient,(1,0),(3,2))
    show("example attributions, score, baseline, gap/residual",
         (a,f(3,2),f(1,0),sum(a),sum(a)-(f(3,2)-f(1,0))), ((10,4),17,3,14,0))

    g = lambda x,y:2*x-3*y+4
    a = integrated_gradients(lambda _x,_y:(2,-3),(0,1),(3,2))
    show("XI-E01 attributions, scores, difference",(a,g(3,2),g(0,1),sum(a)),((6,-3),4,1,3))

    grad_product = lambda x,y:(y,x)
    target = (2,3)
    terminal = tuple(a*b for a,b in zip(grad_product(*target),target))
    path = integrated_gradients(grad_product,(0,0),target)
    show("XI-E02 terminal and integrated gradient products",
         (terminal,sum(terminal),path,sum(path),2*3),((6,6),12,(3,3),6,6))
    different = []
    for r in ((2,0),(0,3)):
        different.append((integrated_gradients(grad_product,r,target),target[0]*target[1]-r[0]*r[1]))
    show("XI-E03 two baselines attributions and gaps",different,[((0,6),6),((6,0),6)])

    def discrete_ig(offset, count=4):
        path_points = [(F(i)+offset)/count for i in range(count)]
        derivative_sum = sum(3*(2*a)**2 for a in path_points)
        return 2*derivative_sum/count

    approximations = [discrete_ig(offset) for offset in (0,F(1,2))]
    show("XI-E04 IG quadrature and errors",
         (approximations,[abs(a-2**3) for a in approximations]),
         ([F(21,4),F(63,8)],[F(11,4),F(1,8)]))

    points = (0,1,2)
    weights = (1,2,1)
    ys = tuple(x*x for x in points)
    total = sum(weights)
    sx = sum(w*x for w,x in zip(weights,points))
    sy = sum(w*y for w,y in zip(weights,ys))
    xx = sum(w*x*x for w,x in zip(weights,points))
    xy = sum(w*x*y for w,x,y in zip(weights,points,ys))
    slope = F(total*xy-sx*sy, total*xx-sx*sx)
    intercept = (sy-slope*sx)/total
    wmse = sum(w*(y-(intercept+slope*x))**2 for w,x,y in zip(weights,points,ys))/total
    show("XI-E05 slope/intercept, MSE, and z=3 prediction/bias",
         (slope,intercept,wmse,intercept+3*slope,intercept+3*slope-3**2),
         (2,F(-1,2),F(1,4),F(11,2),F(-7,2)))

    y = (0,1,1,0)
    rows = list(zip(y,(0,0,1,1)))
    order = (2,3,0,1)
    permuted_x2 = permute(rows,{1},order)
    assert tuple(row[1] for row in permuted_x2) == (1,1,0,0)
    a = [accuracy(y,[r[0] for r in permute(rows,cols,order)]) for cols in (set(),{0},{1})]
    show("XI-E06 accuracies and drops",(a,[a[0]-v for v in a[1:]]),([1,0,1],[1,0]))

    y = (0,0,1,1)
    rows = list(zip(y,y))
    grouped = permute(rows,{0,1},order)
    solo = permute(rows,{0},order)
    assert all(a!=b for a,b in solo) and all(a==b for a,b in grouped)
    a = [accuracy(y,[int(any(r)) for r in permute(rows,cols,order)]) for cols in (set(),{0},{1},{0,1})]
    show("XI-E07 accuracies and drops, including grouped",
         (a,[a[0]-v for v in a[1:]]),([1,F(1,2),F(1,2),0],[F(1,2),F(1,2),1]))

    inserts = (set(),{0},{1},{0,1})
    s = [2*h1+3*h2 for h1,h2 in (patch((2,1),(0,0),p) for p in inserts)]
    show("XI-E08 corrupt/single/single/joint scores and recovery",
         (s,[F(v-s[0],s[-1]-s[0]) for v in s[1:]]),([0,4,3,7],[F(4,7),F(3,7),1]))
    show("XI-E09 product scores",
         [h1*h2 for h1,h2 in (patch((1,1),(0,0),p) for p in inserts)],[0,0,0,1])

    a,b = [integrated_gradients(lambda _x,_y:w,(0,0),(1,2)) for w in ((3,1),(-1,-1))]
    dot = sum(x*y for x,y in zip(a,b))
    norms_squared = [sum(x*x for x in v) for v in (a,b)]
    show("XI-E10 attribution vectors, dot and squared norms",(a,b,dot,norms_squared),
         ((3,2),(-1,-2),-7,[13,5]))
    cosine = dot/(sqrt(norms_squared[0])*sqrt(norms_squared[1]))
    assert abs(cosine-(-.868243)) < 5e-7
    print(f"XI-E10 cosine: {cosine:.9f}")

    vectors = ((1,2,3),(10,20,30),(-1,0,1))
    scaled = [tuple(F(x-min(v),max(v)-min(v)) for x in v) for v in vectors]
    show("XI-E11 per-vector min-max plotting values",scaled,[(0,F(1,2),1)]*3)

    model, truth = (0,1,1,0), (1,1,0,0)
    surrogates = ((0,1,1,0),(0,1,0,0))
    a,b = {"a","b"},{"b","c"}
    show("XI-E12 fidelity, task accuracy, Jaccard",
         ([accuracy(model,g) for g in surrogates],[accuracy(truth,g) for g in surrogates],
          F(len(a&b),len(a|b))),([1,F(3,4)],[F(1,2),F(3,4)],F(1,3)))


if __name__ == "__main__":
    main()
