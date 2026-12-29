"""Explicit pure-braid generator loops: zeta_a goes toward point b (b in other zetas or 0), circles it at radius rho, returns.
Paths are quadratic Bezier curves with a random side offset (chooses the homotopy class). Words of 1-3 generators."""
import math, cmath
from rt import acb, arb, ACT
BASE=[1,-1,1j,-1j]
def bez(p0,c,p1,u): return (1-u)**2*p0+2*(1-u)*u*c+u*u*p1
def gen_inf(rng):
    a=rng.choice(ACT); z0=BASE[a]; R=rng.choice([2.0,3.0]); sgn=rng.choice([1,-1]); ph=cmath.phase(z0)
    def path(u):
        if u<1/3: return z0*(1+(R-1)*3*u)
        if u<2/3: return R*cmath.exp(1j*(ph+sgn*2*math.pi*(3*u-1)))
        return z0*(1+(R-1)*3*(1-u))
    return a,path
def gen(rng):
    if rng.random()<0.2: return gen_inf(rng)
    a=rng.choice(ACT); bs=[b for b in ACT if b!=a]+['0']
    b=rng.choice(bs); tgt=0 if b=='0' else BASE[b]
    z0=BASE[a]; d=tgt-z0; L=abs(d); e=d/L
    rho=rng.choice([0.15,0.3,0.45])*min(1.0,L)
    stop=tgt-e*rho
    side=rng.choice([-1,1])*rng.choice([0.0,0.25,0.5])
    c=(z0+stop)/2+1j*e*side*L
    sgn=rng.choice([1,-1])
    ang0=cmath.phase(stop-tgt)
    def path(u):  # u in [0,1]
        if u<1/3: return bez(z0,c,stop,3*u)
        if u<2/3:
            th=ang0+sgn*2*math.pi*(3*u-1); return tgt+rho*cmath.exp(1j*th)
        return bez(z0,c,stop,3*(1-u))
    return a,path
def ok_gen(g):
    a,p=g
    for m in range(1201):
        z=p(m/1200)
        others=[BASE[b] for b in range(4) if b!=a]+[0]
        if min(abs(z-o) for o in others)<0.08: return False
    return True
def make_word(rng,segments=False):
    n=rng.choice([1,1,2]); gs=[]
    while len(gs)<n:
        g=gen(rng)
        if ok_gen(g): gs.append(g)
    def pos(t):
        z=list(BASE)
        k=min(int(t*n),n-1); u=t*n-k
        a,p=gs[k]; z[a]=p(u)
        return z
    def zf(t):
        h=1e-7
        z=pos(t); zp=pos(min(t+h,1.0)); zm=pos(max(t-h,0.0))
        dt=(min(t+h,1.0)-max(t-h,0.0))
        dz=[(x-y)/dt for x,y in zip(zp,zm)]
        return [acb(arb(repr(x.real)),arb(repr(x.imag))) for x in z],[acb(arb(repr(x.real)),arb(repr(x.imag))) for x in dz]
    if not segments: return zf
    br=[k/(3*n) for k in range(3*n+1)]
    def seg(t0,t1):
        L=t1-t0
        def f(t):
            tt=t0+t*L; h=1e-8*L
            if t<0.5: z=pos(tt); zp=pos(tt+h); dz=[(x-y)/h*L for x,y in zip(zp,z)]
            else:
                z=pos(tt) if t<1 else pos(t1-1e-15) ; zm=pos(tt-h); dz=[(x-y)/h*L for x,y in zip(z,zm)]
                if t>=1: z=pos(t1-1e-15)
            return [acb(arb(repr(x.real)),arb(repr(x.imag))) for x in z],[acb(arb(repr(x.real)),arb(repr(x.imag))) for x in dz]
        return f
    return [seg(br[k],br[k+1]) for k in range(3*n)]


def gen_fixed(a,b,side,sgn,rf=0.3):
    """deterministic generator: zeta_a around b (index in BASE or '0'), side offset, orientation."""
    tgt=0 if b=='0' else BASE[b]
    z0=BASE[a]; d=tgt-z0; L=abs(d); e=d/L
    rho=rf*min(1.0,L); stop=tgt-e*rho
    c=(z0+stop)/2+1j*e*side*L; ang0=cmath.phase(stop-tgt)
    def path(u):
        if u<1/3: return bez(z0,c,stop,3*u)
        if u<2/3: return tgt+rho*cmath.exp(1j*(ang0+sgn*2*math.pi*(3*u-1)))
        return bez(z0,c,stop,3*(1-u))
    return a,path
def gen_inf_fixed(a,sgn,R=2.5):
    z0=BASE[a]; ph=cmath.phase(z0)
    def path(u):
        if u<1/3: return z0*(1+(R-1)*3*u)
        if u<2/3: return R*cmath.exp(1j*(ph+sgn*2*math.pi*(3*u-1)))
        return z0*(1+(R-1)*3*(1-u))
    return a,path
def segments_of(gs):
    n=len(gs)
    def pos(t):
        z=list(BASE); k=min(int(t*n),n-1); u=t*n-k
        a,p=gs[k]; z[a]=p(u); return z
    br=[k/(3*n) for k in range(3*n+1)]
    def seg(t0,t1):
        L=t1-t0
        def f(t):
            tt=t0+t*L; h=1e-8*L
            if t<0.5: z=pos(tt); zp=pos(tt+h); dz=[(x-y)/h*L for x,y in zip(zp,z)]
            else:
                z=pos(tt) if t<1 else pos(t1-1e-15); zm=pos(tt-h); dz=[(x-y)/h*L for x,y in zip(z,zm)]
                if t>=1: z=pos(t1-1e-15)
            return [acb(arb(repr(x.real)),arb(repr(x.imag))) for x in z],[acb(arb(repr(x.real)),arb(repr(x.imag))) for x in dz]
        return f
    return [seg(br[k],br[k+1]) for k in range(3*n)]
def fixed_set():
    """a finite list of generator specs (each a 1-letter loop); together they generate the pure braid action."""
    out=[]
    for a in ACT:
        for b in [x for x in ACT if x!=a]+['0']:
            for side in (-0.5,0.0,0.5):
                g=gen_fixed(a,b,side,1)
                if ok_gen(g): out.append(('g',a,b,side))
        out.append(('inf',a))
    return out
def build(spec):
    return gen_fixed(spec[1],spec[2],spec[3],1) if spec[0]=='g' else gen_inf_fixed(spec[1],1)
