# Independent check of kite W(x): closed form via  int cos/sqrt(cos^2-t^2) = asin(sin th/sqrt(1-t^2)),
# plus 2D Monte Carlo in the Poincare disk (different method), plus direct geometry check rmax(pi/8)=Rc.
import math, random
pi=math.pi; L=math.acosh(1+math.sqrt(2)); Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
SIG=math.sqrt(1+(pi/L)**2); c=1/SIG; t=math.tanh(L/2); q=math.sqrt(1-t*t)
def rmax(th): return math.atanh(t/math.cos(th))
def Wcf(x):
    # half kite: theta in [0,pi/8]; area pi/24
    if x>=Rc: return 1.0
    if x<=L/2: return (math.cosh(x)-1)*(pi/8)/(pi/24)
    thx=math.acos(t/math.tanh(x))          # rmax(thx)=x ; for th>thx, rmax<x? no: rmax increasing in th
    # rmax increases with theta: for th<thx rmax<x -> use cosh(rmax); for th>thx use cosh x
    I1=math.asin(math.sin(thx)/q)-0.0 - thx   # int_0^thx (cosh rmax -1)
    I2=(math.cosh(x)-1)*(pi/8-thx)
    return (I1+I2)/(pi/24)
def Wmid(x,n=20000):
    s=0; h=(pi/8)/n
    for i in range(n):
        th=(i+.5)*h; s+=(math.cosh(min(x,rmax(th)))-1)*h
    return s/(pi/24)
def Wmc(x,N=2000000,seed=1):
    # sample uniformly (hyperbolic area) in polar sector theta in[0,pi/8], r<=Rc ; accept if inside half-kite
    rnd=random.Random(seed); inK=0; inB=0
    cmax=math.cosh(Rc)
    for _ in range(N):
        th=rnd.random()*pi/8; r=math.acosh(1+rnd.random()*(cmax-1))
        # inside half kite <=> beyond? kite boundary: perpendicular bisector line at distance L/2 along th=0
        # point (r,th): its projection onto the th=0 axis: tanh(proj)=tanh(r)cos(th); inside iff proj<=L/2
        if math.tanh(r)*math.cos(th)<=t:
            inK+=1
            if r<=x: inB+=1
    return inB/inK, inK/N*(pi/8)*(cmax-1)
print("rmax(pi/8)=%.12f Rc=%.12f"%(rmax(pi/8),Rc))
print("half-kite area closed form %.12f vs pi/24 %.12f"%((math.asin(math.sin(pi/8)/q)-pi/8),pi/24))
for tau in (0.0,0.005,0.01,0.015,0.02,0.05):
    x=Rc-tau; print("tau=%.3f W_cf=%.10f W_mid=%.10f ratio=%.8f  fac=e^{-c tau}/(0.9999W)=%.6f"%(tau,Wcf(x),Wmid(x),Wmid(x)/Wcf(x),math.exp(-c*tau)/(0.9999*Wcf(x))))
w,a=Wmc(Rc-0.015); print("MC W(Rc-0.015)=%.5f (+-%.5f)  MC half-kite area %.5f"%(w,math.sqrt(w*(1-w)/1.9e6),a))
