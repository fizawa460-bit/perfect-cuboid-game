import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
# Ping-pong certificate for a free pair <g,h> (g,h loxodromic in PSL2(C)), using Apollonian disks in the normal
# coordinates of g and h:  D(g+) = {|z-p+|/|z-p-| < rho}, D(g-) = {|z-p+|/|z-p-| > R}, R = rho/|mu| (1-eps),
# where g(z) has attracting fixed point p+, repelling p-, multiplier mu (|mu|<1).  Then g maps the complement of
# D(g-) into D(g+) and g^-1 maps the complement of D(g+) into D(g-).  If the four closed disks are pairwise
# disjoint, <g,h> is free of rank 2 (ping-pong lemma).  Double precision with a relative margin.
import cmath, math, random
from schottky import M, mul, inv, tr, words, loxodromic, c2v4
def fixpts(A):
    a,b,c,d=A[0][0],A[0][1],A[1][0],A[1][1]
    t=a+d; disc=cmath.sqrt(t*t-4)
    l1=(t+disc)/2; l2=(t-disc)/2
    if abs(l1)<abs(l2): l1,l2=l2,l1
    # eigenvector for l1 -> attracting fixed point (for z -> (az+b)/(cz+d), attracting fixed pt is eigvec of larger |eigenvalue|)
    def fp(l):
        if abs(c)>1e-14: return (l-d)/c
        if abs(b)>1e-14: return b/(l-a) if abs(l-a)>1e-14 else complex('inf')
        return None
    return fp(l1), fp(l2), abs(l2/l1)   # p+, p-, |mu|
def apollo(a,b,t):
    # disk {|z-a|/|z-b| < t} for t<1 (around a) ; returns (center, radius)
    c=(a-t*t*b)/(1-t*t); r=t*abs(a-b)/abs(1-t*t); return c,r
def disks(A,rho):
    pp,pm,mu=fixpts(A)
    R=rho/mu*(1-1e-9)
    if not (mu<rho<1<R): return None
    d1=apollo(pp,pm,rho)            # around p+
    d2=apollo(pm,pp,1/R)            # {|z-p+|/|z-p-|>R} = {|z-p-|/|z-p+| < 1/R} around p-
    return [d1,d2]
def disjoint(ds,margin=1e-6):
    for i in range(len(ds)):
        for j in range(i+1,len(ds)):
            (c1,r1),(c2,r2)=ds[i],ds[j]
            if abs(c1-c2)<=(r1+r2)*(1+margin): return False
    return True
def certify(A,B,grid=40):
    _,_,ma=fixpts(A); _,_,mb=fixpts(B)
    if ma>=1-1e-9 or mb>=1-1e-9: return None
    ra=[math.exp(math.log(ma)*(1-i/grid)) for i in range(1,grid)]
    rb=[math.exp(math.log(mb)*(1-i/grid)) for i in range(1,grid)]
    for x in ra:
        da=disks(A,x)
        if not da: continue
        for y in rb:
            db=disks(B,y)
            if db and disjoint(da+db): return (x,y)
    return None
def search(H1,H2,L=6,trials=8,seed=3):
    rnd=random.Random(seed)
    W=[(w,m) for w,m in words([H1,H2],L) if loxodromic(m)]
    pairs=sorted(((a,b) for i,a in enumerate(W) for b in W[i+1:]), key=lambda ab: len(ab[0][0])+len(ab[1][0]))
    for t in range(trials):
        P=[[complex(rnd.gauss(0,1),rnd.gauss(0,1)) for _ in range(2)] for _ in range(2)]
        det=P[0][0]*P[1][1]-P[0][1]*P[1][0]; s=cmath.sqrt(det); P=[[x/s for x in r] for r in P]; Pi=inv(P)
        for (wa,ma),(wb,mb) in pairs:
            A=mul(mul(P,ma),Pi); B=mul(mul(P,mb),Pi)
            c=certify(A,B)
            if c: return (len(wa)+len(wb),wa,wb)
    return None
if __name__=='__main__':
    import sys
    for (k,l) in [(3,7),(3,8),(4,5),(5,5),(7,7),(3,10)]:
        H1,H2=c2v4(math.cos(math.pi/k)**2, math.cos(math.pi/l)**2)
        print((k,l), search(H1,H2,L=5,trials=3),flush=True)
