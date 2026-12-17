# sensitivity (hypothetical): all y-weights scaled by s (e.g. 5/6 if the (2,3,2,3) circle were excluded in shells)
import shellsK as K, math
from renewal import make_u
for s in (5/6, 1/2):
    KN={n:v*s for n,v in K.KN.items()}; K.U=make_u(KN); KF=K.KF*s
    b=K.bound(7,5.5,SDY=1+KF,refined=True,useU=True,KF=KF,lam=K.rate(KN))
    print("scale %.3f: lambda=%.4f  C'' %.2f"%(s,K.rate(KN),b[0]),flush=True)
