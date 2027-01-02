# Hurwitz counts per ORDERED type tuple, degree m, 6 branch points, all crit simple (cycle types with parts<=2), total index 2m-2
import itertools, pickle, sys, time
from collections import Counter
def hurwitz(m):
    n=m
    P=list(itertools.permutations(range(n)))
    def mul(a,b): return tuple(a[b[i]] for i in range(n))
    def inv(a):
        r=[0]*n
        for i in range(n): r[a[i]]=i
        return tuple(r)
    def ctype(p):
        seen=set();t=[]
        for i in range(n):
            if i in seen: continue
            j=i;l=0
            while j not in seen: seen.add(j);j=p[j];l+=1
            t.append(l)
        return tuple(sorted(t,reverse=True))
    ID=tuple(range(n)); cls={}
    for p in P:
        c=ctype(p)
        if all(x<=2 for x in c): cls.setdefault(c,[]).append(p)
    ind={c:sum(x-1 for x in c) for c in cls}
    def transitive(gs):
        reach={0};ch=True
        while ch:
            ch=False
            for g in gs:
                for x in list(reach):
                    if g[x] not in reach: reach.add(g[x]);ch=True
        return len(reach)==n
    import math
    out={}
    types=list(cls)
    for tt in itertools.product(types,repeat=6):
        if sum(ind[t] for t in tt)!=2*m-2: continue
        c=0
        for gs5 in itertools.product(*[cls[t] for t in tt[:5]]):
            pr=ID
            for g in gs5: pr=mul(pr,g)
            last=inv(pr)
            if ctype(last)!=tt[5]: continue
            gs=gs5+(last,)
            if transitive(gs):
                if m<=4: c+=sum(1 for h in P if all(mul(h,g)==mul(g,h) for g in gs))
                else: c+=1
        if c:
            assert c%math.factorial(n)==0
            out[tt]=c//math.factorial(n)
    return out,ind
if __name__=='__main__':
    res={}
    for m in (3,4,5):
        t0=time.time(); out,ind=hurwitz(m); res[m]=out
        print(m,len(out),sum(out.values()),round(time.time()-t0,1),flush=True)
    pickle.dump(res,open('hur.pkl','wb'))
