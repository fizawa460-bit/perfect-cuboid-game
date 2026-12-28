# Enumerate legs (Nielsen classes) with a_0=a_inf=(p-1)/2 for all arrangements of (a_{-1},a_{-i},a_i,a_1),
# and act on them by the Veech group words r, P (from veech.py).  Usage: python3 legs.py p
import sys, random, pickle, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict
sys.path.insert(0,__file__.rsplit('/',1)[0])
import veech
p=int(sys.argv[1]); n=p; m=(p-1)//2
def mul(a,b): return tuple(b[a[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
I=tuple(range(n))
def ntr(a): return sum(1 for i in range(n) if a[i]>i)
def isinv(a): return all(a[a[i]]==i for i in range(n))
def cyc(a):
    seen=set();c=[]
    for i in range(n):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=a[j];l+=1
        c.append(l)
    return tuple(sorted(c))
def ginf(t):
    P=t[4]
    for k in (3,2,1,0): P=mul(P,t[k])
    return inv(P)
def canon(t):
    g0=t[2]
    s0=next(i for i in range(n) if g0[i]==i)
    lab={s0:0};order=[s0];q=0
    while q<len(order):
        x=order[q];q+=1
        for g in (t[2],t[0],t[1],t[3],t[4]):
            y=g[x]
            if y not in lab: lab[y]=len(order);order.append(y)
    if len(order)<n: return None
    return tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in t)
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
# pure braid generators A_{jk}
def A(j,k):
    pre=[(i,1) for i in range(k-1,j,-1)]
    post=[(i,-1) for i in range(j+1,k)]
    return pre+[(j,1),(j,1)]+post
PG=[A(j,k) for j in range(5) for k in range(j+1,5)]
def typ(t): return (ntr(t[4]),ntr(t[3]),ntr(t[0]),ntr(t[1]))   # (a_1,a_i,a_-1,a_-i)
def valid(t):
    return all(isinv(g) for g in t) and ntr(t[2])==m and isinv(ginf(t)) and ntr(ginf(t))==m
def seed(arr,tries=2000000):
    a1,ai,am1,ami=arr
    for _ in range(tries):
        t=(rinv(am1),rinv(ami),rinv(m),rinv(ai),None)
        # choose g_1 random
        t=t[:4]+(rinv(a1),)
        if valid(t):
            c=canon(t)
            if c: return c
    return None
arrs=[a for a in itertools.product(range(m+1),repeat=4) if sum(a)==p-1]
S={}; L=[]; arrof=[]
random.seed(12345)
info={}
for arr in arrs:
    sd=seed(arr)
    if sd is None: info[arr]=0; continue
    st=[sd]; start=len(L)
    if sd in S: continue
    S[sd]=len(L); L.append(sd); arrof.append(arr)
    q=start
    while q<len(L):
        t=L[q];q+=1
        for w in PG:
            u=canon(apply(t,w))
            assert typ(u)==arr
            if u not in S: S[u]=len(L);L.append(u);arrof.append(arr)
    info[arr]=len(L)-start
    # connectivity check: extra random seeds must be in the orbit
    extra=0
    for _ in range(30):
        s2=seed(arr,200000)
        if s2 is not None and s2 not in S: extra+=1
    if extra: print('WARNING arrangement',arr,'has >1 pure-braid orbit (extra seeds outside):',extra)
print('p=%d total legs %d'%(p,len(L)))
for arr in arrs: print(' type a(1,i,-1,-i)=%s : %d'%(''.join(map(str,arr)),info[arr]))
wr,wp,arcs=veech.build_words(); wq,arcsq=veech.build_Q()
def winv(w): return [(k,-e) for (k,e) in reversed(w)]
def perm_of(w): return [S[canon(apply(t,w))] for t in L]
R=perm_of(wr); P=perm_of(wp); Qp=perm_of(wr+winv(wp)); Qg=perm_of(wq)
loops={nm:veech.loop_word(veech.around_arc(a)) for nm,a in [('C1',arcs[0]),('C2',arcs[1]),('Da',arcsq[0]),('Db',arcsq[1])]}
pickle.dump(dict(L=L,arrof=arrof,R=R,P=P,Q=Qp,Qgeom=Qg,loops=loops,wr=wr,wp=wp,wq=wq),open('/home/user/legs_%d.pkl'%p,'wb'))
print('saved')
