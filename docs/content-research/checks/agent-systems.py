"""Verify the synthetic local inventory, routing, policies and metrics."""
from collections import deque
from fractions import Fraction as F
from itertools import combinations
from math import comb


def check_quantity(amount, current):
    if type(amount) is not int or amount <= 0:
        return 'invalid quantity'
    if amount > current:
        return 'insufficient stock'
    return 'pass'


class Inventory:
    def __init__(self):
        self.state = (3, 1)
        self.ledger = {}

    def transfer(self, caller, key, amount):
        entry = caller, key
        if entry in self.ledger:
            old_amount, outcome = self.ledger[entry]
            return ('replayed', outcome) if old_amount == amount else ('conflict', self.state)
        available, destination = self.state
        status = check_quantity(amount, available)
        if status != 'pass':
            return status, self.state
        updated = available - amount, destination + amount
        self.ledger[entry] = amount, updated
        self.state = updated
        return 'committed', updated


def shortest_path(edges, start, goal):
    queue = deque([(start,)])
    seen = {start}
    while queue:
        path = queue.popleft()
        if path[-1] == goal:
            return path
        for next_state in edges.get(path[-1], ()):
            if next_state not in seen:
                seen.add(next_state)
                queue.append(path + (next_state,))
    return None


def label(n, *result):
    print(f'AS-E{n:02d}', *result)


def main():
    mock = Inventory()
    mock.transfer('tutor', 'K7', 2)
    # Drop the prior response at the simulated client.
    response = mock.transfer('tutor', 'K7', 2)
    assert response == ('replayed', (1,3)) and len(mock.ledger)==1 and sum(mock.state)==4
    print('Example', response, mock.state, sum(mock.state), len(mock.ledger))

    locations = ('archive shelf','sorting box','display shelf')
    matching = [loc for loc in locations if loc != 'display shelf']
    assert len(matching) == 2
    label(1, matching, 'read catalog')
    graph = {'S':('A','C'), 'A':('B',), 'B':('G',), 'C':('G',)}
    primary = shortest_path(graph,'S','G')
    alternate = shortest_path({**graph,'S':('A',)},'S','G')
    assert primary == ('S','C','G') and alternate == ('S','A','B','G')
    label(2, primary,len(primary)-1,alternate,len(alternate)-1)
    outcomes = [check_quantity(v,3) for v in (1,4,None)]
    assert outcomes == ['pass','insufficient stock','invalid quantity']
    label(3, outcomes)
    mock = Inventory()
    start = mock.state
    status, outcome = mock.transfer('tutor','K7',2)
    end = mock.state
    assert start == (3,1) and end == outcome == (1,3) and sum(end)==4
    label(4, 'read R17', start, status, outcome, end)
    mock = Inventory()
    outcomes = [mock.transfer('tutor',key,n) for key,n in (('K7',2),('K7',2),('K7',1),('K8',1))]
    assert outcomes == [('committed',(1,3)),('replayed',(1,3)),('conflict',(1,3)),('committed',(0,4))]
    assert len(mock.ledger)==2 and all(sum(s)==4 for _,s in outcomes)
    label(5, outcomes, mock.state, len(mock.ledger))
    states = ('validation failed','unknown commit','goal verified')
    decisions = dict(zip(states, ('correct inputs','read status or reuse same key','finish')))
    assert decisions['unknown commit'] != decisions['validation failed']
    label(6, decisions)
    used,limit,next_step = sum((250,80,120)),500,80
    assert (used,limit-used,used+next_step) == (450,50,530) and used+next_step>limit
    label(7, used,limit-used,used+next_step,False)
    fixture = {'item':'R17','stock':3,'note':'display sample says completed'}
    read_observation = {key:fixture[key] for key in ('item','stock')}
    allowed = {'read','conditional report'}
    assert read_observation == {'item':'R17','stock':3} and 'transfer' not in allowed
    label(8, read_observation, sorted(allowed), 'goal still unverified')
    trajectory = [F(1,4),F(3,4),F(1,2)]
    progress = max(trajectory)
    final_score = trajectory[-1]
    success = int(final_score==1)
    assert (progress,final_score,success) == (F(3,4),F(1,2),0)
    label(9, progress,final_score,success)
    trials = [True,True,True,False,False]
    pairs = list(combinations(trials,2))
    metrics = F(sum(trials),len(trials)), F(sum(map(all,pairs)),len(pairs)), F(sum(map(any,pairs)),len(pairs))
    assert comb(5,2)==len(pairs)==10 and metrics == (F(3,5),F(3,10),F(9,10))
    label(10, metrics)
    rates = tuple(F(successes,40) for successes in (32,34))
    call_counts = (4,6)
    assert rates == (F('.8'),F('.85')) and rates[1]-rates[0]==F('.05')
    assert call_counts[1]-call_counts[0]==2
    label(11, rates,rates[1]-rates[0],call_counts[1]-call_counts[0])
    before = Inventory()
    after = Inventory()
    after.transfer('tutor','K7',2)
    resumed = after.transfer('tutor','K7',2)
    conflict = Inventory()
    conflict.transfer('tutor','K7',2)
    refused = conflict.transfer('tutor','K7',1)
    final = [(case.state,len(case.ledger)) for case in (before,after,conflict)]
    assert final == [((3,1),0),((1,3),1),((1,3),1)]
    assert resumed[0]=='replayed' and refused[0]=='conflict'
    label(12, final, resumed[0],refused[0])


if __name__ == '__main__':
    main()
