import math, numpy as np
def mink(a,b): return -a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def dist(a,b): return math.acosh(max(1.0,-mink(a,b)))
L = math.acosh((math.cos(math.pi/4)+math.cos(math.pi/4)**2)/math.sin(math.pi/4)**2)
def pt(r,th): return np.array([math.cosh(r), math.sinh(r)*math.cos(th), math.sinh(r)*math.sin(th)])
# equilateral triangle centred at origin with circumradius R chosen so side = L
R = math.acosh(1/(math.tan(math.pi/8)*math.tan(math.pi/3)))
V = [pt(R, 2*math.pi*i/3) for i in range(3)]
print("L",L,"side",dist(V[0],V[1]),"R_c",R)
def norm(p): return p/math.sqrt(-mink(p,p))
def mid(a,b): return norm(a+b)
O = np.array([1.,0,0]); m01 = mid(V[0],V[1]); m02 = mid(V[0],V[2])
def angle(at,p,q):
    # tangent vectors at 'at'
    def tang(x): return x + mink(at,x)*at
    u,v = tang(p),tang(q); return math.acos(mink(u,v)/math.sqrt(mink(u,u)*mink(v,v)))
angs = [angle(V[0],m01,m02), angle(m01,V[0],O), angle(O,m01,m02), angle(m02,O,V[0])]
print("kite angles",angs,"area",2*math.pi-sum(angs),"pi/12",math.pi/12)
print("dist v->O",dist(V[0],O),"v->mid",dist(V[0],m01),"l/2",L/2)
# max distance from v over kite (sample convex combos in Klein model)
K=lambda p: p[1:]/p[0]
best=0
for s in np.linspace(0,1,201):
  for t in np.linspace(0,1,201):
    a=K(m01)*(1-s)+K(O)*s; b=K(m02)*(1-s)+K(O)*s
    q=a*(1-t)+b*t; P=np.array([1,q[0],q[1]])/math.sqrt(1-q@q)
    best=max(best,dist(V[0],P))
print("max dist over kite",best)
print("8 kites",8*math.pi/12,"disc 2pi(cosh(l/2)-1)",2*math.pi*(math.cosh(L/2)-1))
