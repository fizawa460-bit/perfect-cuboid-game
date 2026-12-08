"""a=1 ((1,2)): direct search over ALL configurations (every leg of degree 1 or 2 is Euclidean).
V0 coordinate chosen so that p1 = id; p2 = L o (w^2) o N, critical values b1 != b2 in B.
Condition: the 5 points of B minus {u} (u in chi'={1,-1}) are simple points of p2 with p2(y) in label(y).
Report also how many points can be matched at best (max over all p2 with 3 forced conditions)."""
import itertools, mpmath as mp
mp.mp.dps=40
INF=mp.inf
B=[mp.mpc(0),INF,mp.mpc(1),mp.mpc(-1),mp.mpc(0,1),mp.mpc(0,-1)]
LAB=[0,0,1,1,2,2]
def mob(M,z):
    a,b,c,d=M
    if z==INF: return INF if c==0 else a/c
    den=c*z+d
    return INF if abs(den)<mp.mpf(10)**-30 else (a*z+b)/den
def inv(M): a,b,c,d=M; return (d,-b,-c,a)
def L_of(b1,b2):  # 0->b1, oo->b2
    if b1==INF: return (1,0,0,0) if False else (mp.mpc(1),mp.mpc(0),mp.mpc(0),mp.mpc(0))
def Lmat(b1,b2):
    if b2==INF: return (mp.mpc(1),b1,mp.mpc(0),mp.mpc(1))      # w -> w+b1
    if b1==INF: return (b2,mp.mpc(1),mp.mpc(1),mp.mpc(0))      # w -> (b2 w+1)/w
    return (b2,b1,mp.mpc(1),mp.mpc(1))                          # w -> (b2 w+b1)/(w+1)
def mob3(z,w):  # Mobius with z_i -> w_i (finite or INF)
    def to01(p):  # matrix sending p0->0,p1->inf,p2->1
        p0,p1,p2=p
        if p0==INF: return (mp.mpc(0),p2-p1,mp.mpc(1),-p1)  # (p2-p1)/(z-p1)
        if p1==INF: return (mp.mpc(1),-p0,mp.mpc(0),p2-p0)
        if p2==INF: return (mp.mpc(1),-p0,mp.mpc(1),-p1)
        return ((p2-p1),-p0*(p2-p1),(p2-p0),-p1*(p2-p0))
    A=to01(z); Bm=to01(w); Bi=inv(Bm)
    a,b,c,d=Bi; e,f,g,h=A
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def close(x,y):
    if x==INF or y==INF: return x==y or (x!=INF and abs(x)>1e30) or (y!=INF and abs(y)>1e30)
    return abs(x-y)<mp.mpf(10)**-25*(1+abs(x))
best=0; sols=[]
for u in (2,3):
    rest=[k for k in range(6) if k!=u]
    for b1,b2 in itertools.permutations(range(6),2):
        L=Lmat(B[b1],B[b2]); Li=inv(L)
        y3=rest[:3]
        for tg in itertools.product(*[[t for t in range(6) if LAB[t]==LAB[y] and t not in (b1,b2)] for y in y3]):
            vals=[mob(Li,B[t]) for t in tg]
            if any(v==INF or abs(v)<1e-30 for v in vals): continue
            for sg in itertools.product([1,-1],repeat=2):
                w=[mp.sqrt(vals[0]),sg[0]*mp.sqrt(vals[1]),sg[1]*mp.sqrt(vals[2])]
                N=mob3([B[y] for y in y3],w)
                p2=lambda z: mob(L,(lambda s: INF if s==INF else s*s)(mob(N,z)))
                crit=[mob(inv(N),mp.mpc(0)),mob(inv(N),INF)]
                m=0
                for y in rest:
                    if any(close(B[y],c) for c in crit): continue
                    v=p2(B[y])
                    if any(close(v,B[t]) and LAB[t]==LAB[y] for t in range(6)): m+=1
                best=max(best,m)
                if m==5: sols.append((u,b1,b2,tg,sg))
print("a=1: max # of points of B\\{u} matched with the right label =",best,"(need 5); full solutions:",len(sols))
for s in sols[:10]: print("  ",s)
