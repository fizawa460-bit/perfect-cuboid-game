"""VERIFY-V2: independent check of TEST-T3 Prop.1 for two cyclic subgroups in S_N (N=6,7):
'every G containing a conjugate of <a> and of <b> is transitive'  <=>  'no common s in [1,N-1] of orbit-size subset sums'.
Left side checked directly: exists y with <a, b^y> intransitive (then that group is a counterexample; conversely any
intransitive G containing a^x, b^z contains <a^x,b^z>, and conjugating by x^-1 gives <a, b^y> intransitive)."""
import itertools
def ctype(p):
    n=len(p); seen=[0]*n; t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=p[j];l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
def ss(t):
    s={0}
    for d in t: s|={v+d for v in list(s)}
    return s
def transitive(gens,n):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gens:
            if g[x] not in seen: seen.add(g[x]); st.append(g[x])
    return len(seen)==n
for N in (6,7):
    perms=list(itertools.permutations(range(N)))
    rep={}
    for p in perms: rep.setdefault(ctype(p),p)
    types=sorted(rep)
    mism=0; pairs=0
    for t1,t2 in itertools.combinations_with_replacement(types,2):
        pairs+=1
        a=rep[t1]; b=rep[t2]
        crit = not ((ss(t1)&ss(t2))-{0,N})
        direct = True
        for y in perms:
            yinv=[0]*N
            for i,v in enumerate(y): yinv[v]=i
            by=tuple(y[b[yinv[i]]] for i in range(N))
            if not transitive([a,by],N): direct=False; break
        if crit!=direct: mism+=1
    print('N=%d pairs=%d mismatches=%d'%(N,pairs,mism))
