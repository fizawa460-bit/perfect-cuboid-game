from fractions import Fraction as Fr
import sys, itertools
def sig(n,k): return sum(x**k for x in range(1,n+1) if n%x==0)
def chi4(e): return 0 if e%2==0 else (1 if e%4==1 else -1)
def r(k): return sum(chi4(e) for e in range(1,k+1) if k%e==0) if k>0 else 1
N=40
def Eis(k,c):
    return [1]+[c*sig(n,k-1) for n in range(1,N)]
E2=Eis(2,-24);E4=Eis(4,240);E6=Eis(6,-504)
def mul(a,b): return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(N)]
def load(f):
    D={}
    for l in open(f):
        x=l.split(); D[int(x[0])]=int(x[1])
    return D
def quot(D,a):
    # s(d) for d=4n+1, n=0..; V coefficients r(4n+1)? V=sum r(k)x^k over k≡1 mod4 -> v[n]=r(4n+1)
    nmax=max((d-1)//4 for d in D)
    s=[D.get(4*n+1,0) for n in range(nmax+1)]
    v=[r(4*n+1) for n in range(nmax+1)]
    g=[]
    for n in range(nmax+1):
        g.append(Fr(s[n]-sum(g[j]*v[n-j] for j in range(n)),v[0]))
    return g
def basis(w):
    out=[]
    for i in range(w//2+1):
        for j in range(w//4+1):
            for k in range(w//6+1):
                if 2*i+4*j+6*k==w:
                    t=[1]+[0]*(N-1)
                    for _ in range(i): t=mul(t,E2)
                    for _ in range(j): t=mul(t,E4)
                    for _ in range(k): t=mul(t,E6)
                    out.append(t)
    return out
def solve(A,b):
    # least squares exact via gaussian on rows; check consistency
    m=len(A[0]); rows=[list(map(Fr,A[i]))+[Fr(b[i])] for i in range(len(A))]
    piv=[];R=0
    for c in range(m):
        p=next((i for i in range(R,len(rows)) if rows[i][c]!=0),None)
        if p is None: continue
        rows[R],rows[p]=rows[p],rows[R]
        for i in range(len(rows)):
            if i!=R and rows[i][c]!=0:
                f=rows[i][c]/rows[R][c]; rows[i]=[x-f*y for x,y in zip(rows[i],rows[R])]
        piv.append(c);R+=1
    bad=[i for i in range(R,len(rows)) if rows[i][-1]!=0]
    sol=[0]*m
    for i,c in enumerate(piv): sol[c]=rows[i][-1]/rows[i][c]
    return sol,len(bad),R
f=sys.argv[1]; D=load(f); g=quot(D,0)
print("g",[str(x) for x in g])
for ws in ([4],[6],[8],[10],[4,6,8],[2,4,6,8,10],[8,10],[6,8,10]):
    B=[]
    for w in ws: B+=basis(w)
    A=[[b[n] for b in B] for n in range(len(g))]
    sol,bad,R=solve(A,g)
    print(ws,"dim",len(B),"rank",R,"pts",len(g),"inconsistent",bad)
