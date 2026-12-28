# Veech-orbit of one seed leg (no full enumeration).  Usage: python3 orbit_one.py p a1 ai am1 ami [nseeds]
# Reports orbit size and distribution over types; compare with the known type sizes (hz6.py).
import sys, random, time
from collections import Counter
sys.path.insert(0,__file__.rsplit('/',1)[0])
import veech
p=int(sys.argv[1]); n=p; m=(p-1)//2
arr=tuple(map(int,sys.argv[2:6])); nseeds=int(sys.argv[6]) if len(sys.argv)>6 else 3
def mul(a,b): return tuple(b[a[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def ntr(a): return sum(1 for i in range(n) if a[i]>i)
def isinv(a): return all(a[a[i]]==i for i in range(n))
def ginf(t):
    P=t[4]
    for k in (3,2,1,0): P=mul(P,t[k])
    return inv(P)
def canon(t):
    g0=t[2]; s0=g0.index(s0) if False else next(i for i in range(n) if g0[i]==i)
    lab={s0:0};order=[s0];q=0
    while q<len(order):
        x=order[q];q+=1
        for g in (t[2],t[0],t[1],t[3],t[4]):
            y=g[x]
            if y not in lab: lab[y]=len(order);order.append(y)
    if len(order)<n: return None
    return bytes(lab[g[order[i]]] for g in t for i in range(n))
def dec(b): return tuple(tuple(b[k*n:(k+1)*n]) for k in range(5))
def move(t,k,e):
    t=list(t);a,b=t[k],t[k+1]
    if e>0: t[k],t[k+1]=mul(mul(inv(a),b),a),a
    else:   t[k],t[k+1]=b,mul(mul(b,a),inv(b))
    return tuple(t)
def apply(t,w):
    for (k,e) in w: t=move(t,k,e)
    return t
def rinv(k):
    q=list(range(n));random.shuffle(q);a=list(range(n))
    for s in range(k): x,y=q[2*s],q[2*s+1];a[x]=y;a[y]=x
    return tuple(a)
def typ(t): return ''.join(map(str,(ntr(t[4]),ntr(t[3]),ntr(t[0]),ntr(t[1]))))
a1,ai,am1,ami=arr
def seed():
    while True:
        t=(rinv(am1),rinv(ami),rinv(m),rinv(ai),rinv(a1))
        gi=ginf(t)
        if isinv(gi) and ntr(gi)==m:
            c=canon(t)
            if c: return c
wr,wp,_=veech.build_words()
random.seed(int(time.time()))
seen_all=set()
for s in range(nseeds):
    sd=seed()
    if sd in seen_all: print('seed %d already in a previous orbit'%s); continue
    X={sd}; st=[sd]
    t0=time.time()
    while st:
        b=st.pop(); t=dec(b)
        for w in (wr,wp):
            u=canon(apply(t,w))
            if u not in X: X.add(u); st.append(u)
    tc=Counter(typ(dec(b)) for b in X)
    print('seed %d: orbit size %d  types %s  (%.0fs)'%(s,len(X),dict(sorted(tc.items())),time.time()-t0),flush=True)
    seen_all|=X
