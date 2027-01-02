# Rigorous complex disk (midpoint-radius) arithmetic in float64.
# Every op returns a disk containing all exact results for inputs in the input disks,
# with float rounding errors bounded by u=2^-52 (twice the unit roundoff) and all radii inflated by SAFE.
import numpy as np
u=2.0**-52; SAFE=1+1e-13; TINY=1e-300
class D:
    __slots__=('c','r')
    def __init__(s,c,r=0.0):
        s.c=np.asarray(c,dtype=complex); s.r=np.broadcast_to(np.asarray(r,dtype=float),s.c.shape).copy()
    @staticmethod
    def w(x): return x if isinstance(x,D) else D(x,0.0)
    def __add__(a,b):
        b=D.w(b); c=a.c+b.c; return D(c,(a.r+b.r+u*np.abs(c))*SAFE+TINY)
    __radd__=__add__
    def __neg__(a): return D(-a.c,a.r)
    def __sub__(a,b): return a+(-D.w(b))
    def __rsub__(a,b): return D.w(b)+(-a)
    def __mul__(a,b):
        b=D.w(b); c=a.c*b.c; A=np.abs(a.c); B=np.abs(b.c)
        return D(c,(A*b.r+a.r*B+a.r*b.r+4*u*A*B)*SAFE+TINY)
    __rmul__=__mul__
    def inv(a):
        A=np.abs(a.c)
        if np.any(A<=a.r*(1+1e-12)): raise ZeroDivisionError('disk contains 0')
        den=A*A-a.r*a.r
        c=np.conj(a.c)/den
        denlo=A*A*(1-8*u)-a.r*a.r*(1+8*u)
        return D(c,(a.r/denlo+16*u*np.abs(c))*SAFE+TINY)
    def __truediv__(a,b): return a*D.w(b).inv()
    def __rtruediv__(a,b): return D.w(b)*a.inv()
    def __getitem__(s,k): return D(s.c[k],s.r[k])
    def __setitem__(s,k,v): v=D.w(v); s.c[k]=v.c; s.r[k]=v.r
    @property
    def shape(s): return s.c.shape
    def sum(s,axis=None):
        c=s.c.sum(axis=axis); n=s.c.size if axis is None else s.c.shape[axis]
        return D(c,(s.r.sum(axis=axis)+2*(n+2)*u*np.abs(s.c).sum(axis=axis))*SAFE+TINY)
    def absnorm(s):   # f(z)=z/(1+|z|): Lipschitz const <= 1/(1+rho0) on the convex set {|z|>=rho0}; disk D(c,r) lies in |z|>=|c|-r
        A=np.abs(s.c); c=s.c/(1+A); lo=np.maximum(0.0,A-s.r)*(1-4*u)
        return D(c,(s.r/(1+lo)+4*u*np.abs(c))*SAFE+TINY)
def disjoint(a,b):  # certified disjointness of disks (broadcast)
    return np.abs(a.c-b.c)*(1-4*u) > (a.r+b.r)*SAFE
def stack(ds,axis=0): return D(np.stack([d.c for d in ds],axis),np.stack([d.r for d in ds],axis))
def matvec_rad(Rm,Dm):  # |R| @ radius-type bound helper: returns center R@Dm.c and radius bound
    n=Rm.shape[1]; gam=4*(n+4)*u
    c=Rm@Dm.c; aR=np.abs(Rm)
    r=(aR@Dm.r+gam*(aR@np.abs(Dm.c)))*SAFE*(1+4*(n+4)*u)+TINY
    return D(c,r)
