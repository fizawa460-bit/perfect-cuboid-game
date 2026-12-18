# a_s(r): area of {x in cell(v): d_model(v,x) < r} for a smooth vertex of the {3,8} tiling (side ELL),
# cell = 8 kites = 16 right triangles (angle pi/8 at v, leg ELL/2 to the edge midpoint, hypotenuse Rc).
# polar coords at v: theta in [0,pi/8], far side = line through the edge midpoint perpendicular to the edge:
#   tanh(rho_max(theta)) * cos(theta) = tanh(ELL/2).   area element (cosh rho - 1) dtheta after radial integration.
import math
pi=math.pi
ELL=math.acosh(1+math.sqrt(2)); Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
def rho_max(th): return math.atanh(math.tanh(ELL/2)/math.cos(th))
def a_s(r,n=20000):
    h=(pi/8)/n; s=0.0
    for i in range(n):
        th=(i+0.5)*h; s+=math.cosh(min(r,rho_max(th)))-1
    return 16*s*h
if __name__=='__main__':
    print("ELL/2=%.6f Rc=%.6f rho_max(pi/8)=%.6f"%(ELL/2,Rc,rho_max(pi/8)))
    print("a_s(ELL/2)=%.6f  2*pi*q0=%.6f"%(a_s(ELL/2),2*pi*(math.cosh(ELL/2)-1)))
    print("a_s(Rc)=%.6f  2pi/3=%.6f"%(a_s(Rc),2*pi/3))
    best=None
    for k in range(0,101):
        r=ELL/2+(Rc-ELL/2)*k/100; v=math.exp(r)/a_s(r)
        if best is None or v<best[0]: best=(v,r)
        if k%10==0: print("r=%.4f a_s=%.6f e^r/a_s=%.6f"%(r,a_s(r),v))
    print("best",best)
