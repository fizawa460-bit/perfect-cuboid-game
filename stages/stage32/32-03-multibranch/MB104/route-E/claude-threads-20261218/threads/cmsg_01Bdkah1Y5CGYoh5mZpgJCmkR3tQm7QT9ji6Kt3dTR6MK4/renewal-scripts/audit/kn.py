import chk, math
from chk import *
def b2(Tmin,**kw):
    best=None; T=Tmin
    while T<60:
        v=fp(T,3,1.5,0.0,2/3)
        if v and (best is None or v[0]<best[0]): best=(v[0],T)
        T+=0.005
    return math.log10(best[0]),best[1]
print("R0=%.4f Rseed=%.4f"%(S.ch['R0'],S.ch['R0']-1.5286))
print("K_near with T >= Rseed+4.8969: %.3f T*=%.2f"%b2(S.ch['R0']-1.5286+4.8969))
