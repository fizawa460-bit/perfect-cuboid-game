"""Lattes models for an arbitrary Euclidean leg: leg unramified over the pair P of B, cone points Q = B \\ P.
E_Q = C/(Z + tau_Q Z), x_Q = M o u, u(zeta) = (theta2/theta1)^2 (even, degree 2, u(0)=oo).
Leg of degree n: Lambda = <A, B + D tau_Q> (HNF, index n), p = x_Q o (id + T) o x'^{-1}, x' = u for Lambda.
Odd points: 4 branch points (half periods of Lambda, value x_Q(h+T) in Q) and the fibres over P:
z = zeta_b - T + i + j tau_Q (0<=i<A, 0<=j<D), n points over each b in P."""
import sys, itertools, os
import mpmath as mp
sys.path.insert(0, __file__.rsplit('/',2)[0] + '/lattes')
from lattes_lib import hnf_lattices, red_tau
INF = mp.inf
B = [0, INF, 1, -1, 1j, -1j]; LAB = [0, 0, 1, 1, 2, 2]; NM = ['0','oo','1','-1','i','-i']

def theta_u(zeta, tau, q):
    k = mp.floor(zeta.imag / tau.imag + mp.mpf(1)/2); zeta = zeta - k*tau
    zeta = zeta - mp.floor(zeta.real + mp.mpf(1)/2)
    t1 = mp.jtheta(1, mp.pi*zeta, q); t2 = mp.jtheta(2, mp.pi*zeta, q)
    if t1 == 0: return INF
    return (t2/t1)**2

def mob_apply(M, z):
    a, b, c, d = M
    if z == INF: return INF if c == 0 else a/c
    den = c*z + d
    return INF if den == 0 else (a*z + b)/den

def mob_from3(z, w):
    """Mobius sending z0,z1,z2 -> w0,w1,w2 (points may be INF)."""
    def to01(p):
        p0, p1, p2 = p
        if p0 == INF: return (0, p2 - p1, 1, -p1)
        if p1 == INF: return (1, -p0, 0, p2 - p0)
        if p2 == INF: return (1, -p0, 1, -p1)
        return (p2 - p1, -p0*(p2 - p1), p2 - p0, -p1*(p2 - p0))
    A = to01(z); Bm = to01(w); a, b, c, d = Bm; Bi = (d, -b, -c, a)
    a, b, c, d = Bi; e, f, g, h = A
    return (a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h)

def cross(z1, z2, z3, z4):
    def d(a, b):
        if a == INF: return 1
        if b == INF: return -1
        return a - b
    return d(z3, z1)*d(z4, z2)/(d(z3, z2)*d(z4, z1))

