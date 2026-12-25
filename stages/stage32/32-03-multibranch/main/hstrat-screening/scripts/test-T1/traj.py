# Trace straight-line trajectories of the flat structure of Bolza (q = dx^2/(x(x^4-1)) on P^1)
# direction phi: q(v) in e^{2i phi} R_{>0}.  Start at a simple pole a, end near another singular point.
import numpy as np, sys, cmath, math
B=[0,1,1j,-1,-1j]
def F(x): return x*(x**4-1)
def trace(a,phi,h=2e-4,maxlen=40.0,sgn=1):
    c=5*a**4-1 if a!=0 else -1
    d=cmath.exp(1j*(2*phi+cmath.phase(c)))*sgn
    x=a+1e-6*d; v=d; L=0.0; pts=[a,x]
    def vel(x,v):
        w=cmath.exp(1j*phi)*cmath.sqrt(F(x))
        if (w*v.conjugate()).real<0: w=-w
        return w/abs(w)
    while L<maxlen:
        k1=vel(x,v); k2=vel(x+h/2*k1,k1); k3=vel(x+h/2*k2,k2); k4=vel(x+h*k3,k3)
        vn=(k1+2*k2+2*k3+k4); vn/=abs(vn)
        x=x+h*vn; v=vn; L+=h; pts.append(x)
        if abs(x)>1e3: return pts,'inf'
        for b in B:
            if b!=a and abs(x-b)<3e-3: return pts,b
        if abs(x-a)<3e-3 and L>0.1: return pts,a
    return pts,'?'
def flatlen(pts):
    s=0
    for u,w in zip(pts[:-1],pts[1:]):
        m=(u+w)/2; s+=abs(w-u)/math.sqrt(abs(F(m)))
    return s
if __name__=='__main__':
    for (a,phi,sg) in [(1j,0,1),(1j,0,-1),(-1,0,1),(-1,0,-1),(1,0,1),(1,0,-1)]:
        pts,end=trace(a,phi,sgn=sg)
        reals=[ (p.real) for p,q in zip(pts[:-1],pts[1:]) if (p.imag>0)!=(q.imag>0)]
        print('phi=0 start',a,'sgn',sg,'end',end,'real-axis crossings',[round(r,4) for r in reals],'flat length %.6f'%flatlen(pts))
    ph=5*math.pi/8
    for a in [1,1j,-1,-1j]:
      for sg in [1,-1]:
        pts,end=trace(a,ph,sgn=sg)
        # record winding info: crossings of real and imaginary axes
        rc=[round(p.real,3) for p,q in zip(pts[:-1],pts[1:]) if (p.imag>0)!=(q.imag>0)]
        ic=[round(p.imag,3) for p,q in zip(pts[:-1],pts[1:]) if (p.real>0)!=(q.real>0)]
        print('phi=5pi/8 start',a,'sgn',sg,'end',end,'Re-axis cross',rc,'Im-axis cross',ic,'flat %.6f'%flatlen(pts))
