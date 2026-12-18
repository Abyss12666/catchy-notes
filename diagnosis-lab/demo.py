from itertools import combinations
import json


def misses(codes, count):
    bad = 0
    total = 0
    for s in sorted(codes):
        for indices in combinations(range(len(s)), count):
            changed = ''.join(str(int(bit) ^ int(i in indices)) for i,bit in enumerate(s))
            bad += changed in codes
            total += 1
    return total-bad,total


states = {'000','001','010','011','100','111'}
if misses(states,1) != (6,18):
    raise RuntimeError('Baseline changed')
words = {s+s for s in states}
a,b = misses(words,1)
c,d = misses(words,2)
print(json.dumps(dict(single_detected=a,single_total=b,double_detected=c,double_total=d)))
