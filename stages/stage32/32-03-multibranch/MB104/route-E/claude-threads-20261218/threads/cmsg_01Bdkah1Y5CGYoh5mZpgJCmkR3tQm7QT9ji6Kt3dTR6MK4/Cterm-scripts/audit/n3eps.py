# independent: N3 Koebe/Goluzin condition (old S and S^(4)) + side conditions; C0 / face / edge thresholds
import math
pi=math.pi; L=math.acosh(1+math.sqrt(2)); Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
d=2.448452; R=math.tanh(d/4); RG=math.tanh(0.5)
def dl(x,t): return t*(1-x*x)/(1-t*x)
def width(r,eps,new):
    t=math.tanh(eps/2); de=dl(r,t); x=r+de
    if de>=r or x>=R: return 9
    return math.asin(de/r)+de*(2*x**3/(R**4-x**4) if new else 2/(R-x))
def maxdl(lo,hi,t):
    xs=(1-math.sqrt(1-t*t))/t
    return dl(xs,t) if lo<=xs<=hi else (dl(lo,t) if lo>xs else dl(hi,t))
def cauchy(r,eps,n=4000):
    t=math.tanh(eps/2); return min(maxdl(abs(r-(RG-r)*i/n),r+(RG-r)*i/n,t)/((RG-r)*i/n) for i in range(1,n))
def epsmax(new):
    best=(0,0)
    for i in range(1,2001):
        r=0.45*i/2000; lo,hi=0,1
        for _ in range(50):
            m=(lo+hi)/2; lo,hi=((m,hi) if width(r,m,new)<pi/4 else (lo,m))
        if lo>best[0]: best=(lo,r)
    return best
def thr_euc(r,th):
    rho=math.tanh(r/2); ch=2*rho*math.sin(th/2); lo,hi=0,1
    for _ in range(100):
        m=(lo+hi)/2; t=math.tanh(m/2); lo,hi=((m,hi) if t*(1-rho*rho)/(1-t*rho)<ch else (lo,m))
    return lo
print("C0 limit 1-l/2 = %.6f"%(1-L/2))
print("face centre: hyperbolic %.5f, Euclidean Rouche %.5f"%(2*math.asinh(math.sinh(1-Rc)*math.sin(pi/3)),thr_euc(1-Rc,2*pi/3)))
print("edge midpoint: %.5f"%thr_euc(1-L/2,pi))
for new in (False,True):
    e,r=epsmax(new); t=math.tanh(e/2)
    print("N3 new=%s eps_max %.5f r=%.4f | 2atanh r %.3f cauchy %.3f r+delta %.4f<R %.4f"%(new,e,r,2*math.atanh(r),cauchy(r,e),r+dl(r,t),R))
for e in (0.235,0.2357):
    t=math.tanh(e/2); r=0.28
    print("eps %.4f r=0.28: bound %.4f<%.4f cauchy %.3f 2atanh %.3f r+d %.4f"%(e,width(r,e,True),pi/4,cauchy(r,e),2*math.atanh(r),r+dl(r,t)))
