import pickle,sys,itertools
from math import gcd
from collections import defaultdict
types,L,P=pickle.load(open(sys.argv[1],'rb'))
N=len(L); names=list(P)
def inv(p):
    q=[0]*len(p)
    for i,x in enumerate(p): q[x]=i
    return q
G={k:P[k] for k in names}
for k in names: G[k+"'"]=inv(P[k])
def mul(a,b): return [b[a[i]] for i in range(len(a))]
W={}
for ln in (1,2):
    for w in itertools.product(list(G),repeat=ln):
        q=list(range(N))
        for g in w: q=mul(q,G[g])
        W['.'.join(w)]=q
uniq=[]
g_all=0
for nm,q in W.items():
    seen=[False]*N;cyc=defaultdict(list)
    for i in range(N):
        if seen[i]: continue
        c=[];j=i
        while not seen[j]: seen[j]=True;c.append(j);j=q[j]
        cyc[len(c)].append(c)
    for l,cs in cyc.items():
        if len(cs)==1: uniq.append((nm,l,frozenset(cs[0]))); g_all=gcd(g_all,l)
print(types,'N',N,'unique cycles',len(uniq),'gcd of their lengths',g_all)
best=None
for (a,la,A),(b,lb,B) in itertools.combinations(uniq,2):
    k=len(A&B)
    if k: 
        g_all=gcd(g_all,k)
        if k==1 and best is None: best=(a,la,b,lb)
print('gcd incl intersections',g_all,'example single-point intersection',best)
