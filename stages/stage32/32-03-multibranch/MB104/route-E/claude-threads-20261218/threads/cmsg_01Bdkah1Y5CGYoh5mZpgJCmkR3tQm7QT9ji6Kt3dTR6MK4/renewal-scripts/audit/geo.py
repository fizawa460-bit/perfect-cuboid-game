# (1) per-component P'' with many cone points: X_H model = convex core (genus 0, k' funnels, n cones) + collars of random
# shape in each funnel; check A - pi n <= sigma L - 4pi.  (2) kite identity.
import math, random
l0=2*math.acosh(1+math.sqrt(2)); al=2*math.pi/l0; sig=math.sqrt(1+al*al)
random.seed(1); worst=-1e9
for trial in range(20000):
    kp=random.randint(1,8); n=random.randint(0,2000); m=random.randint(0,5)
    if 2*(kp-2)+ (m+n) <= 0: continue        # chi^orb <= 0 only
    A=2*math.pi*(kp-2)+math.pi*(m+n); L=0.0
    for i in range(kp):
        li=l0*(1+random.expovariate(3)) ; N=50
        us=[max(0,random.gauss(math.asinh(1/al),0.6)) for _ in range(N)]
        A+=sum(li/N*math.sinh(u) for u in us); L+=sum(li/N*math.cosh(u) for u in us)
    L+= m*math.pi/sig   # filled one-cone discs at minimal admissible length
    worst=max(worst,(A-math.pi*n)-(sig*L-4*math.pi))
print("max (A - pi n) - (sigma L - 4pi) over 20000 random models: %.4f (<=0 expected)"%worst)
for S,N in [(10,3),(0,7),(100,40)]:
    Acells=S*2*math.pi/3+N*math.pi/3; print("kite: (2pi/3)y=%.4f  A-pi N=%.4f"%(2*math.pi/3*(S-N),Acells-math.pi*N))
print("closed sphere orbifold, N cones: A - pi N = pi(N-4) - pi N = -4pi  (thick cone-filled regions have no excess)")
