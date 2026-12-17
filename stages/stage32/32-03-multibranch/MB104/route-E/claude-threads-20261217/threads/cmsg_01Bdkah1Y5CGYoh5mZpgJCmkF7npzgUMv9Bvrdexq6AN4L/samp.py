import numpy as np, sys, math, itertools
n=int(sys.argv[1]); fn=sys.argv[2]; NS=int(sys.argv[3]); seed=int(sys.argv[4])
rng=np.random.default_rng(seed)
profs=[(tuple(int(x) for x in l.split()[0].split(',')),float(l.split()[1])) for l in open(fn) if l.strip()]
def rand_type(d,B):
    # B random perms of cycle type 2^d on n points
    P=np.argsort(rng.random((B,n)),axis=1)
    s=np.tile(np.arange(n),(B,1))
    r=np.arange(B)
    for k in range(d):
        a=P[:,2*k]; b=P[:,2*k+1]; s[r,a]=b; s[r,b]=a
    return s
def ntr(s):  # number of 2-cycles if involution else -1
    r=np.arange(len(s))[:,None]
    inv=(s[r,s]==np.arange(n)).all(1)
    fp=(s==np.arange(n)).sum(1)
    return np.where(inv,(n-fp)//2,-1)
def transitive(g):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for p in g:
            y=p[x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==n
def imprimitive(g):
    for x in range(1,n):
        par=list(range(n))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        par[f(x)]=f(0); changed=True
        while changed:
            changed=False
            for p in g:
                for a in range(n):
                    b=f(a)
                    if b!=a:
                        ra,rb=f(p[a]),f(p[b])
                        if ra!=rb: par[ra]=rb; changed=True
        if len({f(a) for a in range(n)})>1: return True
    return False
def small_closure(g,cap):
    gs=[tuple(p) for p in g]; e=tuple(range(n)); S={e}; st=[e]
    while st:
        x=st.pop()
        for p in gs:
            y=tuple(p[i] for i in x)
            if y not in S:
                S.add(y); st.append(y)
                if len(S)>cap: return None
    return len(S)
cls={d:math.factorial(n)//(2**d*math.factorial(d)*math.factorial(n-2*d)) for d in range(n//2+1)}
for prof,hw in profs:
    last=max(range(6),key=lambda k:cls[prof[k]])
    order=[(last+1+k)%6 for k in range(6)]  # rotate so 'last' is last
    acc=0;imp=0;agl=0;tries=0
    while acc<NS:
        B=20000; tries+=B
        S=[rand_type(prof[k],B) for k in order[:-1]]
        prod=S[0].copy(); r=np.arange(B)[:,None]
        for s in S[1:]: prod=s[r,prod]   # apply prod then s
        lastp=np.argsort(prod,axis=1)
        ok=np.nonzero(ntr(lastp)==prof[order[-1]])[0]
        for i in ok:
            g=[S[k][i] for k in range(5)]+[lastp[i]]
            if not transitive(g): continue
            acc+=1
            if imprimitive(g): imp+=1
            elif n==9 and small_closure(g,432) is not None: agl+=1
            if acc>=NS: break
    print(','.join(map(str,prof)),hw,acc,imp,agl,flush=True)
