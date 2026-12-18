import json


def exact(a,b):
    if type(a) is not type(b):
        return False
    if isinstance(a,dict):
        return a.keys() == b.keys() and all(exact(a[k],b[k]) for k in a)
    if isinstance(a,list):
        return len(a) == len(b) and all(exact(x,y) for x,y in zip(a,b))
    return a == b


wrong = caught = 0
for before,after in [(False,0),(0,False),(True,1),(1,True)]:
    original = {'items':[{'value':before}], 'label':'a'}
    actual = json.loads(json.dumps(original))
    alias = actual['items'][0]
    alias['value'] = after
    wrong += original == actual
    caught += not exact(original,actual)
    if not exact(original,dict(reversed(list(original.items())))):
        raise RuntimeError('Key order changed verdict')
print(json.dumps(dict(equal_but_wrong=wrong,reordered=True,correct_type_changes=caught)))
