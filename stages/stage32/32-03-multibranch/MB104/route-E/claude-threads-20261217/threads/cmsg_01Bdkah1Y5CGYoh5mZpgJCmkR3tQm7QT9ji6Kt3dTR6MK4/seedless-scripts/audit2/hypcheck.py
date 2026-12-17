import numpy as np, math, itertools
from octo import closes, canon
a=math.pi/4
LMIN=math.acosh((math.cos(a)+math.cos(a)**2)/math.sin(a)**2)
def boost(r):
    c,s=math.cosh(r),math.sinh(r); return np.array([[c,s,0],[s,c,0],[0,0,1.]])
def rot(t):
    c,s=math.cos(t),math.sin(t); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
R=rot(a); B=boost(LMIN); R1=B@R@np.linalg.inv(B); Bh=boost(LMIN/2)
H=Bh@rot(math.pi)@np.linalg.inv(Bh)
o=np.array([1.,0,0]); u0=B@o
assert np.allclose(H@o,u0)
T=[np.linalg.matrix_power(R1,j)@H for j in range(8)]
def gamma(js):
    g=np.eye(3)
    for j in js: g=g@T[j]
    return g
s2=math.sqrt(2)
def inZ(t):
    # t in +-(2+2Z[sqrt2]) ?
    for sg in (1,-1):
        x=(sg*t-2)/2
        for b in range(-60,61):
            a_=x-b*s2
            if abs(a_-round(a_))<1e-6: return True
    return False
def sl2trace(g):
    tau=np.trace(g); return math.sqrt(max(tau+1,0))
# sanity: geometric closure: gamma maps o-> x_L etc; for closing seqs check trace criterion
for L in (2,3,4,5,6):
    ok=bad=nonclose_pass=nonclose=0
    for js in itertools.product(range(1,8),repeat=L):
        g=gamma(js); t=sl2trace(g)
        c=closes(list(js))
        if c:
            if inZ(t): ok+=1
            else: bad+=1
        else:
            nonclose+=1
            if inZ(t): nonclose_pass+=1
    print(L,"closing:",ok,"violations",bad," nonclosing:",nonclose,"of which trace-pass",nonclose_pass)
# direct check of a few circles: is gamma elliptic/hyperbolic and what is it
for js in [(4,4),(3,3,3),(2,3,2,3),(2,2,2,6),(2,4,2,4),(2,2,2,2),(2,2,2,2,3,3,3),(2,3,3),(2,2,4),(3,3,4,4)]:
    g=gamma(js); tau=np.trace(g)
    kind="id" if abs(tau-3)<1e-8 else ("ell th=%.3f"%math.acos(max(-1,min(1,(tau-1)/2))) if tau<3 else "hyp l=%.4f"%math.acosh((tau-1)/2))
    print(js,"octahedron-closes",closes(list(js)),kind,"trace-crit",inZ(sl2trace(g)))
