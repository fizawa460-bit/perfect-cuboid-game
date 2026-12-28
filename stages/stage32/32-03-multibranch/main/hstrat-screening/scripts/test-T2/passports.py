# split Fix(S) by the passport of the descended cover h (Galois-invariant data: where the fixed points of S-hat lie)
import sys, itertools
from math import factorial
import stratfix as sf
def fix_by_passport(p,S,kmap):
    orbs=sf.orbifold(S); choices=[]
    for (k,isB,n,orb) in orbs:
        choices.append(sf.cyc_types(p,n,isB,kmap[k] if isB else 0))
    res={}
    for combo in itertools.product(*choices):
        ts=tuple(sorted([t for t in combo if t!=(1,)*p]))
        if len(ts)<2: continue
        v=sf.Ttr(ts)/factorial(p)
        if v: res[tuple((n,isB,c) for (k,isB,n,o),c in zip(orbs,combo))]=v
    return res
p=int(sys.argv[1]); kv=tuple(int(c) for c in sys.argv[2]); maxS=int(sys.argv[3]) if len(sys.argv)>3 else 99
kmap=dict(zip(sf.Bkeys,kv))
for S in sf.subgroups:
    if len(S)==1 or not sf.preserves(S,kmap): continue
    if len(sf.orbifold(S))>maxS: continue
    r=fix_by_passport(p,S,kmap)
    if r:
        print(sf.name(S),"Fix=",sum(r.values()))
        for kk,v in r.items():
            print("    ",[ (n,'B' if b else 'c',c) for n,b,c in kk if c!=(1,)*p and n>1]," ->",v)
