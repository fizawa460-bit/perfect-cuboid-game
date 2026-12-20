#!/usr/bin/env python3
"""Identify Nielsen tuples of numeric 111333 covers with a correct lasso
path system: basepoint z0, straight arcs to each finite branch value,
small CCW circle, arc back; for inf, arc out to a large circle traversed
clockwise (positive around inf), arc back.

Root tracking is vectorised over covers with projective chart switching.
Output: perms per cover (order of B = [0,inf,1,-1,i,-i]), cycle types,
product relations in angular order, canonical classes, distinct count.
"""
import numpy as np, itertools, json, sys
from collections import Counter

Bvals = [0j, np.inf, 1+0j, -1+0j, 1j, -1j]
Z0 = 0.37 + 0.21j
PHI_INF = 0.9          # direction of arc to infinity
R_INF = 3.0
R_CIRC = 0.18

def loop_path(i):
    Bi = Bvals[i]
    if np.isinf(Bi):
        P = R_INF*np.exp(1j*PHI_INF)
        pts = [Z0]
        n = max(2, int(abs(P-Z0)/0.02))
        for t in np.linspace(0,1,n+1)[1:]: pts.append(Z0*(1-t)+P*t)
        ncirc = 128
        for k in range(1,ncirc+1):  # clockwise = positive around inf
            pts.append(R_INF*np.exp(1j*(PHI_INF-2*np.pi*k/ncirc)))
        for t in np.linspace(0,1,n+1)[1:]: pts.append(P*(1-t)+Z0*t)
        return pts
    direction = (Z0-Bi)/abs(Z0-Bi)
    P = Bi + R_CIRC*direction
    ang0 = np.angle(direction)
    pts = [Z0]
    n = max(2, int(abs(P-Z0)/0.02))
    for t in np.linspace(0,1,n+1)[1:]: pts.append(Z0*(1-t)+P*t)
    ncirc = 72
    for k in range(1,ncirc+1):
        pts.append(Bi + R_CIRC*np.exp(1j*(ang0+2*np.pi*k/ncirc)))
    for t in np.linspace(0,1,n+1)[1:]: pts.append(P*(1-t)+Z0*t)
    return pts

def polyval_low(c, x):
    # c (N,8) low->high, x (N,7)
    y = np.broadcast_to(c[:,7:8], x.shape).astype(complex).copy()
    for k in range(6,-1,-1):
        y = y*x + c[:,k:k+1]
    return y

def deriv_coeffs(c):
    d = np.zeros_like(c)
    for k in range(1,8): d[:,k-1] = k*c[:,k]
    return d

class Tracker:
    def __init__(self, U):
        self.P = U[:,:8]; self.Q = U[:,8:16]
        self.Pd = deriv_coeffs(self.P); self.Qd = deriv_coeffs(self.Q)
        self.Pr = self.P[:,::-1].copy(); self.Qr = self.Q[:,::-1].copy()
        self.Prd = deriv_coeffs(self.Pr); self.Qrd = deriv_coeffs(self.Qr)
    def roots_at(self, z):
        N = len(self.P); roots = np.empty((N,7), complex)
        for n in range(N):
            f = (self.P[n]-z*self.Q[n])[::-1]
            r = np.roots(f)
            assert len(r)==7, (n,len(r))
            roots[n] = r
        return roots
    def _step(self, x, za, zb):
        dz = zb-za
        # predictor (Euler in appropriate chart)
        big = np.abs(x) > 2
        dxdz = np.empty_like(x)
        # small chart
        Fd = polyval_low(self.Pd,x) - za*polyval_low(self.Qd,x)
        dxdz = polyval_low(self.Q,x)/Fd
        if big.any():
            w = np.where(big, 1/np.where(big,x,1), 0)
            Gd = polyval_low(self.Prd,w) - za*polyval_low(self.Qrd,w)
            dwdz = polyval_low(self.Qr,w)/Gd
            dxdz = np.where(big, -dwdz/np.where(big,w,1)**2, dxdz)
        x = x + dxdz*dz
        # Newton corrector at zb
        for _ in range(6):
            big = np.abs(x) > 2
            step = np.empty_like(x)
            F = polyval_low(self.P,x) - zb*polyval_low(self.Q,x)
            Fd = polyval_low(self.Pd,x) - zb*polyval_low(self.Qd,x)
            step = F/Fd
            if big.any():
                w = np.where(big, 1/np.where(big,x,1), 0)
                G = polyval_low(self.Pr,w) - zb*polyval_low(self.Qr,w)
                Gd = polyval_low(self.Prd,w) - zb*polyval_low(self.Qrd,w)
                dw = G/Gd
                # x_new = 1/(w-dw); step_x = x - x_new
                xnew_big = 1/(w-dw)
                step = np.where(big, x-xnew_big, step)
            x = x - step
            if np.max(np.abs(step)/(1+np.abs(x))) < 1e-14:
                break
        return x
    def track(self, x0, path):
        x = x0.copy()
        for za,zb in zip(path[:-1],path[1:]):
            # subdivide long steps
            nsub = max(1,int(abs(zb-za)/0.02)+1)
            for s in range(nsub):
                x = self._step(x, za+(zb-za)*s/nsub, za+(zb-za)*(s+1)/nsub)
        return x

