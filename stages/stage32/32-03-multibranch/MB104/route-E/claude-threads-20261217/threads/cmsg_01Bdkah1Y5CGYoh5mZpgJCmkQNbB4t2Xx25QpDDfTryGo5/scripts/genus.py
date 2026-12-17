from fractions import Fraction as Fr
from itertools import product
import math
def det3(M):
    (a,f,e),(_,b,d),(_,_,c)=M
    return a*(b*c-d*d)-f*(f*c-d*e)+e*(f*d-b*e)
def v3(x):
    x=Fr(x); n,dn=x.numerator,x.denominator; k=0
    while n%3==0: n//=3;k+=1
    while dn%3==0: dn//=3;k-=1
    return k
def leg(x):
    x=Fr(x); u=x.numerator*x.denominator
    while u%3==0: u//=3
    return 1 if u%3==1 else -1
def sym3(G):
    G=[[Fr(x) for x in r] for r in G]; n=3; idx=list(range(3)); diag=[]
    B=[r[:] for r in G]
    while B:
        m=len(B)
        # min valuation entry
        best=None
        for i in range(m):
            for j in range(m):
                if B[i][j]!=0:
                    v=v3(B[i][j])
                    if best is None or v<best[0]: best=(v,i,j)
        v,i,j=best
        if i!=j and v3(B[i][i])>v:
            # replace e_i by e_i+e_j
            for k in range(m): B[i][k]+=B[j][k]
            for k in range(m): B[k][i]+=B[k][j]
            continue
        if i!=j: i=i
        # use diagonal i with min valuation among diagonals equal v
        ii=min(range(m),key=lambda t: v3(B[t][t]) if B[t][t]!=0 else 99)
        a=B[ii][ii]; diag.append(a)
        rest=[t for t in range(m) if t!=ii]
        B=[[B[s][t]-B[s][ii]*B[ii][t]/a for t in rest] for s in rest]
    comp={}
    for d in diag:
        k=v3(d); comp.setdefault(k,[0,1]); comp[k][0]+=1; comp[k][1]*=leg(d)
    return tuple(sorted((k,c[0],c[1]) for k,c in comp.items()))
forms=[]
D=9
for a in range(1,10):
  for b in range(a,20):
    for c in range(b,2*D+1):
      if a*b*c>2*D: break
      for f in range(-(a//2),a//2+1):
        for e in range(-(a//2),a//2+1):
          for d in range(-(b//2),b//2+1):
            M=[[a,f,e],[f,b,d],[e,d,c]]
            if det3(M)!=D: continue
            # positive definite
            if a*b-f*f<=0: continue
            forms.append(M)
def theta(M,N=60):
    r=[0]*(N+1); R=int(math.isqrt(N))+3
    for x,y,z in product(range(-R,R+1),repeat=3):
        v=[x,y,z]; q=sum(M[i][j]*v[i]*v[j] for i in range(3) for j in range(3))
        if q<=N: r[q]+=1
    return tuple(r)
cls={}
for M in forms:
    t=theta(M); cls.setdefault(t,[]).append(M)
print("reduced forms",len(forms),"distinct thetas",len(cls))
target=sym3([[1,0,0],[0,3,0],[0,0,3]])
for t,Ms in cls.items():
    print(Ms[0], sym3(Ms[0]), "SAME GENUS" if sym3(Ms[0])==target else "", t[:13])
