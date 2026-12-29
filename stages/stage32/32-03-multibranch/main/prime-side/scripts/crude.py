import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# crude bound check: N_pc(T) > sum over prime-order gamma in A_T, placements, of min_j prod_{i!=j}|C_i| / p!
import sys, itertools
from math import factorial, lgamma, log, exp
from fractions import Fraction
from collections import Counter
from octa import group, CYC, order, orbits
from tgen import GJ, act, CONJ
def csize_log(lam):
    n=sum(lam); c=Counter(lam); s=lgamma(n+1)
    for a,mm in c.items(): s-= mm*log(a)+lgamma(mm+1)
    return s
def tk(p,k): return (2,)*k+(1,)*(p-2*k)
def ind(l): return sum(l)-len(l)
def quot_data(p,T,pm):
    o=order(pm); fx=[k for k in range(6) if pm[k]==k]
    if any(T[pm[k]]!=T[k] for k in range(6)): return []
    big=[ob for ob in orbits(pm) if len(ob)>1]
    base=[tk(p,T[ob[0]]) for ob in big]
    out=[]
    if o==2 and len(fx)==2:
        opts=[]
        for j in fx:
            k=T[j]; lst=[]
            for s in range(3):
                for d in range(3-s):
                    if s>p-2*k or d>k or (p-2*k-s)%2 or (k-d)%2: continue
                    lst.append((s+d,(1,)*s+(2,)*d+(2,)*((p-2*k-s)//2)+(4,)*((k-d)//2)))
            opts.append(lst)
        for f1,a in opts[0]:
            for f2,b in opts[1]:
                if f1+f2==2: out.append(base+[a,b])
    elif o==2:
        f=(2,)*((p-1)//2)+(1,); out.append(base+[f,f])
    elif o==3 and p%3==1:
        f=(3,)*((p-1)//3)+(1,); out.append(base+[f,f])
    return [D for D in out if sum(ind(x) for x in D)==2*p-2]
def bound_log(p,D):
    D=[x for x in D if x!=(1,)*p]
    ls=[csize_log(x) for x in D]
    return sum(ls)-max(ls)-lgamma(p+1)
def types(p):
    m=(p-1)//2; seen=set(); out=[]
    from tgen import canon
    for T in itertools.product(range(m+1),repeat=6):
        if sum(T)!=4*m: continue
        if T.count(m)<2: continue
        c=canon(T)
        if c in seen: continue
        seen.add(c); out.append(c)
    return out
p=int(sys.argv[1]); m=(p-1)//2
worst=None; fails=[]
for T in types(p):
    if sorted(T)==[0,0,m,m,m,m]: continue
    full=[b for b in range(6) if T[b]==m]
    npc=max(GJ(p,T,u,v) for u,v in itertools.combinations(full,2))
    tot=0.0
    for pm in CYC:
        for D in quot_data(p,T,pm): tot+=exp(bound_log(p,D))
    r=log(npc)-log(tot) if tot>0 else float('inf')
    if worst is None or r<worst[0]: worst=(r,T)
    if r<=0: fails.append((T,npc,tot))
print(p,'worst log-ratio',worst,'fails',len(fails), fails[:5])
