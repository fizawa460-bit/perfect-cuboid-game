import math, random
L=math.acosh(1+math.sqrt(2)); rng=random.Random(99)
def mink(x,y): return x[0]*y[0]-x[1]*y[1]-x[2]*y[2]
def d(x,y): return math.acosh(max(1.0,mink(x,y)))
def pt(r,a): return (math.cosh(r),math.sinh(r)*math.cos(a),math.sinh(r)*math.sin(a))
worst=9; cnt=0; p=(1.0,0.0,0.0); tight=None
for _ in range(300000):
    r=1+rng.random()*14
    r1=r+rng.random()*rng.random()*1.6; a1=rng.random()*6.283
    r2=r+rng.random()*rng.random()*1.6
    c=(math.cosh(r1)*math.cosh(r2)-math.cosh(L))/(math.sinh(r1)*math.sinh(r2))
    if abs(c)>1: continue
    a2=a1+rng.choice([-1,1])*math.acos(c)
    v=pt(r1,a1); w=pt(r2,a2)
    dvw=d(v,w)
    if abs(dvw-L)>1e-7: continue
    cnt+=1
    mm=min(d(tuple((math.sinh((1-k/400)*dvw)*v[i]+math.sinh(k/400*dvw)*w[i])/math.sinh(dvw) for i in range(3)),p) for k in range(401))
    bound=math.acosh(math.cosh(r)/math.cosh(L/2))
    if mm-bound<worst: worst=mm-bound; tight=(r,r1,r2)
print("samples",cnt,"min(min_edge d - acosh(cosh r/cosh(l/2))) =",worst,"at",tight)
h=math.asinh(math.sinh(L)*math.sin(math.pi/4)); print("h=%.4f  l/2=%.4f  sup delta(r>=5)=%.4f"%(h,L/2,5-math.acosh(math.cosh(5)/math.cosh(L/2))))
