# independent checks for sub-fw (no import of combo_fw / kite_area)
import math,random
pi=math.pi
ELL=math.acosh(1+math.sqrt(2)); Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
# (1) a_s(r) by Monte Carlo on the hyperboloid-free Poincare disk model of one right triangle (v at 0)
#     triangle: angle pi/8 at v, leg ELL/2 along the x-axis, right angle at the edge midpoint m.
def dist0(x,y):  # hyperbolic distance from origin in the Poincare disk
    r=math.hypot(x,y); return 2*math.atanh(r)
tm=math.tanh(ELL/4)              # Euclid. radius of m
# far side: geodesic through m perpendicular to the x-axis = circle orthogonal to unit circle centred at (c,0)
cx=(1+tm*tm)/(2*tm); rad=math.sqrt(cx*cx-1)
def in_tri(x,y):
    th=math.atan2(y,x)
    return 0<=th<=pi/8 and (x-cx)**2+y*y>=rad*rad
random.seed(1); N=400000
R=math.tanh(Rc/2)+1e-9
pts=[]
for _ in range(N):
    # sample uniformly (Euclidean) in the sector of Euclidean radius R, angle pi/8; weight by hyperbolic density
    u=random.random(); th=random.random()*pi/8; r=R*math.sqrt(u)
    x,y=r*math.cos(th),r*math.sin(th)
    if in_tri(x,y): pts.append((dist0(x,y),4/(1-r*r)**2))
sector_area_eucl=0.5*R*R*(pi/8)
def a_mc(rr):
    s=sum(w for d,w in pts if d<rr); return 16*s/N*sector_area_eucl
for rr in (ELL/2,0.78,0.80,Rc):
    print("a_s(%.4f): MC %.4f   (2pi q0=%.4f, 2pi/3=%.4f)"%(rr,a_mc(rr),2*pi*(math.cosh(ELL/2)-1),2*pi/3))
# (2) geometric margins
h=math.acosh(math.cosh(ELL)/math.cosh(ELL/2))
print("triangle height %.4f > ELL/2 %.4f ; t=2 < ELL+Rc=%.4f"%(h,ELL/2,ELL+Rc))
def Dinv(D): return 0.0 if D<=2*math.log(2) else 2*math.acosh(math.exp(D/2)/2)
print("min_T (Dinv(T+r)-Dinv(T)-r) over T in [12,30], r=0.80:",min(Dinv(T+0.8)-Dinv(T)-0.8 for T in [12+0.01*k for k in range(1801)]))
# (3) FD coefficient condition per row: y-overflow coeff 3/(2pi) > wf/a_s(0.80)
aS=2.0427
for row,wE in (("C''",6/11),("K_near",2/3),("C'",26/49),("cone6",6/11)):
    wf=max(0.5,wE); print(row,"wf/a_s=%.4f < 3/2pi=%.4f"%(wf/aS,1.5/pi))
# (4) toy check of the Dirichlet half-cell reduction: H^2/<half-turn at p>, ball around q at distance t from p:
#     exact quotient-ball area = A(B) - A(lens)/2 ; claim: <= A(B) - a_s(r)/2 whenever t + r <= y.
def lens(y,d):   # area of intersection of two discs radius y, centres at distance d; polar integration about the midpoint p
    n=4000; s=0.0; t=d/2
    for i in range(n):
        th=(i+0.5)*2*pi/n
        def ok(rho):  # point at distance rho from p in direction th; centres at distance t along th=0 and th=pi
            a=math.cosh(rho)*math.cosh(t)-math.sinh(rho)*math.sinh(t)*math.cos(th)
            b=math.cosh(rho)*math.cosh(t)+math.sinh(rho)*math.sinh(t)*math.cos(th)
            return max(a,b)<=math.cosh(y)
        lo,hi=0.0,y
        for _ in range(60):
            m=0.5*(lo+hi)
            if ok(m): lo=m
            else: hi=m
        s+=math.cosh(lo)-1
    return s*2*pi/n
worst=9
for y in (3.0,5.0,8.0):
    for t in (0.1,1.0,y-0.8):
        red=lens(y,2*t)/2; worst=min(worst,red-aS/2)
        print("y=%.1f t=%.2f reduction %.4f >= a_s/2=%.4f"%(y,t,red,aS/2))
print("min margin",worst)
