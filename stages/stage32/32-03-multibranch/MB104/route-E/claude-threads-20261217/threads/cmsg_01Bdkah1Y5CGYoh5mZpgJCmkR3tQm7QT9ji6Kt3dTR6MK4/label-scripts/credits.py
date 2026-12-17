# brute-force check of per-vertex credit shares for the count over a set S of octahedral rotations
import itertools
from fractions import Fraction as Fr
def mats():
    out=[]
    for p in itertools.permutations(range(3)):
        for s in itertools.product([1,-1],repeat=3):
            M=[[0]*3 for _ in range(3)]
            for i in range(3): M[i][p[i]]=s[i]
            d=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
            if d==1: out.append(tuple(map(tuple,M)))
    return out
G=mats(); I=((1,0,0),(0,1,0),(0,0,1))
mul=lambda A,B: tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
inv=lambda A: tuple(tuple(A[j][i] for j in range(3)) for i in range(3))
app=lambda A,v: tuple(sum(A[i][k]*v[k] for k in range(3)) for i in range(3))
K4=[A for A in G if all(A[i][j]==0 for i in range(3) for j in range(3) if i!=j)]
def axisperm(A): return tuple(next(j for j in range(3) if A[i][j]!=0) for i in range(3))
def s3class(A):
    p=axisperm(A); fixed=[i for i in range(3) if p[i]==i]
    return 'id' if len(fixed)==3 else ('t%d'%fixed[0] if len(fixed)==1 else 'c')
verts=[tuple((1 if k==i else 0)*s for k in range(3)) for i in range(3) for s in (1,-1)]
def credit(tau,S,x0,m):
    c=Fr(0)
    nbrs=[y for y in verts if sum(a*b for a,b in zip(x0,y))==0]
    faces=[(y,z) for y,z in itertools.combinations(nbrs,2) if sum(a*b for a,b in zip(y,z))==0]
    for s in S:
        r=mul(inv(s),tau)
        if r==I: c+=1; continue
        if app(r,x0)==x0: c+=m
        for y in nbrs:   # edge x0-y, m copies, half share; midpoint fixed by r?
            mid=tuple(a+b for a,b in zip(x0,y))
            if app(r,mid)==mid: c+=Fr(m,2)
        for y,z in faces:
            cen=tuple(a+b+c2 for a,b,c2 in zip(x0,y,z))
            if app(r,cen)==cen: c+=Fr(m,3)
    return c
S16=[A for A in G if s3class(A)!='c']; S24=G
for name,S in (("S16",S16),("S24",S24),("K4",K4)):
    print(name,len(S))
    tab={}
    for tau in G:
        for x0 in verts:
            for m in (1,2):
                tab.setdefault((s3class(tau),x0.index(next(v for v in x0 if v!=0)),m),set()).add(credit(tau,S,x0,m))
    for k in sorted(tab): print("  type %-3s label l%d m=%d credit %s"%(k[0],k[1],k[2],sorted(tab[k])))
