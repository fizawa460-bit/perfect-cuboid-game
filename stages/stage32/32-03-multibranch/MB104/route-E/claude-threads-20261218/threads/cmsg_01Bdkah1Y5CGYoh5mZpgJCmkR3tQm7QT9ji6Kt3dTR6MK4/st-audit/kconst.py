# auditor: constants of Lemma K* from scratch (stdlib only)
import math, cmath, random
from math import pi, sinh, cosh, tanh, exp, log
def J_quad(R, n=200000):
    r=tanh(R/2); h=r/n; s=0.0
    for k in range(n):
        p=(k+0.5)*h; s+=(1-p*p/(r*r))*4/(1-p*p)**2
    return s*h
def J_closed(R): return sinh(R)+R-(sinh(R)-R)/tanh(R/2)**2
def G1(R): return 4/(pi*sinh(R))
def G2(R): return 0.5*J_quad(R,20000)*(2-1/cosh(R))
for R in (1.0,2.0):
    print("R",R,"J quad %.10f closed %.10f"%(J_quad(R),J_closed(R)),"G1 %.5f G2 %.5f psimax %.5f"%(G1(R),G2(R),0.5*(1-1/cosh(R))))
# old K (E19 chain) at small eps
def Kold(e):
    r=tanh(0.5); lam=2/(1-r*r); f=lam*lam*(exp(2*e)-1)
    return (((2/r)*(e+r*r*f/4)+r*f)/2+e)/e
for e in (1e-6,0.0135,0.02): print("eps",e,"old K-1 = %.4f  old K1 = %.4f"%(Kold(e)-1,Kold(e)-1+exp(e)))
# eps(depth) and beta~
def eps(D): return -0.5*log(1-4*exp(-D))
def bt(D): return eps(D)/(2*exp(-D))
def K1new(tm,R=1.0,pt=True):
    e=eps(tm); tR=tm+1-R; eR=eps(tR)
    g=G1(R)+G2(R)*(exp(2*eR)-1-2*eR)/eR
    return exp(R-1)*(bt(tR)/bt(tm))*g + (exp(e-1) if pt else exp(e))
for tm in (7.93,8.07,10.0):
    print("tm",tm,"K1 old %.4f  K* R1 %.4f  R1 no-pt %.4f  R2 %.4f"%(Kold(eps(tm))-1+exp(eps(tm)),K1new(tm),K1new(tm,1,False),K1new(tm,2.0)))
# Liouville test incl. R=2: w=log |G'|_hyp in disk model, G holomorphic, |w|<=eps on B_h(0,R)
def wof(G,dG,z): return log(abs(dG(z))*(1-abs(z)**2)/(1-abs(G(z))**2))
random.seed(7)
for R in (1.0,2.0):
    r=tanh(R/2); worst=0; worsteps=None
    for t in range(300):
        n=random.randint(2,5); sc=10**random.uniform(-3.5,-0.8)
        a=[complex(random.gauss(0,1),random.gauss(0,1))*sc/k**2 for k in range(2,n+1)]
        th=random.uniform(0,2*pi); a1=cmath.exp(1j*th)*(1+random.gauss(0,1)*sc*0.3)
        G=lambda z: a1*z+sum(c*z**k for k,c in zip(range(2,n+1),a))
        dG=lambda z: a1+sum(k*c*z**(k-1) for k,c in zip(range(2,n+1),a))
        # need G(D_r) inside unit disk; skip otherwise
        ok=True; sup=0
        for i in range(1,31):
            for j in range(90):
                z=r*i/30*cmath.exp(2j*pi*j/90)
                if abs(G(z))>=0.999999 or abs(dG(z))==0: ok=False;break
                sup=max(sup,abs(wof(G,dG,z)))
            if not ok: break
        if not ok: continue
        sup=max(sup,abs(wof(G,dG,0)))
        h=1e-6
        gx=(wof(G,dG,h)-wof(G,dG,-h))/(2*h); gy=(wof(G,dG,1j*h)-wof(G,dG,-1j*h))/(2*h)
        grad=math.hypot(gx,gy)/2
        bd=G1(R)*sup+G2(R)*(exp(2*sup)-1-2*sup)
        if grad/bd>worst: worst=grad/bd; worsteps=sup
    print("R",R,"max grad/bound",worst,"at eps",worsteps)
