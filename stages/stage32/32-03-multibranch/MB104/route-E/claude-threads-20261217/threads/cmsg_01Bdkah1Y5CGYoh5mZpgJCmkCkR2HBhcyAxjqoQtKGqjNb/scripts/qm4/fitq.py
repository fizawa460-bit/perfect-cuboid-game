# fit a=4 data in QM_{<=W} (theta basis), mod P, with off-support zero rows (n<Noff) and data rows
import pickle,sys
P=2305843009213693951
N=500
MK=pickle.load(open('/home/user/yneg/qm/MK_500.pkl','rb'))
from fractions import Fraction as Fr
def md(x): x=Fr(x); return x.numerator%P*pow(x.denominator%P,P-2,P)%P
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i):
                if b[j]: c[i+j]=(c[i+j]+x*b[j])%P
    return c
def sig(n): return sum(x for x in range(1,n+1) if n%x==0)
E2=[1]+[(-24*sig(n))%P for n in range(1,N)]
one=[1]+[0]*(N-1)
W=int(sys.argv[1]); hold=int(sys.argv[2]); datafile=sys.argv[3]
E2p=[one]
for j in range(W//2): E2p.append(mul(E2p[-1],E2))
basis=[]
for k in range(W+1):
    for j in range(k//2+1):
        for f in MK[k-2*j]: basis.append(mul([md(x) for x in f],E2p[j]))
data={}
for l in open(datafile):
    n,a,v=map(int,l.split()); data[n]=v%P
ns=sorted(data); fitn=ns[:len(ns)-hold]; testn=ns[len(ns)-hold:]
rows=[[b[n] for b in basis]+[0] for n in range(N) if n%4!=1]+[[b[n] for b in basis]+[data[n]] for n in fitn]
nc=len(basis);r=0;piv=[]
for c in range(nc):
    p=next((i for i in range(r,len(rows)) if rows[i][c]),None)
    if p is None: continue
    rows[r],rows[p]=rows[p],rows[r];inv=pow(rows[r][c],P-2,P);rows[r]=[x*inv%P for x in rows[r]]
    for i in range(len(rows)):
        if i!=r and rows[i][c]:
            f=rows[i][c];rows[i]=[(x-f*y)%P for x,y in zip(rows[i],rows[r])]
    piv.append(c);r+=1
inc=sum(1 for i in range(r,len(rows)) if rows[i][-1])
print('W',W,'dim',nc,'rank',r,'inconsistent rows',inc)
if r==nc and inc==0:
    sol=[0]*nc
    for i,c in enumerate(piv): sol[c]=rows[i][-1]
    for n in testn:
        pr=sum(s*b[n] for s,b in zip(sol,basis))%P
        print('test',n,data[n],pr if pr<P//2 else pr-P)
