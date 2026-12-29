# parity of the full twists A_jk acting on the Hurwitz set of a 6-point layer (types k_j double points), small n.
import random, sys, itertools
from collections import Counter
def run(n, types, seed=1, tries=200000):
    def mul(a,b): return tuple(b[a[i]] for i in range(n))
    def inv(a):
        r=[0]*n
        for i,x in enumerate(a): r[x]=i
        return tuple(r)
    I=tuple(range(n))
    def ctype(a):
        seen=set();c=[]
        for i in range(n):
            if i in seen: continue
            j=i;l=0
            while j not in seen: seen.add(j);j=a[j];l+=1
            c.append(l)
        return tuple(sorted(c))
    def rinv(k):
        p=list(range(n));random.shuffle(p);a=list(range(n))
        for t in range(k): x,y=p[2*t],p[2*t+1];a[x]=y;a[y]=x
        return tuple(a)
    def transitive(gs):
        s={0};st=[0]
        while st:
            x=st.pop()
            for g in gs:
                y=g[x]
                if y not in s: s.add(y);st.append(y)
        return len(s)==n
    def canon(t):
        best=None
        for s0 in range(n):
            lab={s0:0};order=[s0];q=0
            while q<len(order):
                x=order[q];q+=1
                for g in t:
                    y=g[x]
                    if y not in lab: lab[y]=len(order);order.append(y)
            c=tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in t)
            if best is None or c<best: best=c
        return best
    def bmove(t,j,sgn):
        t=list(t);a,b=t[j],t[j+1]
        if sgn>0: t[j],t[j+1]=b,mul(mul(inv(b),a),b)
        else: t[j],t[j+1]=mul(mul(a,b),inv(a)),a
        return tuple(t)
    def word(t,w):
        for (j,s) in w: t=bmove(t,j,s)
        return t
    def A(j,k):
        pre=[(i,1) for i in range(k-1,j,-1)]
        post=[(i,-1) for i in range(j+1,k)]
        return pre+[(j,1),(j,1)]+post
    random.seed(seed)
    want=tuple(sorted([2]*types[5]+[1]*(n-2*types[5])))
    for _ in range(tries):
        gs=[rinv(k) for k in types[:5]]
        pr=I
        for g in gs: pr=mul(pr,g)
        ginf=inv(pr)
        if ctype(ginf)==want and transitive(gs+[ginf]): break
    else: return None
    seedt=canon(tuple(gs+[ginf]))
    gens=[A(j,k) for j in range(6) for k in range(j+1,6)]
    X={seedt:0};L=[seedt];q=0
    while q<len(L):
        t=L[q];q+=1
        for w in gens:
            u=canon(word(t,w))
            if u not in X: X[u]=len(L);L.append(u)
    res={}
    for (j,k),w in zip([(j,k) for j in range(6) for k in range(j+1,6)],gens):
        p=[X[canon(word(t,w))] for t in L]
        seen=set();par=0
        for i in range(len(p)):
            if i in seen: continue
            m=i;l=0
            while m not in seen: seen.add(m);m=p[m];l+=1
            par+=l-1
        res[(j,k)]=par%2
    return len(L),res
if __name__=='__main__':
    n=int(sys.argv[1])
    for spec in sys.argv[2:]:
        t=tuple(int(c) for c in spec)
        r=run(n,t)
        if r is None: print(spec,'no seed'); continue
        N,res=r
        odd=[jk for jk,v in res.items() if v]
        print(n,spec,'orbit',N,'odd twists',odd)
