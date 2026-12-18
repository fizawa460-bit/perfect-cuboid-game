# W(x) = fraction of a kite (vertex angle pi/4 of the equilateral pi/4 triangle) within hyperbolic distance x of its vertex v.
import math
pi=math.pi; L=math.acosh(1+math.sqrt(2)); Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
SIG=math.sqrt(1+(pi/L)**2); c=1/SIG; thl=math.tanh(L/2)
def rmax(th): return math.atanh(thl/math.cos(th))      # half kite, th in [0,pi/8]
def W(x,n=20000):
    s=0.0; h=(pi/8)/n
    for i in range(n):
        th=(i+0.5)*h; s+=(math.cosh(min(x,rmax(th)))-1)*h
    return s/(pi/24)
if __name__=='__main__':
    print("Rc=%.6f rmax(pi/8)=%.6f W(Rc)=%.8f (midpoint rule)"%(Rc,rmax(pi/8),W(Rc)))
    best=(1,0)
    for k in range(0,401):
        tau=k*0.001; f=math.exp(-c*tau)/W(Rc-tau,4000)
        if f<best[0]: best=(f,tau)
    print("best factor e^{-c tau}/W(Rc-tau) = %.6f at tau=%.3f  (log10 gain %.4f)"%(best[0],best[1],-math.log10(best[0])))
    for tau in (0.02,0.05,0.08,0.1,0.15,0.2): print(tau, "W=%.6f"%W(Rc-tau,4000), "f=%.6f"%(math.exp(-c*tau)/W(Rc-tau,4000)))
