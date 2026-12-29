from fractions import Fraction as Fr
import itertools, math
class G:
    __slots__=('r','i')
    def __init__(s,r,i=0): s.r=Fr(r); s.i=Fr(i)
    def __add__(s,o): o=o if isinstance(o,G) else G(o); return G(s.r+o.r,s.i+o.i)
    __radd__=__add__
    def __sub__(s,o): o=o if isinstance(o,G) else G(o); return G(s.r-o.r,s.i-o.i)
    def __rsub__(s,o): return G(o)-s
    def __neg__(s): return G(-s.r,-s.i)
    def __mul__(s,o): o=o if isinstance(o,G) else G(o); return G(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    __rmul__=__mul__
    def inv(s): n=s.r*s.r+s.i*s.i; return G(s.r/n,-s.i/n)
    def __truediv__(s,o): o=o if isinstance(o,G) else G(o); return s*o.inv()
    def iszero(s): return s.r==0 and s.i==0
    def __repr__(s): return f"({s.r}+{s.i}i)"
I=G(0,1)
B=[(G(0),G(1)),(G(1),G(0)),(G(1),G(1)),(G(-1),G(1)),(I,G(1)),(-I,G(1))]
LAB=[0,0,1,1,2,2]
def idx(P): return [j for j in range(6) if (B[j][0]*P[1]-B[j][1]*P[0]).iszero()][0]
def V4(k,P):
    X,Y=P; return [(X,Y),(-X,Y),(Y,X),(-Y,X)][k]
def same_label(l): return [j for j in range(6) if LAB[j]==l]
def norm_int(z):
    d=math.lcm(z.r.denominator,z.i.denominator); a=int(z.r*d); b=int(z.i*d); return a*a+b*b
def det(M):
    M=[r[:] for r in M]; n=len(M); s=G(1)
    for c in range(n):
        pr=next((i for i in range(c,n) if not M[i][c].iszero()),None)
        if pr is None: return G(0)
        if pr!=c: M[c],M[pr]=M[pr],M[c]; s=-s
        s=s*M[c][c]; inv=M[c][c].inv()
        for i in range(c+1,n):
            if not M[i][c].iszero():
                f=M[i][c]*inv; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return s
def kernel(rows,ncol):
    M=[r[:] for r in rows]; piv=[]; rr=0
    for c in range(ncol):
        pr=next((i for i in range(rr,len(M)) if not M[i][c].iszero()),None)
        if pr is None: continue
        M[rr],M[pr]=M[pr],M[rr]; inv=M[rr][c].inv(); M[rr]=[x*inv for x in M[rr]]
        for i in range(len(M)):
            if i!=rr and not M[i][c].iszero():
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[rr])]
        piv.append(c); rr+=1
    free=[c for c in range(ncol) if c not in piv]; basis=[]
    for fc in free:
        v=[G(0)]*ncol; v[fc]=G(1)
        for i,c in enumerate(piv): v[c]=-M[i][fc]
        basis.append(v)
    return basis
def primes_of(n):
    n=abs(n); out=set(); d=2
    while d*d<=n and d<10**6:
        while n%d==0: out.add(d); n//=d
        d+=1
    if n>1: out.add(n if n<10**12 else ('big',n))
    return out
def mobius_to0(P):
    X0,Y0=P
    s,t=(G(1),G(0)) if not Y0.iszero() else (G(0),G(1))
    def Ainv(Q):
        X,Y=Q; return (Y0*X-X0*Y, -t*X+s*Y)
    return Ainv
def integral(v):
    # scale a vector of Gaussian rationals to Gaussian integers; return (scaled vector, primes dividing the content norm)
    L=1
    for z in v: L=math.lcm(L,z.r.denominator,z.i.denominator)
    w=[G(z.r*L,z.i*L) for z in v]
    g=0
    for z in w: g=math.gcd(g,int(z.r)**2+int(z.i)**2)
    return w, primes_of(g)
