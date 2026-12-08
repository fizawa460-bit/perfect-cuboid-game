"""Step 2 arithmetic inputs.
(1) j-invariant of the Euclidean orbifold for every 4-subset Q of B (complement of P).
(2) E0 : y^2 = (x+1)(x^2+1) = x^3+x^2+x+1  (Q = {oo,-1,i,-i}, P = {0,1});  R = (0,1) over x=0, and R1 over x=1.
    checks: j=128 (not one of the 13 rational CM j's), R1 = -R - T(-1), R non-torsion.
(3) mod-l surjectivity for odd l <= 37 (Serre's criteria with Frobenius traces; l=3 via Gal(psi_3)=S4).
(4) R not l-divisible in E0(Q) for every odd l (canonical height + Silverman-type bound with a generous margin)."""
import itertools, math, sympy as sp
from fractions import Fraction as Fr
I=sp.I
B=[0,sp.oo,1,-1,I,-I]; NM=['0','oo','1','-1','i','-i']
def cr(z1,z2,z3,z4):
    def d(a,b):
        if a==sp.oo: return 1
        if b==sp.oo: return -1
        return a-b
    # (z3-z1)(z4-z2)/((z3-z2)(z4-z1)) with oo-factors dropped
    num=d(z3,z1)*d(z4,z2); den=d(z3,z2)*d(z4,z1)
    return sp.nsimplify(sp.simplify(num/den))
def jlam(l): return sp.simplify(256*(l**2-l+1)**3/(l**2*(l-1)**2))
print("(1) j of the (2,2,2,2) orbifold on Q = B minus P:")
for P in itertools.combinations(range(6),2):
    Q=[B[k] for k in range(6) if k not in P]
    l=cr(*Q); j=sp.nsimplify(sp.simplify(jlam(l)))
    print("   P=",[NM[k] for k in P]," lambda=",l," j=",j)
CMJ=[0,1728,-3375,8000,-32768,54000,287496,-884736,-12288000,16581375,-884736000,-147197952000,-262537412640768000]
print("   128 in rational CM list:",128 in CMJ)
# ---- E0 arithmetic with exact rationals
a1,a2,a3,a4,a6=0,1,0,1,1
def onE(P): x,y=P; return y*y==x**3+a2*x*x+a4*x+a6
def add(P,Q):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P; x2,y2=Q
    if x1==x2 and y1==-y2: return None
    if P==Q: m=(3*x1*x1+2*a2*x1+a4)/(2*y1)
    else: m=(y2-y1)/(x2-x1)
    x3=m*m-a2-x1-x2; y3=-(y1+m*(x3-x1)); return (x3,y3)
def neg(P): return None if P is None else (P[0],-P[1])
def mul(n,P):
    R=None; Q=P
    if n<0: n=-n; Q=neg(P)
    while n:
        if n&1: R=add(R,Q)
        Q=add(Q,Q); n>>=1
    return R
R=(Fr(0),Fr(1)); R1=(Fr(1),Fr(2)); T=(Fr(-1),Fr(0))
print("(2) on E0:",onE(R),onE(R1),onE(T)," R1 == -R-T :",R1==neg(add(R,T)) or R1==add(neg(R),T))
print("   x(2R) =",add(R,R)[0]," (non-integral => R non-torsion by Nagell-Lutz)")
# ---- (3) Frobenius traces
def ap(p):
    sq=[0]*p
    for y in range(p): sq[y*y%p]+=1
    return p-sum(sq[(x**3+x*x+x+1)%p] for x in range(p))
primes=list(sp.primerange(3,1500))
AP={p:ap(p) for p in primes}
def is_sq(a,l): a%=l; return a!=0 and pow(a,(l-1)//2,l)==1
def serre(l):
    s1=s2=s3=None
    for p in primes:
        if p==l: continue
        a=AP[p]%l; d=(a*a-4*p)%l
        if a!=0 and s3 is None and d!=0 and not is_sq(d,l): s3=p
        if a!=0 and s2 is None and d!=0 and is_sq(d,l): s2=p
        if s1 is None:
            u=(a*a*pow(p,-1,l))%l
            if u not in (0,1,2,4) and (u*u-3*u+1)%l!=0: s1=p
    return s1,s2,s3
print("(3) Serre criterion witnesses (p for s1:exceptional, s2:nonsplit, s3:Borel/split):")
for l in sp.primerange(5,38): print("   l=%d"%l, serre(l))
x=sp.symbols('x')
b2,b4,b6,b8=4*a2,2*a4,4*a6,4*a2*a6-a4**2
psi3=sp.expand(3*x**4+b2*x**3+3*b4*x**2+3*b6*x+b8)
print("   l=3: psi3 =",psi3," factor:",sp.factor(psi3)," disc =",sp.factor(sp.discriminant(psi3,x)))
# resolvent cubic of monic quartic
f=sp.Poly(psi3/3,x); c=f.all_coeffs(); A,Bq,C,D=[sp.nsimplify(t) for t in c[1:]]
res=sp.Poly(x**3-Bq*x**2+(A*C-4*D)*x-(A*A*D-4*Bq*D+C*C),x)
print("   resolvent cubic",res.as_expr()," factor:",sp.factor(res.as_expr()), " disc square?",sp.sqrt(sp.discriminant(psi3,x)).is_rational)
# ---- (4) heights
def hx(P): return math.log(max(abs(P[0].numerator),abs(P[0].denominator)))
Q=R; hs=[]
for n in range(1,10):
    Q=add(Q,Q); hs.append(hx(Q)/(2*4**n))
print("(4) hhat(R) approximants (Silverman normalisation ~ h(x)/2):",["%.6f"%h for h in hs])
hR=hs[-1]; MARG=5.0
Hmax=math.exp(2*(hR/9+MARG)); print("   search |num|,den <= %.0f for S with hhat(S)<=hhat(R)/9 (margin %.1f, Silverman's own constant ~2)"%(Hmax,MARG))
dmax=int(math.isqrt(int(Hmax)))+1; found=[]
for d in range(1,dmax+1):
    d2=d*d
    for m in range(-int(Hmax),int(Hmax)+1):
        if math.gcd(m,d)!=1: continue
        # x=m/d^2, y^2 = (m^3+m^2 d^2+m d^4+d^6)/d^6
        v=m**3+m*m*d2+m*d2*d2+d2**3
        if v<0: continue
        r=math.isqrt(v)
        if r*r==v: found.append((Fr(m,d2),Fr(r,d**3)))
print("   small points found:",found)
for S in found:
    if S[1]==0: print("     ",S,"2-torsion"); continue
    h=[];Q=S
    for n in range(1,8): Q=add(Q,Q); h.append(hx(Q)/(2*4**n))
    ratio=hR/h[-1]
    print("     S=",S," hhat~%.6f  hhat(R)/hhat(S)=%.4f"%(h[-1],ratio))
    for l in (3,5,7):
        for s in (S,neg(S)):
            for Tt in (None,T):
                if mul(l,s) is not None and add(mul(l,s),Tt)==R: print("        R = %d S (+T)!"%l)
