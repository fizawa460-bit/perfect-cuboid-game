import sys,pickle
from collections import Counter
sys.setrecursionlimit(10000)
def pairings(lst):
    if not lst: yield []; return
    a=lst[0]
    for i in range(1,len(lst)):
        for rest in pairings(lst[1:i]+lst[i+1:]): yield [(a,lst[i])]+rest
def build(t,pairs):
    H=4*t+2; alpha=[0]*H
    for a,b in pairs: alpha[a]=b; alpha[b]=a
    sigma=[0]*H; vert=[0]*H
    for v in range(t):
        for i in range(4):
            h=4*v+i; sigma[h]=4*v+(i+1)%4; vert[h]=v
    L1,L2=4*t,4*t+1; sigma[L1]=L1; sigma[L2]=L2; vert[L1]=t; vert[L2]=t+1
    if alpha[L1]==L2: return None
    V=t+2; par=list(range(V))
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    for h in range(H): par[f(vert[h])]=f(vert[alpha[h]])
    if len({f(v) for v in range(V)})>1: return None
    phi=[sigma[alpha[h]] for h in range(H)]
    seen=[-1]*H; nf=0
    for h in range(H):
        if seen[h]<0:
            x=h
            while seen[x]<0: seen[x]=nf; x=phi[x]
            nf+=1
    if V-H//2+nf!=2: return None
    a,b=seen[L1],seen[L2]
    if a==b: return None
    rest=[F for F in range(nf) if F not in (a,b)]
    out=[]
    import itertools
    for perm in itertools.permutations(range(len(rest))):
        lab={a:'a',b:'b'}
        for i,F in enumerate(rest): lab[F]=perm[i]
        edges=[]
        for h in range(H):
            g=alpha[h]
            if h<g and h not in (L1,L2) and g not in (L1,L2):
                edges.append(tuple(sorted((str(lab[seen[h]]),str(lab[seen[g]])))))
        out.append(tuple(sorted(edges)))
    return out
t=int(sys.argv[1])
cnt=Counter()
for pr in pairings(list(range(4*t+2))):
    r=build(t,pr)
    if r: 
        for s in r: cnt[s]+=1
print(len(cnt),sum(cnt.values()))
pickle.dump(cnt,open(f'skel{t}.pkl','wb'))
