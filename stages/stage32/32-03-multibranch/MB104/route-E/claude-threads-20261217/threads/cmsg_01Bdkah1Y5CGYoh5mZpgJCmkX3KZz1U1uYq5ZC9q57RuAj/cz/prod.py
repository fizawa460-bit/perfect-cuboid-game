import pickle,sys,itertools
from collections import Counter
types,L,P=pickle.load(open(sys.argv[1],'rb'));N=len(L)
def mulp(a,b): return [b[a[i]] for i in range(N)]
def inv(a):
    r=[0]*N
    for i,x in enumerate(a): r[x]=i
    return r
def cyc(p):
    seen=[False]*N;c=Counter()
    for i in range(N):
        if seen[i]: continue
        j=i;l=0
        while not seen[j]: seen[j]=True;j=p[j];l+=1
        c[l]+=1
    return dict(sorted(c.items()))
g={k:v for k,v in P.items()}
for k in list(g): g[k+'^-1']=inv(g[k])
names=['X1','R2','RX1R-']
for perm in itertools.permutations(names):
    for sg in itertools.product(['','^-1'],repeat=3):
        q=list(range(N))
        for nm,s in zip(perm,sg): q=mulp(q,g[nm+s])
        print('.'.join(n+s for n,s in zip(perm,sg)),cyc(q))
