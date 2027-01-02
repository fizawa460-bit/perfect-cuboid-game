# Rigorous multiprecision complex disk arithmetic: centre = Gaussian fixed-point integers at scale 2^-P,
# radius = Python float upper bound. Every fixed-point rounding (<= 2^-P per component) and every float
# rounding in the radius formula is absorbed (radius formulas multiplied by SF=1+1e-13, plus EPS=2^-(P-3)).
import math
P=240; ONE=1<<P; EPS=2.0**-(P-3); SF=1+1e-13
def _abs_up(re,im):   # upper bound of |re+i im| / 2^P as float
    a=math.hypot(re/ONE if abs(re)<1<<(P+900) else float('inf'), im/ONE)
    return a*(1+1e-14)+1e-300
def _abs_lo(re,im):
    a=math.hypot(re/ONE, im/ONE)
    return a*(1-1e-14)
class X:
    __slots__=('re','im','r')
    def __init__(s,re,im,r=0.0): s.re=re; s.im=im; s.r=r
    @staticmethod
    def of(z,r=0.0):   # exact conversion of a Python complex/float (binary) -> fixed point, rounding absorbed in r
        z=complex(z); re=round(z.real*ONE) if z.real==z.real else 0; im=round(z.imag*ONE)
        # float*2^P is exact (power of two scaling) unless overflow; round() of an exact binary value with
        # fractional part only if |z|<2^-P-ish: absorb 1 unit
        return X(int(re),int(im),r+EPS)
    def __add__(a,b):
        if not isinstance(b,X): b=X.of(b)
        return X(a.re+b.re,a.im+b.im,(a.r+b.r)*SF)
    __radd__=__add__
    def __neg__(a): return X(-a.re,-a.im,a.r)
    def __sub__(a,b):
        if not isinstance(b,X): b=X.of(b)
        return X(a.re-b.re,a.im-b.im,(a.r+b.r)*SF)
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if isinstance(b,int):   # exact small integer scaling
            return X(a.re*b,a.im*b,a.r*abs(b)*SF)
        if not isinstance(b,X): b=X.of(b)
        re=(a.re*b.re-a.im*b.im)>>P; im=(a.re*b.im+a.im*b.re)>>P   # floor: error < 1 unit each
        A=_abs_up(a.re,a.im); B=_abs_up(b.re,b.im)
        return X(re,im,(A*b.r+a.r*B+a.r*b.r)*SF+2*EPS)
    __rmul__=__mul__
    def mulj(a):  # multiply by i exactly
        return X(-a.im,a.re,a.r)
    def inv(a):
        lo=_abs_lo(a.re,a.im)
        if not lo>a.r*(1+1e-12): raise ZeroDivisionError
        n2=a.re*a.re+a.im*a.im   # scale 2^2P
        re=(a.re<<(2*P))//n2; im=(-a.im<<(2*P))//n2   # 1/c at scale 2^P, error < 1 unit each
        return X(re,im,(a.r/((lo-a.r)*lo))*SF+2*EPS)
    def __truediv__(a,b):
        if not isinstance(b,X): b=X.of(b)
        return a*b.inv()
    def c(s): return complex(s.re/ONE,s.im/ONE)
    def absup(s): return _abs_up(s.re,s.im)+s.r
    def err_to_double(s):   # returns (complex double centre, radius bound) enclosing the disk
        z=s.c(); dre=abs(s.re-int(round(z.real*ONE))); dim=abs(s.im-int(round(z.imag*ONE)))
        return z,(math.hypot(dre/ONE,dim/ONE)*(1+1e-14)+s.r)*SF+1e-300
def disjointX(a,b):
    d=_abs_lo(a.re-b.re,a.im-b.im); return d>(a.r+b.r)*SF
