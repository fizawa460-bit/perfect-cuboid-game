import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves
from octa import group
from symclass import gname
from tgen import types
from h1cyc import isprime
def C(p,k): return tuple(sorted([2]*k+[1]*(p-2*k),reverse=True))
def A(p,k): return tuple(sorted([4]*(k//2)+[2]*((p-1-2*k)//2)+[1],reverse=True))
for p in range(11,int(sys.argv[1])+1):
    if not isprime(p): continue
    bad=0;n=0
    for T in types(p):
        AT=frozenset(g for g in group if preserves(g,T)); nm=gname(AT)
        if nm not in ('C2v','C2e','C3','C4'): continue
        sig=AT if nm!='C4' else [S for S in ALLSUB if S<AT and len(S)==2][0]
        sg=[g for g in sig if g!=tuple(range(6))][0]
        D=placements(p,T,sig)
        if not D: continue
        n+=1
        # orbits of sigma on the 6 vertices
        orb=[];seen=set()
        for i in range(6):
            if i in seen: continue
            o={i}; j=sg[i]
            while j not in o: o.add(j); j=sg[j]
            seen|=o; orb.append(sorted(o))
        fixedv=[o[0] for o in orb if len(o)==1]; free=[o for o in orb if len(o)>1]
        exp=[]
        if len(sig)==2 and fixedv:     # C2v type: fixed vertices give A_k (k even) or full
            for v in fixedv: exp.append(A(p,T[v]))
        elif len(sig)==2:              # C2e: two full points
            exp+= [C(p,(p-1)//2)]*2
        else:                          # C3: two D points
            exp+= [tuple([3]*((p-1)//3)+[1])]*2
        for o in free:
            if T[o[0]]>0: exp.append(C(p,T[o[0]]))
        got=sorted(tuple(sorted(x,reverse=True)) for x in D[0])
        if len(D)!=1 or got!=sorted(exp): bad+=1; print('shape',p,T,nm,D,exp)
    print(p,'cyclic H=1 with Fix(sigma)',n,'shape mismatches',bad,flush=True)
