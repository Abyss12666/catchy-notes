import json
from itertools import permutations

def account(records, parents, root, finished):
    seen={}
    for row in records:
        uid,task,i,c,o,total,t=row
        if not (all(type(n) is int and n>=0 for n in [i,c,o,total,t]) and c<=i):
            return {'state':'invalid'}
        if uid in seen and seen[uid]!=row:
            return {'state':'conflict'}
        seen[uid]=row
    missing=late=reported=parts=reference=0
    for _,task,i,c,o,total,t in seen.values():
        visit=set()
        while task!=root and task in parents and task not in visit:
            visit.add(task)
            task=parents[task]
        missing+=int(task!=root)
        late+=int(t>finished)
        reported+=total
        parts+=i+o
        reference+=(i-c)*4+c+o*8
    return dict(count=len(seen),missing_owner=missing,late=late,reported=reported,parts=parts,
                delta=parts-reported,reference=reference,state='unknown' if missing or not seen else 'known')


records = [('x','initial',3,1,1,4,2), ('y','follow',10,2,3,6,12), ('y','follow',10,2,3,6,12)]
orders = sorted(set(permutations(records)))
for order in orders:
    r = account(order, {'follow':'initial'}, 'initial', 10)
    u = account(order, {}, 'initial', 10)
    cycle = account(order, {'follow':'other','other':'follow'}, 'initial', 10)
    if r['count'] != 2 or r['late'] != 1 or r['state'] != 'known' or r['reference'] != 75:
        raise RuntimeError('Unexpected accounting')
    if u['state'] != 'unknown' or cycle['state'] != 'unknown':
        raise RuntimeError('Lost provenance')
    for result in (r, u, cycle):
        if (result['reported'], result['parts'], result['delta']) != (10, 17, 7):
            raise RuntimeError('Lost accounting difference')
if account(records+[('y','follow',10,2,3,7,12)], {'follow':'initial'}, 'initial',10)['state'] != 'conflict':
    raise RuntimeError('Duplicate with conflicting fields')
if account([('x','initial',1,2,0,1,2)],{},'initial',10)['state'] != 'invalid':
    raise RuntimeError('Impossible cache count')
print(json.dumps(dict(reported=r['reported'],components=r['parts'],difference=r['delta'],
                      orders=len(orders),unlinked=u['state'])))
