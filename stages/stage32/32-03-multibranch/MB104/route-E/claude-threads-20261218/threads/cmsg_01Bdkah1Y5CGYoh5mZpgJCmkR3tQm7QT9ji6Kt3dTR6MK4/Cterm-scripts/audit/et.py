# independent e(t) = own(t) + 4 h(t) - pi.  v at origin, p_k at (l, k pi/4).  c = p0, c' = p3.
# c's Voronoi half w.r.t. p3 inside v's star is the angular sector theta in [-5pi/8, 3pi/8] (bisector of p0,p3 passes through v).
# kite boundary along ray theta in triangle sector k: r <= atanh(tanh(l/2)/cos(theta - theta_k)) for both triangle vertices.
# d(x,p0)<t  <=>  |r - r0| < w,  cosh(l)cosh r - sinh(l)cos(theta) sinh r = m cosh(r - r0), m = sqrt(cosh^2 l - sinh^2 l cos^2 theta).
import math
pi=math.pi; L=math.acosh(1+math.sqrt(2)); thl=math.tanh(L/2)
def rmax(th):
    k=math.floor(th/(pi/4)); a=th-k*pi/4; b=pi/4-a
    return min(math.atanh(thl/math.cos(a)), math.atanh(thl/math.cos(b)))
def seg(th,t):
    A=math.cosh(L); B=math.sinh(L)*math.cos(th); m=math.sqrt(A*A-B*B); r0=math.atanh(B/A)
    if math.cosh(t)<=m: return 0.0
    w=math.acosh(math.cosh(t)/m); lo=max(0.0,r0-w); hi=min(rmax(th),r0+w)
    return max(0.0, math.cosh(hi)-math.cosh(lo)) if hi>lo else 0.0
def h(t,n=20000,lo=-5*pi/8,hi=3*pi/8):
    # Gauss-Legendre per pi/8 piece (kinks of rmax at multiples of pi/8, and at pi/4 boundaries)
    import numpy as np
    xs,ws=np.polynomial.legendre.leggauss(64)
    tot=0.0; a=lo
    pieces=[lo+i*pi/8 for i in range(9)]
    for i in range(8):
        a,b=pieces[i],pieces[i+1]
        # further subdivide for the |r-r0|<w kinks
        for j in range(n//8//64 or 1):
            aa=a+(b-a)*j/(n//8//64 or 1); bb=a+(b-a)*(j+1)/(n//8//64 or 1)
            for x,w in zip(xs,ws):
                th=(aa+bb)/2+(bb-aa)/2*x; tot+=w*(bb-aa)/2*seg(th,t)
    return tot
if __name__=='__main__':
    print("half share total (t=5): %.9f  pi/3=%.9f"%(h(5.0),pi/3))
    c=1/math.sqrt(1+(pi/L)**2)
    for t in (1.9,1.96,2.0,2.05):
        hh=h(t); e=pi/3+4*hh-pi
        print("t=%.2f h=%.7f e=%.7f e*0.995=%.6f ratio e^{ct}/e=%.4f"%(t,hh,e,0.995*e,math.exp(c*t)/e))
