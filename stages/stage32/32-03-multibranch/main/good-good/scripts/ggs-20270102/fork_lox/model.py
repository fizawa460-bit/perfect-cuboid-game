# Model: X = {±nu^k : k odd, |k|<=N0}, V4 = {z,-z,1/z,-1/z}, b(z)=nu^-2/z.
# Checks: V4 free on X, |X∩bX|, b not in N(V4) (b*(1/z)*b not in V4), b commutes with -z, sigma_1 b = z -> nu^2 z (loxodromic if |nu|!=1).
import cmath,itertools
def run(nu,n):
    K=[k for k in range(-(n+1),n+2) if k%2]
    X=[s*nu**k for k in K for s in (1,-1)]
    assert len(X)==2*n+4
    def inX(w): return min(abs(w-x) for x in X)<1e-9*max(1,abs(w))
    b=lambda z: nu**-2/z
    V=[lambda z:z,lambda z:-z,lambda z:1/z,lambda z:-1/z]
    free=all(not inX(0) for _ in [0]) and all(abs(v(x)-x)>1e-9 for x in X for v in V[1:])
    inv=sum(inX(b(x)) for x in X)
    # b(1/z)b at test point
    t=0.37+0.21j; c=b(1/b(t))
    inN=any(abs(c-v(t))<1e-9 for v in V)
    comm=abs(b(-t)-(-b(t)))<1e-12
    g=lambda z: 1/b(z)   # sigma_1 b with sigma_1=1/z : z-> nu^2 z
    mult=g(t)/t
    return len(X),free,inv,inN,comm,abs(mult)
for nu in [1.3, 1.3*cmath.exp(0.7j), cmath.exp(0.9j)]:
    for n in (8,12,20,40):
        print(round(abs(nu),3),round(cmath.phase(nu),3),n,run(nu,n))
