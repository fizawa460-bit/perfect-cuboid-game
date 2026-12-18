import pickle,sys,itertools
from math import gcd
from collections import defaultdict
types,L,P=pickle.load(open(sys.argv[1],'rb'))
N=len(L)
def mul(a,b): return [b[a[i]] for i in range(len(a))]
W={'X1':P['X1'],'R2':P['R2'],'RX1R-':P['RX1R-'],'ginf':mul(mul(P['RX1R-'],P['R2']),P['X1'])}
uniq=[];g=0
for nm,q in W.items():
    seen=[False]*N;cyc=defaultdict(list)
    for i in range(N):
        if seen[i]: continue
        c=[];j=i
        while not seen[j]: seen[j]=True;c.append(j);j=q[j]
        cyc[len(c)].append(c)
    u=[(l) for l,cs in cyc.items() if len(cs)==1]
    print(' ',nm,'unique lengths',sorted(u), 'fix',len(cyc[1]))
    for l in u: uniq.append((nm,l,frozenset(cyc[l][0]))); g=gcd(g,l)
    g=gcd(g,len(cyc[1])) if cyc[1] else g
print(types,'gcd lengths/fix',g)
for (a,la,A),(b,lb,B) in itertools.combinations(uniq,2):
    k=len(A&B)
    if k: print('  ',a,la,b,lb,'meet',k); g=gcd(g,k)
print(' gcd',g)
