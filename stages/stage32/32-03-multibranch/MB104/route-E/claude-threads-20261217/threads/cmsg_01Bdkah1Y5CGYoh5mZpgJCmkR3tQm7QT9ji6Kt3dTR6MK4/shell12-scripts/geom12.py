# Geometric constants for the face lemma (sub-shell12, Lemma F), regular {3,8} tiling of H^2 (the orbifold cover).
#  delta(r) := r - arccosh(cosh r / cosh(l/2)): on an edge whose endpoints are at distance >= r from a point p,
#  every point is at distance >= r - delta(r) from p (cosh d is a convex combination along a geodesic:
#  cosh d(x_t,p) = [sinh((1-t)l) cosh d_0 + sinh(tl) cosh d_1]/sinh l >= cosh r * 2 sinh(l/2)/sinh l).
#  h := distance from a vertex to any edge not incident to it = altitude of the (pi/4)-equilateral triangle
#  (the closed star is convex: link angles 2*pi/4 < pi), sinh h = sinh l sin(pi/4).
import math, random
CH=1+math.sqrt(2); L=math.acosh(CH)
h=math.asinh(math.sinh(L)*math.sin(math.pi/4))
dmax=max(r-math.acosh(math.cosh(r)/math.cosh(L/2)) for r in [1.0+0.01*i for i in range(5000)])
d5=5-math.acosh(math.cosh(5)/math.cosh(L/2))
print("l=%.5f  h=%.5f  sup_{r>=1} delta(r)=%.5f, delta(5)=%.5f (limit log cosh(l/2)=%.5f)  margin h-delta=%.3f"%(L,h,dmax,d5,math.log(math.cosh(L/2)),h-dmax))
# numerical check of the edge estimate in the hyperboloid model
def pt(d,a): return (math.cosh(d), math.sinh(d)*math.cos(a), math.sinh(d)*math.sin(a))
def dist(x,y): return math.acosh(max(1.0, x[0]*y[0]-x[1]*y[1]-x[2]*y[2]))
def along(x,y,t):
    d=dist(x,y); a=math.sinh((1-t)*d)/math.sinh(d); b=math.sinh(t*d)/math.sinh(d)
    return tuple(a*x[i]+b*y[i] for i in range(3))
rng=random.Random(2); worst=9
for _ in range(100000):
    r=5+rng.random()*7; p=pt(0,0)
    v=pt(r+rng.random()*2, rng.random()*6.3)
    # w at distance l from v, keep only if d(w,p) >= r
    a=rng.random()*6.3
    # build w by moving from v: use a point at distance l in random direction (via midpoint trick on random far point)
    q=pt(r+5, rng.random()*6.3); dq=dist(v,q); w=along(v,q,L/dq)
    if dist(w,p)<r: continue
    m=min(dist(along(v,w,k/200),p) for k in range(201))
    worst=min(worst, m-(r-(r-math.acosh(math.cosh(r)/math.cosh(L/2)))))
print("edge estimate: min over samples of [min_edge d(.,p) - (r - delta(r))] = %.2e (>= 0 expected)"%worst)
