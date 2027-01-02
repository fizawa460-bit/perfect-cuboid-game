# Theorem B check: for beta=2^(1/M), N(beta-1)=(-1)^M(1-2), N(beta+1)=(-1)^M((-1)^M-2): units iff as claimed
from math import lcm
for m in (1,2,3,4):
    N=2*lcm(*range(1,4*m+2)); bad=[]
    ev=[a for a in range(2,8*m+1,2)]; od=[a for a in range(1,4*m+2,2)]
    for a in ev+od:
        assert N%a==0; M=N//a
        nm=(-1)**M*(1-2)
        if abs(nm)!=1: bad.append(('minus',a))
    for a in od:
        M=N//a; npl=(-1)**M*((-1)**M-2)
        if abs(npl)!=1: bad.append(('plus',a))
    print('m',m,'N',N,'non-units',bad)
