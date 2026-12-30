# Find explicit free pairs (Schottky pairs) of short words in Gamma = <H1, H2> subset PGL2(C).
# Involution with axis u (complex, u.u = 1) <-> M_u = i*[[u3, u1 - i u2],[u1 + i u2, -u3]] in SL2(C).
# tr(M_u M_v) = -2 <u,v> (up to sign), so <u,v>^2 = cos^2(pi j/k) <-> product of order k.
# Free pair test (Klein-Maskit / classical Schottky): conjugate by a random Moebius map; if the closed isometric
# disks of g, g^-1, h, h^-1 are pairwise disjoint (with a relative margin), then <g,h> is free of rank 2.
import cmath, math, random, itertools
def M(u):
    u1,u2,u3=u
    return [[1j*u3, 1j*(u1-1j*u2)],[1j*(u1+1j*u2), -1j*u3]]
def mul(A,B): return [[A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def inv(A): return [[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]]
def tr(A): return A[0][0]+A[1][1]
def iso(A):
    a,b,c,d=A[0][0],A[0][1],A[1][0],A[1][1]
    if abs(c)<1e-12: return None
    return (-d/c, 1/abs(c))
def disjoint(disks,margin):
    for i in range(len(disks)):
        for j in range(i+1,len(disks)):
            (c1,r1),(c2,r2)=disks[i],disks[j]
            if abs(c1-c2) <= (r1+r2)*(1+margin): return False
    return True
def words(gens_by_group,L):
    # alternating words in letters of H1 and H2 (consecutive letters from the same group would multiply to one letter)
    out=[]
    names=[(g,n) for gi,grp in enumerate(gens_by_group) for n,g in grp]
    def rec(w,last,mat,ln):
        if ln>0: out.append((w,mat))
        if ln==L: return
        for gi,grp in enumerate(gens_by_group):
            if gi==last: continue
            for n,g in grp:
                rec(w+n, gi, mul(mat,g), ln+1)
    rec('',-1,[[1,0],[0,1]],0)
    return out
def loxodromic(A):
    t=tr(A); t2=t*t
    return abs(t2.imag)>1e-9 or t2.real>4+1e-9 or t2.real<-1e-9
def find_free_pair(H1,H2,L=4,trials=60,margin=1e-6,seed=1):
    rnd=random.Random(seed)
    W=[(w,m) for w,m in words([H1,H2],L) if loxodromic(m)]
    W.sort(key=lambda x:len(x[0]))
    best=None
    pairs=[(a,b) for i,a in enumerate(W) for b in W[i+1:]]
    pairs.sort(key=lambda ab: len(ab[0][0])+len(ab[1][0]))
    for t in range(trials):
        # random conjugator
        P=[[complex(rnd.gauss(0,1),rnd.gauss(0,1)) for _ in range(2)] for _ in range(2)]
        det=P[0][0]*P[1][1]-P[0][1]*P[1][0]; s=cmath.sqrt(det)
        P=[[x/s for x in r] for r in P]; Pi=inv(P)
        for (wa,ma),(wb,mb) in pairs:
            tot=len(wa)+len(wb)
            if best and tot>=best[0]: break
            ga=mul(mul(P,ma),Pi); gb=mul(mul(P,mb),Pi)
            ds=[iso(ga),iso(inv(ga)),iso(gb),iso(inv(gb))]
            if None in ds: continue
            if disjoint(ds,margin):
                best=(tot,wa,wb); break
    return best
def axis_frame(): return [(1,0,0),(0,1,0),(0,0,1)]
def c2v4(s1sq,s2sq):
    s1=math.sqrt(s1sq); s2=math.sqrt(s2sq); s3=cmath.sqrt(1-s1sq-s2sq)
    H1=[('s',M((s1,s2,s3)))]
    H2=[('a',M((1,0,0))),('b',M((0,1,0))),('c',M((0,0,1)))]
    return H1,H2
if __name__=='__main__':
    for (k,l) in [(3,7),(3,8),(4,5),(5,5),(7,7)]:
        H1,H2=c2v4(math.cos(math.pi/k)**2, math.cos(math.pi/l)**2)
        print((k,l), find_free_pair(H1,H2,L=6,trials=40))