def match_perm(x0, x1):
    # per cover greedy matching x1[k] -> index in x0; return perm tuple, max dist
    N = len(x0); perms=[]; maxd=0
    for n in range(N):
        # distance in projective metric
        def dist(a,b):
            return abs(a-b)/np.sqrt((1+abs(a)**2)*(1+abs(b)**2))
        D = np.array([[dist(x1[n,k],x0[n,j]) for j in range(7)] for k in range(7)])
        perm=[-1]*7; used=set()
        order=np.argsort(D,axis=None)
        for flat in order:
            k,j = divmod(int(flat),7)
            if perm[k]<0 and j not in used:
                perm[k]=j; used.add(j); maxd=max(maxd,D[k,j])
            if len(used)==7: break
        perms.append(tuple(perm))
    return perms, maxd

def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def cyc(a):
    seen=[0]*7;lens=[]
    for i in range(7):
        if not seen[i]:
            j=i;l=0
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            lens.append(l)
    return tuple(sorted(lens,reverse=True))

def canonical(g):
    # min over all simultaneous conjugations (5040) - use numpy-free loops, cache by g
    best=None
    for s in itertools.permutations(range(7)):
        si=inv(s)
        h=tuple(comp(comp(s,gg),si) for gg in g)
        if best is None or h<best: best=h
    return best

if __name__=='__main__':
    U=np.load('mono_sols_111333_polished.npy')
    L=np.load('mono_legs_111333_polished.npy')
    # representatives: dedup legs tol 1e-6 (greedy as before)
    kept=[]
    for i,th in enumerate(L):
        if all(np.linalg.norm(th-L[k])>1e-6 for k in kept): kept.append(i)
    print('representatives',len(kept),flush=True)
    if len(sys.argv)>1 and sys.argv[1]=='subset':
        kept=kept[:24]
    Ur=U[kept]
    tr=Tracker(Ur)
    x0=tr.roots_at(Z0)
    # angular order of arcs
    angs={}
    for i,Bi in enumerate(Bvals):
        angs[i]= PHI_INF if np.isinf(Bi) else np.angle(Bi-Z0)
    order=sorted(range(6),key=lambda i: angs[i])
    print('angular order (CCW from -pi):',order,[round(float(angs[i]),3) for i in order])
    allperms=[]
    for i in range(6):
        path=loop_path(i)
        x1=tr.track(x0,path)
        perms,maxd=match_perm(x0,x1)
        allperms.append(perms)
        print(f'B index {i} val {Bvals[i]} cycle types {Counter(cyc(p) for p in perms)} max match dist {maxd:.2e}',flush=True)
    # tuples per cover in B index order
    tuples=[tuple(allperms[i][n] for i in range(6)) for n in range(len(Ur))]
    # product relations: try compositions in angular order and reverse, with/without inverses
    ident=tuple(range(7))
    def prod_of(g,ordr,invflag=False):
        p=ident
        for i in ordr:
            gg=inv(g[i]) if invflag else g[i]
            p=comp(gg,p)
        return p
    for name,ordr in [('angular',order),('angular_rev',order[::-1]),('index',list(range(6))),('index_rev',list(range(5,-1,-1)))]:
        for invflag in [False,True]:
            cnt=sum(1 for g in tuples if prod_of(g,ordr,invflag)==ident)
            print(f'product {name} inv={invflag}: identity {cnt}/{len(tuples)}')
    # distinct canonical classes
    cache={}
    classes=[]
    for g in tuples:
        if g not in cache: cache[g]=canonical(g)
        classes.append(cache[g])
    print('distinct raw tuples',len(set(tuples)),'distinct canonical classes',len(set(classes)))
    np.save('identify111333_perms.npy',np.array([[list(p) for p in g] for g in tuples]))
    with open('identify111333_classes.json','w') as f:
        json.dump({'kept':kept,'order':order,
                   'tuples':[[list(p) for p in g] for g in tuples],
                   'classes':[[list(p) for p in g] for g in classes]},f)
    print('saved identify111333_perms.npy / identify111333_classes.json')
