# basis of QM_{<=6}(Gamma0(16), chi_{-4}^k) via theta products and E2
import sys
from fractions import Fraction as Fr
N=int(sys.argv[1]) if len(sys.argv)>1 else 200
KMAX=int(sys.argv[2]) if len(sys.argv)>2 else 8
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            bi=b
            for j in range(N-i):
                if bi[j]: c[i+j]+=x*bi[j]
    return c
def th(d):
    t=[0]*N
    k=0
    while d*k*k<N:
        t[d*k*k]+=1 if k==0 else 2; k+=1
    return t
T={1:th(1),2:th(2),4:th(4)}
def sig(n): return sum(x for x in range(1,n+1) if n%x==0)
E2=[1]+[-24*sig(n) for n in range(1,N)]
one=[1]+[0]*(N-1)
import itertools
def rank(vecs):
    M=[[Fr(x) for x in v] for v in vecs];r=0;rows=[]
    # incremental basis
    basis=[];pivs=[]
    for v in M:
        v=v[:]
        for b,p in zip(basis,pivs):
            if v[p]!=0:
                f=v[p];v=[x-f*y for x,y in zip(v,b)]
        p=next((i for i,x in enumerate(v) if x!=0),None)
        if p is not None:
            inv=1/v[p];v=[x*inv for x in v];basis.append(v);pivs.append(p)
    return basis,pivs
powcache={}
def P(d,e):
    if (d,e) not in powcache:
        r=one
        for _ in range(e): r=mul(r,T[d])
        powcache[(d,e)]=r
    return powcache[(d,e)]
MK={}
for k in range(0,KMAX+1):
    vecs=[]
    for a in range(2*k+1):
        for b in range(0,2*k+1-a,2):
            c=2*k-a-b
            vecs.append(mul(mul(P(1,a),P(2,b)),P(4,c)))
    B,p=rank(vecs); MK[k]=B
    print('weight',k,'theta-span dim',len(B),flush=True)
import pickle
pickle.dump(MK,open('MK_%d.pkl'%N,'wb'))
