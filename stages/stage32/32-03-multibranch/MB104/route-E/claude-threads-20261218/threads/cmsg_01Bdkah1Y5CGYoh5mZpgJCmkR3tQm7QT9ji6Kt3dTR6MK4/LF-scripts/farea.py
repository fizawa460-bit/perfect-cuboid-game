import numpy as np, math, sys
from hyp import *
from hull2 import build, excess
x=float(sys.argv[1]); LQ=int(sys.argv[2]); fn=sys.argv[3] if len(sys.argv)>3 else "cfg.npy"
P=list(np.load(fn)); q=np.array([0,0,1.])
H=[halfturn(p) for p in P]; M=np.eye(3)
for h in H: M=M@h
A,B,ell=axis(M)
Qn=np.array([W@q for W in build(P,LQ)])
# normal direction at axis point: build frame
def frame(t):
    z=axis_point(A,B,t)
    dz=(axis_point(A,B,t+1e-6)-axis_point(A,B,t-1e-6))/2e-6
    # normal n: <n,z>=0,<n,dz>=0, <n,n>=1
    J=np.diag([1,1,-1.])
    nvec=J@np.cross(z,dz)
    nvec=nvec/math.sqrt(mink(nvec,nvec))
    return z,nvec
# decide CH side: side containing q's orbit mostly -> use cone points side
z0,n0=frame(0.0)
s=np.mean([np.sign(mink(n0,p)) for p in P])
sgn=1 if s>0 else -1
NT=1500; NU=400; area=0; umax=0
for i in range(NT):
    t=-ell/2+ell*(i+0.5)/NT
    z,nv=frame(t); nv=sgn*nv
    u=0; du=0.002
    while True:
        w=math.cosh(u)*z+math.sinh(u)*nv
        if excess(w,Qn,x)<=0: break
        area+=math.cosh(u)*du*ell/NT; u+=du
        if u>5: break
    umax=max(umax,u)
print("x=%.2f transl=%.3f funnel area per period=%.4f  max depth u=%.3f  2pi sinh x=%.2f"%(x,ell,area,umax,2*math.pi*math.sinh(x)))
