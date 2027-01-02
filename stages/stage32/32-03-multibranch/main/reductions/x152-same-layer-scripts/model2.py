import itertools
exec(open('model.py').read().split("for n in (3,4,5):")[0])
def run2(n):
    G=frozenset(itertools.permutations(range(n)))
    subs=subgroups(G,n)
    N={H:normalizer(G,H) for H in subs}
    cnt={'all':0,'C1':0,'C1hat':0,'both':0}
    ex=None
    for P in subs:
        if len(P)==len(G): continue
        for V in subs:
            H=P&V
            for t in G:
                if t in P: continue
                if conj(t,P)&V!=H: continue
                tP=frozenset(compose(t,p) for p in P)
                if tP&V: continue
                cnt['all']+=1
                a=N[P]==P; b=(N.get(H) or normalizer(G,H))==H
                if a: cnt['C1']+=1
                if b: cnt['C1hat']+=1
                if a and b: cnt['both']+=1
                if b and ex is None: ex=(len(P),len(V),len(H),t,len(N[P]))
    print(n,cnt,ex)
for n in (4,5): run2(n)
