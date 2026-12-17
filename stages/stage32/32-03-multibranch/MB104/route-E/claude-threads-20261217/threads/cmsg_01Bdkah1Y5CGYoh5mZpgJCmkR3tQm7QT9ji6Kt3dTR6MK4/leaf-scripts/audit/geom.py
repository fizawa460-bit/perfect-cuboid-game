# Independent numeric checks of the neck & collar lemmas (sub-leaf items 2-3).
import math, random
L = math.acosh(1+math.sqrt(2)); L0 = 2*L; al = 2*math.pi/L0
gd = lambda x: 2*math.atan(math.tanh(x/2))
# hyperboloid model: Fermi point on geodesic axis x-direction
def fermi(t,u): return (math.cosh(u)*math.cosh(t), math.cosh(u)*math.sinh(t), math.sinh(u))
def dist(p,q): return math.acosh(max(1.0, p[0]*q[0]-p[1]*q[1]-p[2]*q[2]))
random.seed(1); worst=0
for _ in range(100000):
    t1,t2,u=random.uniform(-5,5),random.uniform(-5,5),random.uniform(0,6)
    d=dist(fermi(t1,0),fermi(t2,u)); worst=max(worst,abs(math.cosh(d)-math.cosh(t2-t1)*math.cosh(u))/math.cosh(d))
print("cosh d = cosh dt cosh u : max rel err %.2e"%worst)
# length element: metric du^2+cosh^2u dt^2 check via small steps
p=fermi(0.3,1.7); q=fermi(0.3+1e-6,1.7); print("ds/dt at u=1.7: %.6f vs cosh u %.6f"%(dist(p,q)/1e-6, math.cosh(1.7)))
# bump integral: int_{-a}^{a} cosh b(t) dt, cosh b = cosh u0/cosh t
def bumpint(u0,a,n=20000):
    h=2*a/n; return sum(math.cosh(u0)/math.cosh(-a+(i+.5)*h) for i in range(n))*h
for u0,a in [(1.0,1.0),(1.8,L),(3,1.2)]:
    print("bump int u0=%.2f a=%.3f: %.6f vs 2gd(a)cosh u0 %.6f"%(u0,a,bumpint(u0,a),2*gd(a)*math.cosh(u0)))
print("2gd(l)=%.4f 4gd(l/2)=%.4f 2gd(4.7)=%.4f"%(2*gd(L),4*gd(L/2),2*gd(4.7)))
# u*: coast <= k edges
def cm(u): return 2*gd(min(u,L))*math.cosh(u)
def bis(f,lo,hi):
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)>0: hi=m
        else: lo=m
    return (lo+hi)/2
us={k:bis(lambda u: cm(u)-k*L,1e-9,10) for k in range(2,7)}
print("u*:",{k:round(v,4) for k,v in us.items()})
# m=2: wrap case R>d gives 4gd(d/2)coshR (d>=l); else 2gd(R)coshR; min over d>=l at R>=4.7
R=4.7; print("m=2 min const over d in [l,inf): %.4f"%min((4*gd(d/2) if R>d else 2*gd(R)) for d in [L+0.001*i for i in range(20000)]))
# t*: cosh t + al sinh t = 2
ts=bis(lambda t: math.cosh(t)+al*math.sinh(t)-2,0,2); print("t*=%.5f  2/(2-cosh t*)=%.4f"%(ts,2/(2-math.cosh(ts))))
# m_W=1 inequality pi <= A + al*L with A>=pi(cosh t-1), L>=pi sinh t (Bol-Fiala on double cover)
for t in (ts, ts+0.01, 1.0): print(" t=%.4f: pi(cosh-1)+al*pi*sinh - pi = %.4f"%(t, math.pi*(math.cosh(t)-1)+al*math.pi*math.sinh(t)-math.pi))
# Bol-Fiala from area: (2L)^2 >= 4pi(2A)+(2A)^2 with 2A = 2pi(cosh t -1) -> 2L >= 2pi sinh t
t=0.7; A2=2*math.pi*(math.cosh(t)-1); print("BF check: sqrt(4piA+A^2)=%.6f vs 2pi sinh t=%.6f"%(math.sqrt(4*math.pi*A2+A2*A2),2*math.pi*math.sinh(t)))
# E closed form vs quadrature
I=lambda x:(al*x-math.log(al*math.cosh(x)+math.sinh(x))+math.log(al))/(al*al-1)
def Iq(x,n=200000):
    h=x/n; return sum(h/(al+math.tanh((i+.5)*h)) for i in range(n))
for x in (5,10,15): print("E(%d): closed %.4f quad %.4f"%(x,math.exp(I(x)),math.exp(Iq(x))))
# Groenwall check: solve (A+2pi)' = (A+2pi)/(al+tanh v), compare