class Target:
    """E_Q for Q = B minus P."""
    def __init__(self, P, dps=60):
        self.P = tuple(P); Qi = [k for k in range(6) if k not in P]
        with mp.workdps(dps):
            for perm in itertools.permutations(Qi):
                qs = [mp.mpc(B[k]) if B[k] != INF else INF for k in perm]
                c = cross(*qs); lam = 1 - c
                try:
                    tau = 1j*mp.ellipk(1 - lam)/mp.ellipk(lam)
                except Exception:
                    continue
                if tau.imag <= 0.2: continue
                w1, w2, tau = red_tau(mp.mpc(1), tau)
                if abs(w1 - 1) > 1e-20: continue
                q = mp.exp(1j*mp.pi*tau)
                A = mp.jtheta(3, 0, q)**2/mp.jtheta(4, 0, q)**2
                # u-values at 0,1/2,tau/2,(1+tau)/2 : oo, 0, -A, -1/A
                if abs(1/A**2 - c) > mp.mpf(10)**(-dps//2): continue
                M = mob_from3([INF, mp.mpc(0), -A], qs[:3])
                if not self._eq(mob_apply(M, -1/A), qs[3]): continue
                self.tau, self.q, self.M, self.Qperm = tau, q, M, perm
                break
            else:
                raise RuntimeError("no model for P=%s" % (P,))
            a, b, c2, d = self.M; self.Minv = (d, -b, -c2, a)
            # half period class (2alpha mod 2, 2beta mod 2) -> index of B
            self.hp = {(0, 0): perm[0], (1, 0): perm[1], (0, 1): perm[2], (1, 1): perm[3]}
            # check
            for (e1, e2), k in self.hp.items():
                if (e1, e2) == (0, 0): continue
                v = self.xQ(mp.mpf(e1)/2 + e2*self.tau/2)
                assert self._eq(v, mp.mpc(B[k]) if B[k] != INF else INF), (P, e1, e2, v, k)
            self.zeta = {}
            for b in P:
                beta = mob_apply(self.Minv, mp.mpc(B[b]) if B[b] != INF else INF)
                self.zeta[b] = self._solve(beta)
                assert self._eq(self.xQ(self.zeta[b]), mp.mpc(B[b]) if B[b] != INF else INF)
    def _eq(self, x, y, tol=None):
        tol = tol or mp.mpf(10)**(-mp.mp.dps//2 - 5)
        if x == INF or y == INF:
            return (x == INF or abs(x) > 1/tol) and (y == INF or abs(y) > 1/tol)
        return abs(x - y) < tol*(1 + abs(x))
    def u(self, zeta): return theta_u(zeta, self.tau, self.q)
    def xQ(self, zeta): return mob_apply(self.M, self.u(zeta))
    def _solve(self, beta):
        best = None
        for i in range(12):
            for k in range(12):
                z0 = mp.mpf(i + .5)/12 + (mp.mpf(k + .5)/12)*self.tau
                v = self.u(z0)
                if v == INF: continue
                dd = abs(v - beta)/(1 + abs(beta))
                if best is None or dd < best[0]: best = (dd, z0)
        z = mp.findroot(lambda z: self.u(z) - beta, best[1])
        return z

TP = [(0, 0), (1, 0), (0, 1), (1, 1)]

class Leg:
    def __init__(self, tg, L, Tidx, extra=None):
        extra = extra if extra is not None else int(os.environ.get('LATTES_EXTRA', 30))
        self.tg = tg; self.L = L; A, Bb, D = L; self.n = A*D; self.T = TP[Tidx]
        with mp.workdps(30):
            _, _, t0 = red_tau(mp.mpc(A), Bb + D*tg.tau); imt = float(t0.imag)
        self.dps = extra + int(1.5*imt) + 10
        with mp.workdps(self.dps):
            W1, W2 = mp.mpc(A), Bb + D*tg.tau
            self.w1, self.w2, self.tau = red_tau(W1, W2)
            self.q = mp.exp(1j*mp.pi*self.tau)
            Tz = mp.mpf(self.T[0])/2 + self.T[1]*tg.tau/2
            pts = []   # (value, B index, is_branch)
            # branch points: h = (e1*W1 + e2*W2)/2 ; h+T in half-period class
            for e1, e2 in TP:
                al = e1*A + e2*Bb + self.T[0]; be = e2*D + self.T[1]   # 2(h+T) = al + be tau
                k = tg.hp[(al % 2, be % 2)]
                h = (e1*W1 + e2*W2)/2
                pts.append((self.x(h), k, True))
            for b in tg.P:
                for i in range(A):
                    for jj in range(D):
                        z = tg.zeta[b] - Tz + i + jj*tg.tau
                        pts.append((self.x(z), b, False))
            self.pts = pts
            self.o = [sum(1 for _, k, _ in pts if k == b) for b in range(6)]
    def x(self, z):
        # snap numerical poles / zeros (trap C): |theta1| or value below 10^-(dps-10)
        v = theta_u(z/self.w1, self.tau, self.q)
        eps = mp.mpf(10)**(-(self.dps - 10))
        if v == INF or abs(v) > 1/eps: return INF
        if abs(v) < eps: return mp.mpc(0)
        return v
