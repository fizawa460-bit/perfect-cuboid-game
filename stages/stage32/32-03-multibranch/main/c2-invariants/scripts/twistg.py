# 一般の巡回型での一周ねじれの偶奇（点 0,1 は対合、ほかは任意の型）。種の組みひも軌道1つ。
import random, sys
def run(n, ctypes, seed=1, tries=300000):
    m=len(ctypes)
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
    def rperm(ct):
        p=list(range(n));random.shuffle(p);a=list(range(n));pos=0
        for l in ct:
            cyc=p[pos:pos+l];pos+=l
            for i in range(l): a[cyc[i]]=cyc[(i+1)%l]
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
        return [(i,1) for i in range(k-1,j,-1)]+[(j,1),(j,1)]+[(i,-1) for i in range(j+1,k)]
    random.seed(seed)
    want=tuple(sorted(ctypes[-1]))
    full=lambda ct: tuple(ct)+(1,)*(n-sum(ct))
    for _ in range(tries):
        gs=[rperm(full(ct)) for ct in ctypes[:-1]]
        pr=I
        for g in gs: pr=mul(pr,g)
        ginf=inv(pr)
        if ctype(ginf)==tuple(sorted(full(ctypes[-1]))) and transitive(gs+[ginf]): break
    else: return None
    seedt=canon(tuple(gs+[ginf]))
    pairs=[(j,k) for j in range(m) for k in range(j+1,m)]
    gens=[A(j,k) for (j,k) in pairs]
    X={seedt:0};L=[seedt];q=0
    while q<len(L):
        t=L[q];q+=1
        for w in gens:
            u=canon(word(t,w))
            if u not in X: X[u]=len(L);L.append(u)
    res={}
    for jk,w in zip(pairs,gens):
        p=[X[canon(word(t,w))] for t in L]
        seen=set();par=0
        for i in range(len(p)):
            if i in seen: continue
            mm=i;l=0
            while mm not in seen: seen.add(mm);mm=p[mm];l+=1
            par+=l-1
        res[jk]=par%2
    return len(L),res
if __name__=='__main__':
    n=int(sys.argv[1])
    cts=[tuple(int(c) for c in s.split('.')) if s!='e' else () for s in sys.argv[2].split('/')]
    r=run(n,cts)
    if r is None: print('no seed'); sys.exit()
    N,res=r
    print(n,sys.argv[2],'orbit',N,'odd',[jk for jk,v in res.items() if v])
