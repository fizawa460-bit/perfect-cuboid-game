import pickle,sys,math
from collections import Counter
types,L,P=pickle.load(open(sys.argv[1],'rb'));N=len(L)
def mulp(a,b): return [b[a[i]] for i in range(N)]
def cyc(p):
    seen=[False]*N;c=Counter()
    for i in range(N):
        if seen[i]: continue
        j=i;l=0
        while not seen[j]: seen[j]=True;j=p[j];l+=1
        c[l]+=1
    return dict(sorted(c.items()))
ginf=mulp(mulp(P['R2'],P['X1']),P['RX1R-'])
cs={'g0=R2':cyc(P['R2']),'g1=X1':cyc(P['X1']),'ginf~R2.X1.RX1R-':cyc(ginf)}
for k,v in cs.items(): print(k,v)
f=[v.get(1,0) for v in cs.values()]
print('N',N,'fix',f,'gcd',math.gcd(*f),'gcd with N',math.gcd(math.gcd(*f),N))
