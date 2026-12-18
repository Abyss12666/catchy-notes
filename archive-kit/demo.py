import json
from itertools import permutations
from hashlib import sha256

def archive(files):
    roster={k:sha256(v).hexdigest() for k,v in files.items()}
    return roster,{roster[k]:v for k,v in files.items()}

def restore(roster,blobs):
    if not roster or any(h not in blobs or sha256(blobs[h]).hexdigest()!=h for h in roster.values()):
        return None
    return {k:blobs[h] for k,h in roster.items()}

files = {(1,'receipt'):b'first', (1,'only'):b'old', (1,'ref'):b'same',
         (2,'receipt'):b'second', (2,'copy'):b'same'}
orders = rejected = 0
for order in permutations(files):
    roster, bodies = archive({k:files[k] for k in order})
    if restore(roster, bodies) != files:
        raise RuntimeError('Restored data changed')
    orders += 1
    for key in bodies:
        for change in ('drop','replace'):
            sample = bodies.copy()
            if change == 'drop':
                del sample[key]
            else:
                sample[key] = b'wrong'
            rejected += restore(roster, sample) is None
short = roster.copy()
incomplete = bodies.copy()
del incomplete[short.pop((1, 'only'))]
partial = restore(short, incomplete)
if partial != {k:v for k,v in files.items() if k != (1, 'only')}:
    raise RuntimeError('Common-loss control changed')
print(json.dumps(dict(entries=len(roster), bodies=len(bodies), orders=orders,
                      rejected=rejected, common_loss='undetected')))
