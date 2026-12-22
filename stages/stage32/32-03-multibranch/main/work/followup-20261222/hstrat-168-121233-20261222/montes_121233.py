import sympy as sp, pickle, os
from fractions import Fraction
from math import comb, gcd
x=sp.symbols('x')
path='/home/hatch/workspace/stage32-work/stages/stage32/32-03-multibranch/MB104/route-E/e48/deg7/polys/poly7_121233_w2_g168.gp'
p=sp.Poly(sp.sympify(open(path).read().strip().replace('^','**'),locals={'x':x,'I':sp.I}),x)
def gauss(c):
    re,im=sp.expand_complex(c).as_real_imag(); return Fraction(re),Fraction(im)
coeffs=[gauss(p.nth(i)) if p.nth(i)!=0 else (Fraction(0),Fraction(0)) for i in range(169)]
Z=(Fraction(0),Fraction(0))
def gadd(a,b): return (a[0]+b[0],a[1]+b[1])
def gmul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gpow(a,n):
    if n<0:
        d=a[0]*a[0]+a[1]*a[1]; a=(a[0]/d,-a[1]/d); n=-n
    r=(Fraction(1),Fraction(0))
    for _ in range(n): r=gmul(r,a)
    return r
C1=(Fraction(0),Fraction(5,7**49)); B3C=(Fraction(-7**21*5**51),Fraction(0))
def zeroE(): return [[Z]*19 for _ in range(3)]
def eadd(E,F): return [[gadd(E[s][r],F[s][r]) for r in range(19)] for s in range(3)]
def mul_monomial_exact(E,coeff,A,B):
    R=zeroE()
    for s in range(3):
        for r in range(19):
            c=E[s][r]
            if c==Z: continue
            cc=gmul(c,coeff); rr=r+A; ss=s+B
            q,ss=divmod(ss,3); cc=gmul(cc,gpow(B3C,q)); rr+=11*q
            q2,rr=divmod(rr,19); cc=gmul(cc,gpow(C1,q2))
            R[ss][rr]=gadd(R[ss][rr],cc)
    return R
def vp_gauss(a):
    if a==Z: return None
    n=a[0]*a[0]+a[1]*a[1]; v=0; num=n.numerator
    while num%7==0: num//=7; v+=1
    d=n.denominator
    while d%7==0: d//=7; v-=1
    assert v%2==0; return v//2
KMAX=16
cache='/tmp/Tk_a1_16.pkl'
if False:
    pass
else:
    P=[None]*169; E=zeroE(); E[0][0]=(Fraction(1),Fraction(0)); P[0]=E
    for m in range(168):
        P[m+1]=eadd(mul_monomial_exact(P[m],(Fraction(1),Fraction(0)),1,0),mul_monomial_exact(P[m],(Fraction(1),Fraction(0)),0,1))
    Tk={}
    for k in range(KMAX+1):
        T=zeroE()
        for i in range(k,169):
            if coeffs[i]==Z: continue
            f=(coeffs[i][0]*comb(i,k),coeffs[i][1]*comb(i,k)); Pm=P[i-k]
            for s in range(3):
                for r in range(19):
                    if Pm[s][r]!=Z: T[s][r]=gadd(T[s][r],gmul(f,Pm[s][r]))
        Tk[k]=T; print('Tk',k,flush=True)
    pass
# ---- 7-adic float arithmetic, precision M ----
M=40; MOD=7**M
# number: None=0 or (v, ure, uim) value=7^v*(ure+uim i), ure/uim mod MOD, unit at 7
def to_adic(a):
    if a==Z: return None
    v=vp_gauss(a); u=(a[0]/Fraction(7)**v,a[1]/Fraction(7)**v)
    d=u[0].denominator*u[1].denominator//gcd(u[0].denominator,u[1].denominator)
    U=int(u[0]*d); V=int(u[1]*d); g=gcd(gcd(abs(U),abs(V)),d); U//=g;V//=g;d//=g
    while d%7==0:
        assert U%7==0 and V%7==0; U//=7;V//=7;d//=7
    dinv=pow(d%MOD,-1,MOD)
    return (v,U*dinv%MOD,V*dinv%MOD)
def adic_mul(a,b):
    if a is None or b is None: return None
    return (a[0]+b[0],(a[1]*b[1]-a[2]*b[2])%MOD,(a[1]*b[2]+a[2]*b[1])%MOD)
def adic_add(a,b):
    if a is None: return b
    if b is None: return a
    if a[0]>b[0]: a,b=b,a
    dv=b[0]-a[0]
    if dv>=M: return a
    sh=pow(7,dv,MOD)
    ure=(a[1]+b[1]*sh)%MOD; uim=(a[2]+b[2]*sh)%MOD; v=a[0]
    while ure%7==0 and uim%7==0:
        ure//=7; uim//=7; v+=1
        if v-a[0]>=M: return None
    return (v,ure,uim)
def adic_pow(a,n):
    if n<0:
        # inverse unit in (Z/7^M)[i]
        norm=(a[1]*a[1]+a[2]*a[2])%MOD
        inv=( -a[0], a[1]*pow(norm,-1,MOD)%MOD, (-a[2])*pow(norm,-1,MOD)%MOD)
        return adic_pow(inv,-n)
    r=(0,1,0)
    for _ in range(n): r=adic_mul(r,a)
    return r
