"""Lattes line (E47 s6.2 / nonlattice_routes s2.3) -- CM enumeration library.

E = C/Z[i]  (y^2 = x^3 - x, x_E(E[2]) = {inf,0,1,-1}, T0=(1+i)/2 <-> x=0).
Leg of degree n:  E' = C/L, L subset Z[i] of index n, psi = id: C/L -> C/Z[i],
phi = psi + T (T in E[2]),  p = x_E o phi o x'^{-1},  x': E' -> V0 = E'/(+-1).
chi'' set S(L) = x'( {z : 2z = T0 mod Z[i]} mod L ) = x'( (1+i)/4 + (1/2)Z[i]  mod L ),  |S| = 2n.
(independent of T and of [i]).  Labels of E'[2]: z in (1/2)L, class of 2z=x+iy mod (1+i):
   x+y even -> chi0-class, odd -> chi'-class (up to the choice of T, which swaps classes).
"""
import mpmath as mp
from math import gcd

def hnf_lattices(n):
    """all sublattices of Z[i] of index n, as (A,B,D): basis A, B+D i, A*D=n, 0<=B<A"""
    out = []
    for A in range(1, n+1):
        if n % A: continue
        D = n // A
        for B in range(A):
            out.append((A, B, D))
    return out

def hnf_of(v1, v2):
    """HNF (A,B,D) of the lattice spanned by gaussian ints v1,v2 (as python complex ints)."""
    a1, b1 = int(v1.real), int(v1.imag)
    a2, b2 = int(v2.real), int(v2.imag)
    # row-reduce on imaginary parts
    while b2 != 0:
        q = b1 // b2
        a1, b1, a2, b2 = a2, b2, a1 - q*a2, b1 - q*b2
    # now v2 = (a2, 0) real, v1=(a1,b1)
    A = abs(a2); D = abs(b1)
    if b1 < 0: a1 = -a1
    B = a1 % A
    return (A, B, D)

def canon_unit(L):
    """canonical rep of {L, iL} (iL = i*L; -L = L)"""
    A, B, D = L
    iL = hnf_of(complex(0, A), complex(-D, B))
    return min(L, iL)

def red_tau(w1, w2):
    """reduce basis (w1,w2) so that tau=w2/w1 is in the standard fundamental domain"""
    tau = w2 / w1
    if tau.imag < 0:
        w2 = -w2; tau = -tau
    for _ in range(10000):
        m = mp.nint(tau.real)
        w2 = w2 - m*w1; tau = w2/w1
        if abs(tau) < 1 - mp.mpf(10)**(-mp.mp.dps//2):
            w1, w2 = w2, -w1; tau = w2/w1
        else:
            break
    return w1, w2, tau

class Leg:
    """one leg: lattice L=(A,B,D) of index n"""
    def __init__(self, L, extra_dps=30):
        self.L = L
        A, B, D = L
        self.n = A*D
        w1 = mp.mpc(A, 0); w2 = mp.mpc(B, D)
        # precision: Legendre parameter ~ 16 exp(-pi Im tau)
        with mp.workdps(30):
            _, _, t0 = red_tau(w1, w2)
            imt = float(t0.imag)
        self.dps = extra_dps + int(1.5 * imt) + 10
        with mp.workdps(self.dps):
            self.w1, self.w2, self.tau = red_tau(mp.mpc(A, 0), mp.mpc(B, D))
            self.q = mp.exp(1j*mp.pi*self.tau)
            # 2-torsion: zeta in {0,1/2,tau/2,(1+tau)/2}
            self.tors = []
            for (e1, e2) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
                z2 = e1*self.w1 + e2*self.w2            # = 2z, a gaussian integer
                x, y = int(mp.nint(z2.real)), int(mp.nint(z2.imag))
                cls = (x + y) % 2                        # 0: chi0 class (with T=0)
                val = self.u_zeta(mp.mpf(e1)/2 + mp.mpf(e2)/2*self.tau) if (e1, e2) != (0, 0) else mp.inf
                self.tors.append((val, cls, (e1, e2)))
            self.valid = len(set(c for _, c, _ in self.tors)) == 2
            self.S = self.chi2_points() if self.valid else None

    def u_zeta(self, zeta):
        # reduce zeta mod (1,tau)
        k = mp.floor(zeta.imag / self.tau.imag + mp.mpf(1)/2)
        zeta = zeta - k*self.tau
        zeta = zeta - mp.floor(zeta.real + mp.mpf(1)/2)
        t1 = mp.jtheta(1, mp.pi*zeta, self.q)
        t2 = mp.jtheta(2, mp.pi*zeta, self.q)
        if t1 == 0: return mp.inf
        return (t2/t1)**2

    def chi2_points(self):
        A, B, D = self.L
        # reps r of Z[i]/2L, 2L has HNF (2A, 2B+2Di); pair r with -(1+i)-r
        seen = set(); pts = []
        def red(x, y):
            k = y // (2*D); y -= k*2*D; x -= k*2*B
            return (x % (2*A), y)
        for y in range(2*D):
            for x in range(2*A):
                if (x, y) in seen: continue
                m = red(-1 - x, -1 - y)
                seen.add((x, y)); seen.add(m)
                z = (mp.mpc(1, 1)/4 + mp.mpc(x, y)/2)
                # zeta coordinate: z = s1*w1 + s2*w2 (real s1,s2) -> zeta = z/w1
                pts.append(self.u_zeta(z / self.w1))
        assert len(pts) == self.n * 2, (len(pts), self.n)
        return pts

    def configs(self):
        """yield (name, X(chi0 pair as tors idx in order A,B), C idx, u idx). Normalization A->0, B->inf, C->1."""
        cls = [c for _, c, _ in self.tors]
        K = [i for i in range(4) if cls[i] == cls[0]]   # coset of order-2 kernel containing 0
        Kc = [i for i in range(4) if cls[i] != cls[0]]
        out = []
        for X, Y in [(K, Kc), (Kc, K)]:
            for (Ai, Bi) in [(X[0], X[1]), (X[1], X[0])]:
                for Ci, ui in [(Y[0], Y[1]), (Y[1], Y[0])]:
                    out.append((Ai, Bi, Ci, ui))
        return out

def mobius_to_0inf1(A, B, C):
    """w -> (w-A)(C-B)/((w-B)(C-A)) : A->0, B->inf, C->1; factors containing inf dropped. w finite."""
    inf = mp.inf
    def f(w):
        num = (w - A) if A != inf else 1
        num = num * ((C - B) if (B != inf and C != inf) else 1)
        den = (w - B) if B != inf else 1
        den = den * ((C - A) if (A != inf and C != inf) else 1)
        return num / den
    return f
