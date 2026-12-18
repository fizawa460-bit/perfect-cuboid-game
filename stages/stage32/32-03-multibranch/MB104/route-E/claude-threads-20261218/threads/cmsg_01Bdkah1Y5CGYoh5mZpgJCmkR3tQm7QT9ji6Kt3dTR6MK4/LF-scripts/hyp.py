import numpy as np, math
J=np.diag([1.,1.,-1.])
def mink(u,v): return u[0]*v[0]+u[1]*v[1]-u[2]*v[2]
def pt(r,th): return np.array([math.sinh(r)*math.cos(th), math.sinh(r)*math.sin(th), math.cosh(r)])
def dist(u,v): return math.acosh(max(1.0,-mink(u,v)))
def halfturn(p):
    # v -> -v - 2<v,p>p  ; as matrix: -I - 2 p p^T J
    return -np.eye(3) - 2*np.outer(p, J@p)
def axis(M):
    w,V=np.linalg.eig(M)
    w=np.real(w); V=np.real(V)
    i=np.argmax(w); j=np.argmin(w)
    a=V[:,i]; b=V[:,j]
    if a[2]<0: a=-a
    if b[2]<0: b=-b
    return a,b,math.log(w[i])
def axis_point(a,b,t):
    # point on geodesic between null vectors a,b
    c=-mink(a,b)
    a2=a/math.sqrt(2*c); b2=b/math.sqrt(2*c)   # now -<a2,b2>=1/2
    return math.exp(t)*a2+math.exp(-t)*b2
