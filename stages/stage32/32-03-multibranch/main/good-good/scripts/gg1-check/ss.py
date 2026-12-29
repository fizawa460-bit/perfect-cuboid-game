# Exact group order (deterministic Schreier-Sims) for permutation groups; perms as tuples.
def mul(a,b): return tuple(b[x] for x in a)   # a then b
def inv(a):
    c=[0]*len(a)
    for i,x in enumerate(a): c[x]=i
    return tuple(c)
def schreier_sims(gens,n):
    idp=tuple(range(n)); gens=[g for g in gens if g!=idp]
    base=[]; S=[]  # S[i]: strong gens for level i
    def orbit_trans(i):
        b=base[i]; T={b:idp}; q=[b]
        for x in q:
            for s in S[i]:
                y=s[x]
                if y not in T: T[y]=mul(T[x],s); q.append(y)
        return T
    def strip(g):
        for i in range(len(base)):
            b=g[base[i]]
            if b not in Ts[i]: return g,i
            g=mul(g,inv(Ts[i][b]))
        return g,len(base)
    Ts=[]
    def add_level(g):
        for x in range(n):
            if g[x]!=x: base.append(x); S.append([]); Ts.append(None); return
    for g in gens:
        if not base: add_level(g)
    if not base: return 1,[],[]
    S[0]=list(gens); Ts[0]=orbit_trans(0)
    i=len(base)-1
    # standard incremental: process levels from top down
    def rebuild(j): Ts[j]=orbit_trans(j)
    j=0
    # iterative Schreier-Sims
    def check(j):
        # returns (h,level) of a non-sifting Schreier generator at level j or None
        T=Ts[j]
        for x,u in list(T.items()):
            for s in S[j]:
                us=mul(u,s); w=mul(us,inv(T[us[base[j]]]))
                if w==idp: continue
                h,l=strip_from(w,j+1)
                if h!=idp or l<len(base): 
                    if h!=idp: return h,l
        return None
    def strip_from(g,start):
        for i in range(start,len(base)):
            b=g[base[i]]
            if b not in Ts[i]: return g,i
            g=mul(g,inv(Ts[i][b]))
        return g,len(base)
    j=len(base)-1
    while j>=0:
        r=check(j)
        if r is None: j-=1; continue
        h,l=r
        if l==len(base):
            add_level(h)
        for m in range(j+1,l+1):
            S[m].append(h); Ts[m]=orbit_trans(m)
        j=l
    order=1
    for T in Ts: order*=len(T)
    return order,base,S
if __name__=='__main__':
    import itertools
    n=8; c=(1,2,3,4,5,6,7,0); t=(1,0)+tuple(range(2,8))
    print(schreier_sims([c,t],8)[0])  # 40320
    print(schreier_sims([(1,2,0,3,4),(0,2,3,4,1)],5)[0])  # A5? 60
