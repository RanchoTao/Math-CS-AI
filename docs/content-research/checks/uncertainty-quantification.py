"""Reproduce the uncertainty quantification page's synthetic examples."""
from fractions import Fraction as F
from math import ceil, exp, inf, isclose, log


def mixture(weights, means, variances):
    mean = sum(w*m for w, m in zip(weights, means))
    within = sum(w*v for w, v in zip(weights, variances))
    between = sum(w*(m-mean)**2 for w, m in zip(weights, means))
    second_moment = sum(w*(v+m*m) for w, m, v in zip(weights, means, variances))
    assert second_moment-mean**2 == within+between
    return mean, within, between, within+between


def average(xs):
    return sum(xs, F(0))/len(xs)


def softmax(logits, temperature):
    scaled = [z/temperature for z in logits]
    peak = max(scaled)
    weights = [exp(z-peak) for z in scaled]
    total = sum(weights)
    return tuple(w/total for w in weights)


def cutoff(scores, alpha):
    rank = ceil((len(scores)+1)*(1-alpha))
    return rank, sorted(scores)[rank-1] if rank <= len(scores) else inf


def interval(prediction, threshold, scale=1):
    if scale <= 0:
        raise ValueError('Positive scale required')
    radius = threshold*scale
    return prediction-radius, prediction+radius


def label(number, *details):
    print(f'UQ-E{number:02d}', *details)


def main():
    alpha = F(1, 4)
    example = [F(x) for x in ('4','0.5','2','0.25','1.5','3','1')]
    rank, q = cutoff(example, alpha)
    assert (rank, q, interval(10, q)) == (6, 3, (7, 13))
    ordered_scores = example + [F(5)]
    covered = [s <= cutoff(ordered_scores[:i]+ordered_scores[i+1:], alpha)[1]
               for i, s in enumerate(ordered_scores)]
    assert average(covered) == F(3, 4)
    print('Example', rank, q, interval(10, q), 2*q, average(covered))

    stats = mixture([F(1,2)]*2, [2,6], [1,3])
    assert stats == (4,2,4,6)
    label(1, *stats)
    stats = mixture([F(1,4),F(3,4)], [0,4], [1,9])
    assert stats == (3,7,3,10)
    label(2, *stats)

    confidence = [F(s) for s in ('.8','.7','.6','.9')]
    correct = [1,0,1,1]
    bins = ([], [])
    for p, a in zip(confidence, correct):
        bins[p >= F(3,4)].append((p,a))
    summaries = [(len(b), average([p for p, _ in b]), average([a for _, a in b])) for b in bins if b]
    assert summaries == [(2,F('.65'),F('.5')),(2,F('.85'),F(1))]
    ece = sum(F(size,len(correct))*abs(p-a) for size,p,a in summaries)
    assert ece == F('.15') and average(confidence) == average(correct) == F(3,4)
    label(3, summaries, ece, average(confidence)-average(correct))

    pred, truth = (F('.8'),F('.4')), (1,0)
    true_probs = [p if y else 1-p for p,y in zip(pred,truth)]
    nll = -sum(log(p) for p in true_probs)/len(truth)
    bs = average([(p-y)**2 for p,y in zip(pred,truth)])
    assert true_probs == [F('.8'),F('.6')] and round(nll,6) == .366985 and bs == F('.1')
    label(4, true_probs, nll, bs, 2*bs)

    probabilities = [softmax((log(9),0), t) for t in (1,2)]
    assert all(isclose(p[0],v) and p[0] > p[1] for p,v in zip(probabilities,(.9,.75)))
    label(5, probabilities)
    y = [0,0,0,1]
    losses = [-sum(log(p[label_index]) for label_index in y)/len(y) for p in probabilities]
    accuracy = [average([max(range(len(p)),key=p.__getitem__) == target for target in y])
                for p in probabilities]
    assert [round(val,6) for val in losses] == [.654667,.562335] and accuracy == [F(3,4)]*2
    label(6, losses, accuracy, 'T=2')

    scores = [F(s) for s in ('.1','.4','.2','.7','.3')]
    rank, q = cutoff(scores, F(1,3))
    values = interval(2,q)
    assert (rank,q,values) == (4,F('.4'),(F('1.6'),F('2.4')))
    label(7, rank,q,values)
    high = cutoff((1,1,4),F(1,10))
    tied = cutoff((1,1,4),F(1,2))
    assert high == (4,inf) and tied == (2,1) and [v <= tied[1] for v in (1,1,4)] == [True,True,False]
    label(8, high,tied)
    groups = [(7,8),(1,2)]
    overall = F(sum(v for v,_ in groups),sum(n for _,n in groups))
    group_rates = [F(v,n) for v,n in groups]
    assert overall == F('.8') and group_rates == [F(7,8),F(1,2)]
    label(9, overall,group_rates)

    ranges = [interval(10,F(1,2),u) for u in (2,8)]
    widths = [upper-lower for lower,upper in ranges]
    assert ranges == [(9,11),(6,14)] and widths == [2,8]
    label(10, ranges,widths)
    confidence = [F(s) for s in ('.9','.8','.7','.6')]
    correct = [1,0,1,0]
    retained = [a for p,a in zip(confidence,correct) if p >= F('.75')]
    metrics = F(len(retained),len(correct)),1-average(retained),1-average(correct)
    assert metrics == (F(1,2),)*3
    label(11, *metrics)
    rates = [F(covered,total) for covered,total in ((18,20),(14,20))]
    widths = [F(total,20) for total in (40,50)]
    gaps = rates[1]-rates[0],widths[1]-widths[0]
    assert rates == [F('.9'),F('.7')] and widths == [2,F('2.5')]
    assert gaps == (F('-.2'),F('.5'))
    label(12, rates,widths,gaps)


if __name__ == '__main__':
    main()
