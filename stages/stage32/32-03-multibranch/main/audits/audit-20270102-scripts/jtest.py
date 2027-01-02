import subprocess,random,cmath,sys
from fractions import Fraction
from decimal import Decimal,getcontext
getcontext().prec=50
def chain(L):
    L=list(L); ch=[L.pop(0)]
    while L:
        j=min(range(len(L)),key=lambda j:abs(complex(*map(float,L[j]))-complex(*map(float,ch[-1])))); ch.append(L.pop(j))
    return ch
def run(pts):   # pts: list of (re_str, im_str)
    ch=chain(pts)
    out=subprocess.run(['./per'],input=' '.join(a+' '+b for a,b in ch),capture_output=True,text=True).stdout.split('\n')
    det=float(out[0]); co=[Decimal(x) for x in (out[1]+' '+out[2]).split()]
    return det,co
def rat(x,maxd=10**6,tol=Decimal('1e-24')):
    fr=Fraction(x).limit_denominator(maxd)
    return fr if abs(Decimal(fr.numerator)/Decimal(fr.denominator)-x)<tol*(1+abs(x)) else None
def verdict(pts):
    det,co=run(pts)
    r=[rat(c) for c in co]
    return det, all(x is not None for x in r), r
if __name__=='__main__':
    def s(z): return (repr(z.real),repr(z.imag))
    import numpy as np
    # controls with exact-ish numbers from a high-precision string source: use double inputs (controls only need ~16 digits -> tol loosened)
    def L_of(a,b,c): return [s(sg*cmath.sqrt(x)) for x in (a,b,c) for sg in (1,-1)]
    print('GEN', verdict([s(complex(random.random(),random.random())) for _ in range(6)])[:2])
