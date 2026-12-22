# independent: stabilizer of B={0,inf,1,-1,i,-i} mod l inside PGL2(Fbar_l), computed in F_{l^2}
import sys,itertools
def run(l):
    # F_{l^2}: if l%4==3, i^2=-1 irreducible; else work in F_l with r^2=-1
    if l%4==3:
        def mul(a,b): return ((a[0]*b[0]-a[1]*b[1])%l,(a[0]*b[1]+a[1]*b[0])%l)
        I=(0,1)
    else:
        def mul(a,b): return ((a[0]*b[0])%l,0)
        r=next(t for t in range(l) if (t*t+1)%l==0); I=(r,0)
    def add(a,b): return ((a[0]+b[0])%l,(a[1]+b[1])%l)
    def neg(a): return ((-a[0])%l,(-a[1])%l)
    def inv(a):
        if l%4==3:
            n=(a[0]*a[0]+a[1]*a[1])%l; ni=pow(n,l-2,l); return ((a[0]*ni)%l,(-a[1]*ni)%l)
        return (pow(a[0],l-2,l),0)
    Z=(0,0);O=(1,0)
    INF='inf'
    B=[Z,INF,O,neg(O),I,neg(I)]
    if len(set(B))<6: return 'degenerate'
    def mob(M,z):
        a,b,c,d=M
        if z==INF: num,den=a,c
        else: num,den=add(mul(a,z),b),add(mul(c,z),d)
        if den==Z: return INF
        return mul(num,inv(den))
    # all Mobius maps from (0,inf,1) to ordered triple (u,v,w) in B
    def cross(u,v,w):
        # M(z) = (z*... ) standard: map 0->u, inf->v, 1->w
        # M(z)=(v*k*z + u)/(k*z+1) form, handle inf separately via generic solve
        sols=[]
        # brute over k in field: too slow; use formula
        return None
    cnt=0
    Bs=set(B)
    # brute force over matrices normalized: enumerate M=(a,b,c,d) is l^8; instead param by images
    # M(z)=(A z + Bc)/(C z + D) with M(0)=u => Bc/D=u ; M(inf)=v => A/C=v ; M(1)=w
    for u,v,w in itertools.permutations(B,3):
        # write M = [[v*s, u*t],[s, t]] adjusted for inf
        # cases
        if v==INF: A,C=O,Z
        else: A,C=v,O
        if u==INF: Bc,D=O,Z
        else: Bc,D=u,O
        # M = [[A*s, Bc],[C*s, D]] ; M(1)=(A s + Bc)/(C s + D)=w -> s(A - w C) = w D - Bc
        if w==INF:
            # C s + D = 0
            if C==Z: continue
            s=mul(neg(D),inv(C))
        else:
            lhs=add(A,neg(mul(w,C))); rhs=add(mul(w,D),neg(Bc))
            if lhs==Z: continue
            s=mul(rhs,inv(lhs))
        M=(mul(A,s),Bc,mul(C,s),D)
        det=add(mul(M[0],M[3]),neg(mul(M[1],M[2])))
        if det==Z: continue
        if set(mob(M,z) for z in B)==Bs: cnt+=1
    return cnt
for l in [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]:
    print(l,run(l))
