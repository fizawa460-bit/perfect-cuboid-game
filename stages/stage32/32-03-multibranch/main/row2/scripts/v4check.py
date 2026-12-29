# Check: over F_p (p odd prime), a Mobius map N (over F_p(i)) sending 4 points of
# Bbar={0,inf,1,-1,i,-i} into Bbar with labels preserved (labels {0,inf},{1,-1},{i,-i}) lies in V4={z,-z,1/z,-1/z}.
import itertools, sys
def run(p):
    # field F_q: q=p if p%4==1 (i in F_p), else F_p[i]
    if p%4==1:
        r=next(a for a in range(2,p) if (a*a+1)%p==0)
        el=lambda a,b:((a+b*r)%p,0)
    else:
        el=lambda a,b:(a%p,b%p)
    def mul(x,y):
        if p%4==1: return ((x[0]*y[0])%p,0)
        return ((x[0]*y[0]-x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    def add(x,y): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
    def neg(x): return ((-x[0])%p,(-x[1])%p)
    def inv(x):
        if p%4==1: return (pow(x[0],p-2,p),0)
        n=(x[0]*x[0]+x[1]*x[1])%p; ni=pow(n,p-2,p); return ((x[0]*ni)%p,(-x[1]*ni)%p)
    Z=el(0,0); O=el(1,0); I=el(0,1)
    INF='inf'
    pts=[Z,INF,O,neg(O),I,neg(I)]; lab=[0,0,1,1,2,2]
    def ap(M,z):
        a,b,c,d=M
        if z==INF: num,den=a,c
        else: num,den=add(mul(a,z),b),add(mul(c,z),d)
        if den==Z: return INF
        return mul(num,inv(den))
    def to01inf(z1,z2,z3):  # matrix sending z1->0,z2->1,z3->inf
        # M(z)=(z-z1)(z2-z3)/((z-z3)(z2-z1))
        def s(x,y): return add(x,neg(y))
        if z1==INF: return (Z, s(z2,z3), O, neg(z3))          # (z2-z3)/(z-z3)
        if z2==INF: return (O, neg(z1), O, neg(z3))           # (z-z1)/(z-z3)
        if z3==INF: return (O, neg(z1), Z, s(z2,z1))          # (z-z1)/(z2-z1)
        A=s(z2,z3); B=s(z2,z1)
        return (A, neg(mul(z1,A)), B, neg(mul(z3,B)))
    def compose_inv(B,A):  # B^{-1} o A
        a,b,c,d=B; Bi=(d,neg(b),neg(c),a)
        def mm(X,Y):
            return (add(mul(X[0],Y[0]),mul(X[1],Y[2])),add(mul(X[0],Y[1]),mul(X[1],Y[3])),
                    add(mul(X[2],Y[0]),mul(X[3],Y[2])),add(mul(X[2],Y[1]),mul(X[3],Y[3])))
        return mm(Bi,A)
    V4=[lambda z:z, lambda z:(INF if z==INF else neg(z)), lambda z:(Z if z==INF else (INF if z==Z else inv(z))), lambda z:(Z if z==INF else (INF if z==Z else neg(inv(z))))]
    bad=0; checked=0
    for S in itertools.combinations(range(6),4):
        src=[pts[k] for k in S[:3]]
        for img in itertools.product(range(6),repeat=3):
            if len(set(img))<3 or any(lab[img[t]]!=lab[S[t]] for t in range(3)): continue
            M=compose_inv(to01inf(*[pts[k] for k in img]),to01inf(*src))
            w=ap(M,pts[S[3]])
            if w in pts and lab[pts.index(w)]==lab[S[3]]:
                checked+=1
                # is M in V4? compare on all 6 points
                imgs=[ap(M,z) for z in pts]
                if not any(all(imgs[k]==f(pts[k]) for k in range(6)) for f in V4): bad+=1; print('p',p,'non-V4',S,img)
    return checked,bad
for p in [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]:
    print(p,run(p))
