import math, cmath
# lambda = imaginary axis, Y on Re z>0 side; g: z-> e^{-l} z (Y on left).
# lambda' = semicircle centered x0>0 radius R with a=x0-R>0; Y outside; g' moves a->b.
def mob(M,z):
    a,b,c,d=M; return (a*z+b)/(c*z+d)
def mul(M,N):
    a,b,c,d=M; e,f,g,h=N; return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
def transl(p,q,l):  # translation length l, repelling p, attracting q (real)
    # conjugate z->e^{l} z (0 repel, inf attract) by z-> (z-p)/(z-q)... map p->0, q->inf
    C=(1,-p,1,-q); Ci=(-q, p, -1, 1)  # inverse up to scale: (dz - b)/(-cz + a)
    D=(math.exp(l/2),0,0,math.exp(-l/2))
    return mul(Ci,mul(D,C))
def fixed(M):
    a,b,c,d=M
    if abs(c)<1e-14: return None
    disc=cmath.sqrt((a-d)**2+4*b*c)
    return ((a-d)+disc)/(2*c), ((a-d)-disc)/(2*c)
def test(l,l2,D):
    # lambda: imaginary axis. lambda' at distance D: geodesic perpendicular? use semicircle with endpoints a,b, a*b fixed
    # distance from imaginary axis to semicircle [a,b]: cosh D = (b+a)/(b-a)
    t=math.tanh(D/2) # (b-a)/(b+a) = 1/coshD
    a=1.0; b=a*(math.cosh(D)+1)/(math.cosh(D)-1)
    g=(math.exp(-l/2),0,0,math.exp(l/2))
    g2=transl(a,b,l2)
    P=mul(g,g2); a_,b_,c_,d_=P; det=a_*d_-b_*c_; tr=(a_+d_)/math.sqrt(det)
    Q=math.sinh(l/2)*math.sinh(l2/2)*math.cosh(D)-math.cosh(l/2)*math.cosh(l2/2)
    fx=fixed(P)
    return tr/2, Q, fx, (a,b)
for (l,l2,D) in [(3.057,3.057,2.0),(3.057,3.057,0.63),(3.057,10,0.05),(3.057,10,0.3),(3.057,6.2,0.05)]:
    print(l,l2,D,test(l,l2,D))
