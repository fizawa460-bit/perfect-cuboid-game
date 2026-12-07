import itertools, collections, sys
sys.path.insert(0,'/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0/speedup-20261118')
from hurwitz_char import C
def check(n):
    perms=list(itertools.permutations(range(n)))
    inv=[p for p in perms if all(p[p[i]]==i for i in range(n))]
    tt=lambda p: sum(1 for i in range(n) if p[i]>i)
    comp=lambda a,b: tuple(a[b[i]] for i in range(n))
    def trans(ps):
        seen={0};st=[0]
        while st:
            x=st.pop()
            for p in ps:
                y=p[x]
                if y not in seen: seen.add(y);st.append(y)
        return len(seen)==n
    # count tuples (g1..g6) product=1, transitive, by profile t; enumerate g1..g5, g6=inverse product must be involution
    cnt=collections.Counter()
    ident=tuple(range(n))
    for gs in itertools.product(inv,repeat=5):
        p=ident
        for g in gs: p=comp(p,g)
        # g6 = p^-1 must be involution
        q=[0]*n
        for i in range(n): q[p[i]]=i
        q=tuple(q)
        if comp(q,q)!=ident: continue
        t=tuple(tt(g) for g in gs)+(tt(q),)
        if sum(t)!=2*n-2: continue
        if trans(list(gs)+[q]): cnt[t]+=1
    bad=0
    for t,v in cnt.items():
        if C(n,t)!=v: bad+=1; print('MISMATCH',n,t,v,C(n,t))
    # also any t with C>0 not in cnt
    for t in itertools.product(range(n//2+1),repeat=6):
        if sum(t)==2*n-2 and C(n,t)!=cnt.get(t,0): bad+=1; print('MISS',n,t,C(n,t),cnt.get(t,0))
    print(n,'profiles',len(cnt),'bad',bad)
check(4); check(5)
