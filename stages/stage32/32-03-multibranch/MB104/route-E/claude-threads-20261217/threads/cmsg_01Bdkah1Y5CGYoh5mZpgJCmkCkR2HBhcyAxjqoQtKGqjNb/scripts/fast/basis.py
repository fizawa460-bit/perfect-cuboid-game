import numpy as np, itertools, sys
from fractions import Fraction
N=200
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i): c[i+j]+=x*b[j]
    return c
T0=[0]*N;T1=[0]*N;T2=[0]*N
for k in range(-20,21):
    if 4*k*k<N: T0[4*k*k]+=1; T2[4*k*k]+=(-1)**abs(k)
    if (2*k+1)**2<N: T1[(2*k+1)**2]+=1
def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
E=[1 if n==0 else (-24*sig(n//4) if n%4==0 else 0) for n in range(N)]
def pw(a,k):
    r=[1]+[0]*(N-1)
    for _ in range(k): r=mul(r,a)
    return r
P0=[pw(T0,i) for i in range(9)];P1=[pw(T1,i) for i in range(9)];P2=[pw(T2,i) for i in range(9)]
def mono(i,j,l): return mul(mul(P0[i],P1[j]),P2[l])
B={}
for w in range(1,5):
    for j in range(1,2*w+1,4):
        for i in range(0,2*w-j+1):
            l=2*w-j-i
            B[(w,i,j,l,0)]=mono(i,j,l)
            if w<=2: B[(w+2,i,j,l,'E')]=mul(E,mono(i,j,l))
for k,v in B.items(): assert all(v[n]==0 for n in range(N) if n%4!=1),k
def basis(maxw=4):
    keys=[k for k in B if k[0]<=maxw]
    rows=[n for n in range(1,N,4)]
    M=np.array([[B[k][n] for k in keys] for n in rows],float)
    # independent subset
    sel=[];cur=np.zeros((len(rows),0))
    for idx,k in enumerate(keys):
        t=np.hstack([cur,M[:,idx:idx+1]])
        if np.linalg.matrix_rank(t)>cur.shape[1]: cur=t;sel.append(k)
    return sel
if __name__=='__main__':
    for w in (1,2,3,4): print(w,len(basis(w)))
