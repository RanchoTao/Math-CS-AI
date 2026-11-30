from fractions import Fraction as F
from itertools import product
from math import dist, exp, isclose, log, log1p
from statistics import mean


def diagonal_probabilities(rows):
    return tuple(row[i] / sum(row) for i, row in enumerate(rows))


def negative_log_mean(probs):
    return -mean(map(log, probs))


def stable_loss(scores):
    def loss_each(row, target):
        maximum = max(row)
        return (maximum - row[target]) + log(sum(exp(s-maximum) for s in row))
    return mean(loss_each(row, i) for i, row in enumerate(scores))


def symmetric_loss(scores):
    return mean((stable_loss(scores), stable_loss(tuple(zip(*scores)))))


counts = ((F(4),F(1)),(F(2),F(2)))
i2t = diagonal_probabilities(counts)
t2i = diagonal_probabilities(tuple(zip(*counts)))
main_loss = mean(map(negative_log_mean, (i2t, t2i)))
assert i2t == (F(4,5), F(1,2)) and t2i == (F(2,3), F(2,3))
assert isclose(main_loss, -log(F(8,45))/4, abs_tol=1e-15)
assert isclose(main_loss, 0.431805, abs_tol=5e-7)
print('主例', i2t, t2i, main_loss)

image = (3,4)
texts = ((0,2),(-4,3))
norms = tuple(dist(v, (0,0)) for v in (image, *texts))
dots = tuple(sum(x*y for x,y in zip(image, t)) for t in texts)
cosines = tuple(d/(norms[0]*n) for d,n in zip(dots, norms[1:]))
assert norms == (5,2,5) and dots == (8,0) and cosines == (0.8, 0)
print('MM-E01', norms, dots, cosines)

frames, audio = (0,F(1,2),1), (F(1,8),F(3,4))
pairs = tuple((i,j) for i,t in enumerate(frames,1) for j,u in enumerate(audio,1) if abs(t-u) <= F(1,4))
shapes = ((len(frames),4), (len(audio),4))
assert pairs == ((1,1),(2,2),(3,2)) and shapes == ((3,4),(2,4))
print('MM-E02', pairs, shapes)

points = tuple(product((0,1), repeat=2))
values = tuple(x+z-2*x*z for x,z in points)
classify = tuple(int(f >= F(1,2)) for f in values)
assert values == classify == (0,1,1,0)
assert all(
    tuple(int(a*x+b*z+c>=0) for x,z in points) != classify
    for a,b,c in product(range(-4,5), repeat=3)
)
print('MM-E03', values, '交互阈值检查通过')

probabilities = (F(4,5),F(3,10))
weights = (F(3,5),F(2,5))
weighted = [p*w for p,w in zip(probabilities,weights)]
all_present = sum(weighted)
image_only = weighted[0]/weights[0]
missing_as_zero = weighted[0]
assert (all_present,image_only,missing_as_zero) == (F(3,5),F(4,5),F(12,25))
assert missing_as_zero < F(1,2) <= image_only
print('MM-E04', all_present,image_only,missing_as_zero)

values = (2,6,100)
full = (3,1,3)
masked = (3,1,0)
masked_weights = tuple(F(a,sum(masked)) for a in masked)
full_weights = tuple(F(a,sum(full)) for a in full)
masked_output, full_output = (sum(a*v for a,v in zip(w,values)) for w in (masked_weights,full_weights))
assert masked_weights == (F(3,4),F(1,4),0) and full_weights == (F(3,7),F(1,7),F(3,7))
assert (masked_output,full_output) == (3,F(312,7))
print('MM-E05', masked_weights, full_weights, masked_output, full_output)

x, y = log(3), 0.0
loss = lambda a,b: log1p(exp(a-b))
step = 1e-5
gradient = ((loss(x+step,y)-loss(x-step,y))/(2*step), (loss(x,y+step)-loss(x,y-step))/(2*step))
assert isclose(loss(x,y), log(4), abs_tol=1e-15)
assert all(isclose(a,b,abs_tol=1e-8) for a,b in zip(gradient,(0.75,-0.75)))
assert loss(x-step,y) < loss(x,y)
print('MM-E06', loss(x,y), gradient)

logits = tuple(tuple(map(log,row)) for row in counts)
shifted = tuple(tuple(x+1000 for x in row) for row in logits)
original, offset = map(symmetric_loss,(logits,shifted))
assert isclose(original, main_loss, rel_tol=0, abs_tol=1e-13)
assert isclose(original, offset, rel_tol=0, abs_tol=1e-10)
print('MM-E07', original, offset, abs(original-offset))

mass = (4,4,1)
one_positive = -log(F(mass[0],sum(mass)))
two_positive = -log(F(sum(mass[:2]),sum(mass)))
assert isclose(one_positive, log(F(9,4))) and isclose(two_positive, log(F(9,8)))
assert isclose(one_positive-two_positive, log(2))
print('MM-E08', one_positive,two_positive,one_positive-two_positive)

ranks = (1,3,2,1)
recall = tuple(F(sum(rank<=k for rank in ranks),len(ranks)) for k in (1,2))
mrr = mean(F(1,rank) for rank in ranks)
assert recall == (F(1,2),F(3,4)) and mrr == F(17,24)
print('MM-E09', recall, mrr)


def pair_scores(truth, predictions):
    counts = tuple(sum(a==b for a,b in zip(t,p)) for t,p in zip(truth,predictions))
    return counts, F(sum(counts),2*len(truth)), F(counts.count(2),len(truth))


truth = (('是','否'),('红','蓝'),(2,3),('左','右'))
pred = (('是','否'),('红','红'),(2,3),('右','右'))
text_baseline = tuple((a,a) for a,_ in truth)
scores = pair_scores(truth,pred)
baseline = pair_scores(truth,text_baseline)
assert scores == ((2,1,2,1),F(3,4),F(1,2))
assert baseline == ((1,1,1,1),F(1,2),0)
print('MM-E10', scores, baseline)

train, test = ('A','A','B'), ('A','C','C')
overlap = F(sum(x in set(train) for x in test),len(test))
union = train + test
regrouped_train = tuple(x for x in union if x in {'A','B'})
regrouped_test = tuple(x for x in union if x == 'C')
assert overlap == F(1,3) and (len(regrouped_train),len(regrouped_test)) == (4,2)
assert not set(regrouped_train) & set(regrouped_test)
print('MM-E11', overlap, regrouped_train, regrouped_test)

complete, missing = F(36,40), F(24,40)
missing_rate = F(3,10)
mixed = complete*(1-missing_rate)+missing*missing_rate
assert (complete,missing,mixed) == (F(9,10),F(3,5),F(81,100))
print('MM-E12', complete,missing,mixed)