C1a=to_adic(C1); B3Ca=to_adic(B3C)
def zeroA(): return [[None]*19 for _ in range(3)]
def eaddA(E,F): return [[adic_add(E[s][r],F[s][r]) for r in range(19)] for s in range(3)]
def mul_monomialA(E,coeff,A,B):
    R=zeroA()
    for s in range(3):
        for r in range(19):
            c=E[s][r]
            if c is None: continue
            cc=adic_mul(c,coeff); rr=r+A; ss=s+B
            q,ss=divmod(ss,3); cc=adic_mul(cc,adic_pow(B3Ca,q)); rr+=11*q
            q2,rr=divmod(rr,19); cc=adic_mul(cc,adic_pow(C1a,q2))
            R[ss][rr]=adic_add(R[ss][rr],cc)
    return R
TkA={k:[[to_adic(Tk[k][s][r]) for r in range(19)] for s in range(3)] for k in Tk}
def elem_val_res(E):
    vals=[]
    for s in range(3):
        for r in range(19):
            c=E[s][r]
            if c is not None: vals.append((Fraction(c[0])-Fraction(49*r,19)-Fraction(140*s,57),r,s,c))
    vals.sort(key=lambda t:t[0]); vT,r,s,c=vals[0]
    # residue normalized by pi=7^36 a^13 b
    N=int(57*vT); A=r-13*N; B=s-N; q,s0=divmod(B,3); A2=A+11*q; q2,r0=divmod(A2,19)
    assert s0==0 and r0==0
    # unit mod7 of c times (-5^51)^q (5i)^q2
    def fmul(a,b): return ((a[0]*b[0]-a[1]*b[1])%7,(a[0]*b[1]+a[1]*b[0])%7)
    def fpow(a,n):
        if n<0:
            norm=(a[0]*a[0]+a[1]*a[1])%7; inv=(a[0]*pow(norm,-1,7)%7,(-a[1])*pow(norm,-1,7)%7); return fpow(inv,-n)
        r=(1,0)
        for _ in range(n): r=fmul(r,a)
        return r
    residue=fmul((c[1]%7,c[2]%7),fmul(fpow((2,0),51*q),fpow((0,5),q2)))
    return vT,residue,vals[1][0]
def reduce_monomialA(coeff,A,B):
    q,s0=divmod(B,3); coeff=adic_mul(coeff,adic_pow(B3Ca,q)); A+=11*q
    q2,r0=divmod(A,19); coeff=adic_mul(coeff,adic_pow(C1a,q2)); return coeff,r0,s0
def pi_pow_monomial(unit,exp):
    # unit Gaussian Fraction * pi^exp
    coeff=to_adic(gmul(unit,(Fraction(7)**(36*exp),Fraction(0))))
    return reduce_monomialA(coeff,13*exp,exp)
# initial offset c=5i pi^-139 (a2), then iterate
offset=[pi_pow_monomial((Fraction(0),Fraction(5)),-139)]
for step in range(40):
    OP=[None]*(KMAX+1); E=zeroA(); E[0][0]=(0,1,0); OP[0]=E
    for m in range(KMAX):
        acc=zeroA()
        for coeff,A,B in offset: acc=eaddA(acc,mul_monomialA(OP[m],coeff,A,B))
        OP[m+1]=acc
    Sj=[]
    for j in range(3):
        S=zeroA()
        for k in range(j,KMAX+1):
            term=OP[k-j]; acc=zeroA()
            binom_a=to_adic((Fraction(comb(k,j)),Fraction(0)))
            for s in range(3):
                for r in range(19):
                    if term[s][r] is None: continue
                    acc=eaddA(acc,mul_monomialA(TkA[k],adic_mul(term[s][r],binom_a),r,s))
            S=eaddA(S,acc)
        Sj.append(elem_val_res(S))
    (v0,c0,_),(v1,c1,_),(v2,c2,_)=Sj
    slope=(v2-v0)/2
    print(f'step{step} v0={v0} v1={v1} v2={v2} slope={slope} resid coeffs {c0} {c1} {c2}',flush=True)
    # residual quadratic c0+c1 t+c2 t^2 over F49; disc
    def fmul(a,b): return ((a[0]*b[0]-a[1]*b[1])%7,(a[0]*b[1]+a[1]*b[0])%7)
    def fadd(a,b): return ((a[0]+b[0])%7,(a[1]+b[1])%7)
    def fsub(a,b): return ((a[0]-b[0])%7,(a[1]-b[1])%7)
    if (57*slope).denominator!=1:
        print('slope denominator 114 -> pair distance denominator 114 -> e=114 (see record)'); break
    disc=fsub(fmul(c1,c1),fmul((4,0),fmul(c0,c2)))
    print(' disc',disc)
    if disc!=(0,0):
        print('SEPARABLE residual (segment residual degree2) -> e=57'); break
    if (57*slope).denominator!=1:
        print('slope denominator 114 -> pair distance denominator 114 -> e=114 (see record)'); break
    # double root t0=-c1/(2c2)
    # inverse of 2c2 in F49
    den=fmul((2,0),c2); norm=(den[0]*den[0]+den[1]*den[1])%7
    inv=(den[0]*pow(norm,-1,7)%7,(-den[1])*pow(norm,-1,7)%7)
    t0=fmul(((-c1[0])%7,(-c1[1])%7),inv)
    print(' double root t0',t0,'next offset exp',-int(57*slope))
    offset.append(pi_pow_monomial((Fraction(t0[0]),Fraction(t0[1])),-int(57*slope)))
