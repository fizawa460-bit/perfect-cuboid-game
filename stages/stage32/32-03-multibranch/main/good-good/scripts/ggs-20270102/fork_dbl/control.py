# controls: (1) D_e formula vs direct numeric discriminant; (2) planted common factor survives strip_cyclo
import numpy as np, random
from cover import *
# (1) numeric check of Dcond formula with complex numbers
def Dnum(Pr,Qr,e):
    P=np.poly(Pr); Q=np.poly(Qr)          # high->low
    G=np.polyval(Q,e)*P-np.polyval(P,e)*Q
    q,r=np.polydiv(G,np.array([1,-e]))
    a,b,c=q
    return b*b-4*a*c, abs(r[-1])
random.seed(1)
Pr=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(3)]
Qr=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(3)]
e=complex(0.3,-0.7)
d1,res=Dnum(Pr,Qr,e)
# formula with ed=1: cubic coefficients g_j of W^j (Z=1): g = Qe*P - Pe*Q
P=np.poly(Pr)[::-1]; Q=np.poly(Qr)[::-1]
Pe=np.polyval(P[::-1],e); Qe=np.polyval(Q[::-1],e)
g=Qe*P-Pe*Q
# homogeneous roots (num=r, den=1): linear forms W - r Z -> coefficient sign conventions match formcoef? formcoef uses (den W - num Z) = (W - r Z): same monic
g0,g1,g2,g3=g
en,ed=e,1
Bb=ed*g2+en*g3
D=Bb*Bb-4*g3*(ed*ed*g1+en*Bb)
# quotient leading coeff a=g3 (monic-scaled); direct d1 uses q from G (high->low) which equals same scaling
print('formula',D,' direct',d1,' ratio',D/d1, 'residual',res)
# (2) planted factor
F=PF(67108859)
h=F.norm([1,-3,1])     # mu^2-3mu+1, not cyclotomic
cyc=F.norm(cyclo_int(12))
a=F.mul(F.mul(h,cyc),F.norm([random.randrange(F.p) for _ in range(40)]))
b=F.mul(F.mul(h,cyc),F.norm([random.randrange(F.p) for _ in range(50)]))
g=gcdall(F,[a,b]); r,cy=strip_cyclo(F,g)
print('planted: rest degree',len(r)-1,'cyclo',cy)
