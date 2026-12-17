# dimension of {f in QM_{<=W}(Gamma0(16),chi^k) : a_n(f)=0 for n !=1 mod 4}, mod P, numpy-free
import sys
P=2305843009213693951
N=int(sys.argv[2]); W=int(sys.argv[1])
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i):
                if b[j]: c[i+j]=(c[i+j]+x*b[j])%P
    return c
def th(d):
    t=[0]*N;k=0
    while d*k*k<N: t[d*k*k]+=1 if k==0 else 2; k+=1
    return t
def sig(n): return sum(x for x in range(1,n+1) if n%x==0)
E2=[1]+[(-24*sig(n))%P for n in range(1,N)]
one=[1]+[0]*(N-1)
T={1:th(1),2:th(2),4:th(4)}
pw={}
def Pw(d,e):
    if (d,e) not in pw: pw[(d,e)]=one if e==0 else mul(Pw(d,e-1),T[d])
    return pw[(d,e)]
def reduce(vecs):
    basis=[];piv=[]
    for v in vecs:
        v=v[:]
        for b,p in zip(basis,piv):
            if v[p]: f=v[p];v=[(x-f*y)%P for x,y in zip(v,b)]
        p=next((i for i,x in enumerate(v) if x),None)
        if p is not None:
            inv=pow(v[p],P-2,P);v=[x*inv%P for x in v];basis.append(v);piv.append(p)
    return basis
MK={}
for k in range(W+1):
    vecs=[mul(mul(Pw(1,a),Pw(2,b)),Pw(4,2*k-a-b)) for a in range(2*k+1) for b in range(0,2*k+1-a,2)]
    MK[k]=reduce(vecs); print('M',k,len(MK[k]),flush=True)
E2p=[one]
for j in range(W//2): E2p.append(mul(E2p[-1],E2))
basis=[]
for k in range(W+1):
    for j in range(k//2+1):
        for f in MK[k-2*j]: basis.append(mul(f,E2p[j]))
nb=len(basis)
# rows = off-support coefficients; compute rank
off=[n for n in range(N) if n%4!=1]
rows=[[b[n] for b in basis] for n in off]
r=len(reduce(rows))
print('W',W,'dimQM',nb,'rank off',r,'support dim',nb-r)
