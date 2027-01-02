# Exact (Gaussian-rational) checks for the symmetry argument; no floating point in the conclusions.
#  ROT24: all Mobius maps preserving B = {0, inf, 1, -1, i, -i} (value side of F), as permutations of the labels
#         0..5 (label c <-> value v0/v1 with Bh[c]).  Complete: every such map is determined by the images of
#         0, inf, 1, so we try all 6*5*4 = 120 triples exactly.
#  NU:    the 9 matrices INVM (gap.c) / Ctab (sym2/sym3), given in floats with entries in {0,+-1,+-i}/s, s in {1, sqrt2}:
#         identified with exact Gaussian-integer matrices, then checked exactly to be involutions normalising
#         V4 = <z->-z, z->1/z>, and their induced permutation PI of the V4-fixed pairs {0,inf}->inf, {1,-1}->2,
#         {i,-i}->-2 (the values of q(z)=z^2+z^-2) is computed exactly.
from fractions import Fraction as Fr
import math, itertools
class G:   # Gaussian rational
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(x,y): y=G.w(y); return G(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __sub__(x,y): y=G.w(y); return G(x.a-y.a,x.b-y.b)
    def __rsub__(x,y): return G.w(y)-x
    def __neg__(x): return G(-x.a,-x.b)
    def __mul__(x,y): y=G.w(y); return G(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=G.w(y); n=y.a*y.a+y.b*y.b
        if n==0: raise ZeroDivisionError
        return G((x.a*y.a+x.b*y.b)/n,(x.b*y.a-x.a*y.b)/n)
    def __eq__(x,y):
        if isinstance(y,str): return False
        y=G.w(y); return x.a==y.a and x.b==y.b
    def __hash__(s): return hash((s.a,s.b))
    def iszero(s): return s.a==0 and s.b==0
    @staticmethod
    def w(y): return y if isinstance(y,G) else (G(int(y.real),int(y.imag)) if isinstance(y,complex) else G(y))
    def __repr__(s): return f'({s.a}+{s.b}i)'
# projective points (x:y) normalised
def pnorm(p):
    x,y=p
    if y.iszero(): return ('inf',)
    return (x/y,)
def app(M,p):
    (a,b),(c,d)=M; x,y=p; return (a*x+b*y, c*x+d*y)
BV=[(G(0),G(1)),(G(1),G(0)),(G(1),G(1)),(G(-1),G(1)),(G(0,1),G(1)),(G(0,-1),G(1))]   # labels 0..5 = 0,inf,1,-1,i,-i
BKEY=[pnorm(p) for p in BV]
def mobius_from_triple(p,q,r):
    # M with M(0)=p, M(inf)=q, M(1)=r (projective vectors): columns lam*q, mu*p with lam*q+mu*p = r (up to scale)
    # solve [q p] (lam,mu)^T = r
    det=q[0]*p[1]-p[0]*q[1]
    if det.iszero(): return None
    lam=(r[0]*p[1]-p[0]*r[1])/det; mu=(q[0]*r[1]-r[0]*q[1])/det
    if lam.iszero() or mu.iszero(): return None
    return ((lam*q[0],mu*p[0]),(lam*q[1],mu*p[1]))
def rot24():
    perms=set(); mats={}
    for t in itertools.permutations(range(6),3):
        M=mobius_from_triple(BV[t[0]],BV[t[1]],BV[t[2]])
        if M is None: continue
        img=[]
        for c in range(6):
            k=pnorm(app(M,BV[c]))
            img.append(BKEY.index(k) if k in BKEY else -1)
        if -1 in img: continue
        assert sorted(img)==list(range(6))
        perms.add(tuple(img)); mats[tuple(img)]=M
    return perms,mats
INVM=[[0,1,0,0,0,0,0,-1],[0,0,1,0,-1,0,0,0],
[0,0.70710678118654757,0,0.70710678118654757,0,0.70710678118654757,0,-0.70710678118654757],
[0,0.70710678118654746,0.70710678118654746,0,-0.70710678118654746,0,0,-0.70710678118654746],
[0,0,0.70710678118654746,0.70710678118654746,-0.70710678118654746,0.70710678118654746,0,0],
[0,0.70710678118654757,0,-0.70710678118654757,0,-0.70710678118654757,0,-0.70710678118654757],
[0,0,0.70710678118654746,-0.70710678118654746,-0.70710678118654746,-0.70710678118654746,0,0],
[0,0,0,1,0,1,0,0],
[0,0.70710678118654746,-0.70710678118654746,0,0.70710678118654746,0,0,-0.70710678118654746]]
def exact_nu(row):
    vals=[complex(row[2*i],row[2*i+1]) for i in range(4)]
    for s in (1.0,math.sqrt(2.0)):
        ints=[complex(round(v.real*s),round(v.imag*s)) for v in vals]
        if all(abs(v*s-w)<1e-14 for v,w in zip(vals,ints)):
            return ((G.w(ints[0]),G.w(ints[1])),(G.w(ints[2]),G.w(ints[3]))),s
    raise ValueError
def mmul(A,B): return tuple(tuple(sum((A[i][k]*B[k][j] for k in range(2)),G(0)) for j in range(2)) for i in range(2))
def isscalar(M): return M[0][1].iszero() and M[1][0].iszero() and M[0][0]==M[1][1] and not M[0][0].iszero()
def proj_eq(A,B):   # A = c B for some c != 0
    # find a nonzero entry of B
    for i in range(2):
        for j in range(2):
            if not B[i][j].iszero():
                if A[i][j].iszero(): return False
                c=A[i][j]/B[i][j]
                return all(A[k][l]==c*B[k][l] for k in range(2) for l in range(2))
    return False
V4M=[((G(0,1),G(0)),(G(0),G(0,-1))), ((G(0),G(1)),(G(1),G(0))), ((G(0),G(1)),(G(-1),G(0)))]   # -z, 1/z, -1/z
PAIRS=[[('inf',),(G(0),)],[(G(1),),(G(-1),)],[(G(0,1),),(G(0,-1),)]]   # {0,inf}->inf, {1,-1}->2, {i,-i}->-2
def pairidx(k):
    for t,pp in enumerate(PAIRS):
        if k in pp: return t
    return -1
def check_nu():
    out=[]
    for cl,row in enumerate(INVM):
        M,s=exact_nu(row)
        det=M[0][0]*M[1][1]-M[0][1]*M[1][0]; assert not det.iszero()
        inv=isscalar(mmul(M,M))
        Mi=((M[1][1],-M[0][1]),(-M[1][0],M[0][0]))
        norm=all(any(proj_eq(mmul(mmul(M,Vs),Mi),Vt) for Vt in V4M) for Vs in V4M)
        inV4=any(proj_eq(M,Vt) for Vt in V4M)
        pi=[]
        for t,pp in enumerate(PAIRS):
            k=pp[0]; p=(G(1),G(0)) if k==('inf',) else (k[0],G(1))
            pi.append(pairidx(pnorm(app(M,p))))
        out.append(dict(cl=cl,M=M,s=s,involution=inv,normalises_V4=norm,in_V4=inV4,PI=tuple(pi)))
    return out
if __name__=='__main__':
    P,_=rot24(); print('ROT24 size',len(P))
    for r in check_nu(): print(r['cl'],'s',r['s'],'inv',r['involution'],'normV4',r['normalises_V4'],'inV4',r['in_V4'],'PI',r['PI'])
