# Closure of a defect point under the fibre relations of two cubic right factors g1, g2 on a common P^1.
# g = x + t/(x-x0) + u/(x-x0)^2 (Velu 3-isogeny x-quotient), optionally precomposed with Mobius mu^{-1}.
import numpy as np, itertools, sys
rng=np.random.default_rng(1)
def velu3(a,b):
    # 3-division polynomial 3x^4+6ax^2+12bx-a^2
    xs=np.roots([3,0,6*a,12*b,-a*a]); out=[]
    for x0 in xs:
        t=2*(3*x0**2+a); u=4*(x0**3+a*x0+b); w=u+x0*t
        out.append((x0,t,u,a-5*t,b-7*w))
    return out  # (x0,t,u,A,B)
class G:
    def __init__(s,x0,t,u,mu=None): s.x0,s.t,s.u=x0,t,u; s.mu=mu  # mu=(p,q,r,s): coordinate z = mu(x)
    def tox(s,z):
        if s.mu is None: return z
        p,q,r,ss=s.mu; return (ss*z-q)/(-r*z+p)   # mu^{-1}
    def toz(s,x):
        if s.mu is None: return x
        p,q,r,ss=s.mu; return (p*x+q)/(r*x+ss)
    def val(s,z):
        x=s.tox(z); return x+s.t/(x-s.x0)+s.u/(x-s.x0)**2
    def fibre(s,z):
        v=s.val(z); x0,t,u=s.x0,s.t,s.u
        # (x-v)(x-x0)^2 + t(x-x0) + u = 0
        c=np.polymul([1,-v],np.polymul([1,-x0],[1,-x0])); c=np.polyadd(c,[t,-t*x0+u])
        r=np.roots(c); return [s.toz(x) for x in r]
    def crit(s):
        # derivative zero: 1 - t/(x-x0)^2 - 2u/(x-x0)^3 = 0 -> y=x-x0: y^3 - t y - 2u = 0
        ys=np.roots([1,0,-s.t,-2*s.u]); return [s.toz(y+s.x0) for y in ys]+[s.toz(np.inf) if False else None]
def close(start,gs,cap=400,tol=1e-7):
    pts=[start]; i=0
    def has(z): return any(abs(z-q)<tol*(1+abs(q)) for q in pts)
    crits=[c for g in gs for c in g.crit() if c is not None]
    while i<len(pts) and len(pts)<cap:
        z=pts[i]; i+=1
        for g in gs:
            fb=g.fibre(z)
            # drop critical (double) points: if z is defect, fibre has a double root
            for y in fb:
                if any(abs(y-c)<1e-5*(1+abs(c)) for c in crits if abs(g.val(c)-g.val(z))<1e-6*(1+abs(g.val(z)))): continue
                if not has(y): pts.append(y)
    return len(pts)
def defects(g):
    out=[]
    for c in g.crit():
        if c is None: continue
        fb=g.fibre(c)
        # the fibre point far from c
        far=max(fb,key=lambda y:abs(y-c)); out.append(far)
    return out
a,b=-1.3+0.4j,0.7-0.2j
V=velu3(a,b)
print("case (i) same E, same x-coordinate, T1 != T2 (D1=D2):")
g1=G(*V[0][:3]); g2=G(*V[1][:3])
print([close(d,[g1,g2]) for d in defects(g1)])
print("case (ii) E2 = E1/T1 (isogenous), x-line of E2 identified with common P^1 by identity (D2 != D1):")
x0,t,u,A,B=V[0]; W=velu3(A,B)
for k in range(4):
    g2=G(*W[k][:3]); print(k,[close(d,[g1,g2]) for d in defects(g1)])
print("case (iii) same E, D2 = mu(D1) with generic mu:")
mu=(1.0,0.3+0.1j,0.2-0.4j,1.1)
g2=G(*V[1][:3],mu=mu); print([close(d,[g1,g2]) for d in defects(g1)])
print("case (iv) independent random E2:")
W=velu3(0.9-0.5j,-0.4+1.1j); g2=G(*W[0][:3]); print([close(d,[g1,g2]) for d in defects(g1)])
