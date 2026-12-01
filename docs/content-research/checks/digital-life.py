from fractions import Fraction as F
from statistics import mean


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def jaccard(a,b):
    return F(len(a & b),len(a | b))


def main():
    x, trajectory = F(5), []
    for d in [F(1,2), F(-1,2), F(0)]:
        x = F(3,4)*x + 1 + d
        trajectory.append(x)
    show('主例', (trajectory, x-4, all(2<=v<=6 for v in trajectory)), ([F(21,4),F(71,16),F(277,64)],F(21,64),True))
    grid = [F(1,5),F(3,5),F(4,5)]
    show('DI-E01', (sum(grid),[[i for i,v in enumerate(grid) if v>=tau] for tau in [F(1,2),F(4,5)]]), (F(8,5),[[1,2],[2]]))
    potential = sum(x*w for x,w in zip([0,F(1,2),1],[F(1,4),F(1,2),F(1,4)]))
    uncut = F(4,5)+F(1,2)*F(1,2)
    show('DI-E02', (potential,uncut,min(1,uncut)), (F(1,2),F(21,20),1))
    areas = [2,3,4,4]
    threshold = 5*F(4,5)
    show('DI-E03', next(i+2 for i,(a,b) in enumerate(zip(areas,areas[1:])) if min(a,b)>=threshold),4)
    show('DI-E04', (17-11,12-11,20-(17+12-11),F(17-12,20)), (6,1,2,F(1,4)))
    show('DI-E05', [abs(s-4)-abs(s+2-4) for s in [1,5]], [2,-2])
    deviations = [3,1,2,0]
    diffs = [a-b for a,b in zip(deviations,deviations[1:])]
    show('DI-E06', (diffs,sum(diffs)), ([2,-1,2],3))
    show('DI-E07', F(3,4)/(1-F(3,4)),3)
    show('DI-E08', 2*F(3,4)**4,F(81,128))
    y = [3,5,8]
    show('DI-E09',(mean(abs(v-4) for v in y),sum(not 2<=v<=6 for v in y)),(2,1))
    old,new = {0,1},{1,2}
    show('DI-E10',(jaccard(old,new),jaccard(old,{v-1 for v in new})),(F(1,3),1))
    scores = [F(2,3),F(2,3)]
    show('DI-E11',(max(scores)>=F(1,2),scores.count(max(scores))==1),(True,False))
    print('DI-E12: 人工检查配对扰动、消融和时窗')


if __name__ == '__main__':
    main()
