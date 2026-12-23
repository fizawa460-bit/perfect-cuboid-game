# export aggregated terms to a text format for the C prover
import pickle, sys
from fractions import Fraction as Fr
from math import lcm
T,dom,walls=pickle.load(open(sys.argv[1],'rb'))
import os
if os.environ.get('MERGE'):
    from collections import OrderedDict
    def _key(t):
        cnt=t['cnt']
        if cnt is None: k2=None
        elif cnt=='2D': k2=('2D',repr(t.get('raw',{}).get('cons')) ,id(t))
        else: k2=(tuple(sorted(map(repr,cnt[0]))),tuple(sorted(map(repr,cnt[1]))))
        return (tuple(sorted(map(repr,t['conds']))),k2)
    M=OrderedDict()
    for t in T:
        k=_key(t)
        if k in M: M[k]=dict(M[k],mu=M[k]['mu']+t['mu'])
        else: M[k]=dict(t)
    T=[t for t in M.values() if t['mu']!=0]
NV=len(dom[0][0])
def form(g):  # g tuple of Fractions length NV+1 -> (den, ints)
    d=1
    for x in g: d=lcm(d,Fr(x).denominator)
    return d,[int(Fr(x)*d) for x in g]
out=[]
out.append(f"NV {NV}")
# domain constraints a.x<=b
out.append(f"DOM {len(dom)}")
for a,b in dom: 
    d,ints=form(tuple(a)+(b,)); out.append(" ".join(map(str,[d]+ints)))
out.append(f"WALLS {len(walls)}")
for h in walls:
    d,ints=form(h); out.append(" ".join(map(str,[d]+ints)))
out.append(f"TERMS {len(T)}")
for t in T:
    cnt=t['cnt']
    typ=0 if cnt is None else (2 if cnt=='2D' else 1)
    assert abs(int(t["mu"]))<2**60, "mu overflow"
    out.append(f"T {int(t['mu'])} {typ} {len(t['conds'])}")
    for g in t['conds']:
        d,ints=form(g); out.append(" ".join(map(str,[d]+ints)))
    if typ==1:
        L,U=cnt
        def enc(b):
            if isinstance(b,tuple) and len(b)==3 and b[0] in ('fl','cl'):
                d,ints=form(b[1]); fr=Fr(b[2]); return f"{1 if b[0]=='fl' else 2} {fr.numerator} {fr.denominator} "+" ".join(map(str,[d]+ints))
            d,ints=form(b); return "0 0 1 "+" ".join(map(str,[d]+ints))
        out.append(f"L {len(L)}"); out+= [enc(b) for b in L]
        out.append(f"U {len(U)}"); out+= [enc(b) for b in U]
open(sys.argv[2],'w').write("\n".join(out)+"\n")
print("exported",len(T))
