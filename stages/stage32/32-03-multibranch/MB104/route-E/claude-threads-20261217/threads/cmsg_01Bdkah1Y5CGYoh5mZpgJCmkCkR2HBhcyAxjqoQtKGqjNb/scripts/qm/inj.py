import pickle,sys
from fractions import Fraction as Fr
N=500; P=2305843009213693951
MK=pickle.load(open('MK_500.pkl','rb'))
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
E2p=[one]
for j in range(5): E2p.append(mul(E2p[-1],E2))
W=int(sys.argv[1]); Lon=int(sys.argv[2]); Noff=int(sys.argv[3])
basis=[]
for k in range(W+1):
    for j in range(k//2+1):
        for f in MK[k-2*j]: basis.append(mul([md(x) for x in f],E2p[j]))
rows=[[b[n] for b in basis] for n in range(Noff) if n%4!=1]+[[b[n] for b in basis] for n in range(Lon) if n%4==1]
def rankmod(rows):
    rows=[r[:] for r in rows];r=0;nc=len(rows[0])
    for c in range(nc):
        p=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r];inv=pow(rows[r][c],P-2,P)
        rows[r]=[x*inv%P for x in rows[r]]
        for i in range(r+1,len(rows)):
            if rows[i][c]:
                f=rows[i][c];rows[i]=[(x-f*y)%P for x,y in zip(rows[i],rows[r])]
        r+=1
    return r
offrows=[[b[n] for b in basis] for n in range(Noff) if n%4!=1]
print('W',W,'dim',len(basis),'rank(off only)',rankmod(offrows),'-> dim of support-1mod4 superspace',len(basis)-rankmod(offrows))
print('rank(off + on n<%d)'%Lon,rankmod(rows))
