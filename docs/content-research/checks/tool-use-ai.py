from fractions import Fraction as F
from itertools import product
from math import isclose, log


def validate_args(args):
    return set(args) == {'shelf'} and type(args['shelf']) is int and 1 <= args['shelf'] <= 3


def validate_result(result):
    return set(result) == {'count','unit'} and type(result['count']) is int and result['count'] >= 0 and result['unit'] == '件'


def gain(no_call, call_only, with_result):
    return min(no_call,call_only)-with_result


def check(label, actual, expected):
    if isinstance(actual, float):
        assert isclose(actual,expected,abs_tol=1e-9)
    else:
        assert actual == expected, (label,actual,expected)
    print(label,actual)


def main():
    scores = [(F('1.2'),F('0.6'),F('0.55')),(F('0.9'),F('1.0'),F('0.65'))]
    margins = [gain(*row) for row in scores]
    check('TU example', (margins,[x>=F('0.2') for x in margins]), ([F(1,20),F(1,4)],[False,True]))
    args = [{'shelf':2},{'shelf':'2'},{'shelf':True},{'shelf':2,'extra':0}]
    check('TU-E01', list(map(validate_args,args)), [True,False,False,False])
    returned = [{'count':5,'unit':'件'},{'count':-1,'unit':'件'},{'count':5,'unit':'箱'}]
    check('TU-E02', list(map(validate_result,returned)), [True,False,False])
    margin = gain(F(7,5),F(6,5),F(4,5))
    check('TU-E03', (margin,margin>=F(2,5),margin>=F(1,2)), (F(2,5),True,False))
    def weighted_loss(probabilities):
        return -sum(w*log(prob) for w,prob in zip([1,0.5],probabilities))
    margin = weighted_loss([0.5,0.25])-weighted_loss([0.75,0.5])
    check('TU-E04', margin, 0.752038698388137)
    messages = [{'error':'unknown'}, {'result':{'isError':True}}, {'result':{'isError':False}}]
    classes = ['protocol' if 'error' in response else ('execution' if response['result']['isError'] else 'ok') for response in messages]
    check('TU-E05', classes, ['protocol','execution','ok'])
    actual, erroneous = F(3*4,20),F(4,20)
    check('TU-E06', (actual,erroneous,actual-erroneous), (F(3,5),F(1,5),F(2,5)))
    elapsed = [14+(14+6)*i for i in range(3)]
    permitted = [t for t in elapsed if t<=50]
    check('TU-E07', (len(permitted),50-permitted[-1]), (2,16))
    ledger, memo, receipts = 10, {}, []
    for request_id, change in [('A',3),('A',3),('B',2),('A',3)]:
        if request_id not in memo:
            ledger += change
            memo[request_id] = (change,ledger)
        cached_change, receipt = memo[request_id]
        assert change==cached_change
        receipts.append(receipt)
    check('TU-E08', (ledger,receipts), (15,[13,13,15,13]))
    draws = list(product(range(5),repeat=2))
    success = F(sum(not (first==0 and second==0) for first,second in draws),len(draws))
    attempts = F(sum(1+int(first==0) for first,_ in draws),len(draws))
    check('TU-E09', (success,attempts), (F(24,25),F(6,5)))
    check('TU-E10', (F(24,30),F(20,30),F(17,20),F(17+2,30)), (F(4,5),F(2,3),F(17,20),F(19,30)))
    old, new = set(range(14)),set(range(12))|set(range(14,19))
    check('TU-E11', (len(new-old),len(old-new),F(len(new)-len(old),25)), (5,2,F(3,25)))
    records = [('A','V2','件'),('B','V1','件'),('C','V2','箱')]
    check('TU-E12', [i for i,version,unit in records if version=='V2' and unit=='件'], ['A'])


if __name__ == '__main__':
    main()
