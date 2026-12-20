"""Integer-arithmetic Newton/residual + Montes shift, incl. 7-power tower.
Polynomial coefficients are Gaussian integers (A,B). Global scaling by a
constant is allowed (segments slopes/lengths and residual roots unchanged).
Tower level m (ell=7 only): coeff k is sum_r S[k][r] * pi_m^r, pi_m^(7^m)=7,
S[k][r] Gaussian integers, r=0..7^m-1. v_m(pi_m)=1, v_m(7)=7^m."""
from fractions import Fraction
from math import comb, gcd
from ff import FF, factor_degrees, pgcd, pderiv, deg as fdeg

F49 = FF(7, True)


def vp_int(n, p):
    if n == 0:
        return None
    n = abs(n); v = 0
    # chunked division
    for chunk in (64, 32, 16, 8, 4, 2, 1):
        pc = p ** chunk
        while n % pc == 0:
            n //= pc; v += chunk
    return v


def integerize(coeffs):
    """Gaussian rationals -> Gaussian integers by common denominator."""
    dens = []
    for a, b in coeffs:
        dens.append(a.denominator); dens.append(b.denominator)
    D = 1
    for d in dens:
        D = D * d // gcd(D, d)
    out = [(int(a * D), int(b * D)) for a, b in coeffs]
    return out, D


def gmul(c, d):
    a, b = c; e, f = d
    return (a * e - b * f, a * f + b * e)


def gpow(c, k):
    r = (1, 0)
    while k:
        if k & 1:
            r = gmul(r, c)
        c = gmul(c, c); k >>= 1
    return r


# ---- valuations / unit parts for Gaussian integers, primes above 2,3,5,7 ----
# prime spec: (ell, label, pi, FF residue, i_mod or None)
# Base field K=Q(i), v_p normalized v(pi)=1.
PRIMES = [
    (2, "(1+i)", (1, 1), FF(2, False), 1),
    (3, "(3)", (3, 0), FF(3, True), None),
    (5, "(2+i)", (2, 1), FF(5, False), 3),
    (5, "(2-i)", (2, -1), FF(5, False), 2),
    (7, "(7)", (7, 0), F49, None),
]


def val_int(S, prime):
    A, B = S
    if A == 0 and B == 0:
        return None
    ell, label, pi, F, i_mod = prime
    if ell in (3, 7):
        va = vp_int(A, ell); vb = vp_int(B, ell)
        return min(x for x in (va, vb) if x is not None)
    if ell == 2:
        norm = A * A + B * B
        return (norm & -norm).bit_length() - 1
    if ell == 5:
        # v_pi(S): S divisible by pi^k in Z[i] iff A+alpha*B = 0 mod 5^k,
        # alpha = 5-adic sqrt(-1), alpha = i_mod mod 5.
        # Hensel lift alpha mod 5^K adaptively.
        K = 8
        while True:
            alpha = i_mod; mod = 5; target = 5 ** K
            while mod < target:
                mod2 = mod * mod
                alpha = (alpha - (alpha * alpha + 1) * pow(2 * alpha, -1, mod2)) % mod2
                mod = mod2
            T = (A + alpha * B) % target
            if T != 0:
                return vp_int(T, 5)
            K *= 2
            assert K <= 4096
    raise ValueError(ell)


def unit_int(S, prime):
    """Reduction of S/pi^v in residue field, S Gaussian integer nonzero."""
    ell, label, pi, F, i_mod = prime
    v = val_int(S, prime)
    assert v is not None
    A, B = S
    if ell in (3, 7):
        pv = ell ** v
        assert A % pv == 0 and B % pv == 0
        return (A // pv) % ell + ell * ((B // pv) % ell)
    if ell == 2:
        # u = S/(1+i)^v = S*(1-i)^v/2^v ; reduction = a+b mod 2, u=a+bi rational
        num = gmul(S, gpow((1, -1), v))
        s = num[0] + num[1]
        # (a+b) = s/2^v, v2(s) should equal v
        assert vp_int(s, 2) == v, (S, v, s)
        return (s >> v) & 1 if s >= 0 else ((-s) >> v) & 1
    if ell == 5:
        # u = S/pi^v = S*conj(pi)^v/5^v, Gaussian integer
        num = gmul(S, gpow((pi[0], -pi[1]), v))
        den = 5 ** v
        assert num[0] % den == 0 and num[1] % den == 0
        a, b = num[0] // den, num[1] // den
        return (a + i_mod * b) % 5
    raise ValueError(ell)


def segments_from_pts(pts, units, F):
    """pts: list (k, v or None); units: list residue element or None.
    Return segment dicts with residual polynomial R over F."""
    hull = []
    for k, v in pts:
        if v is None:
            continue
        p = (k, v)
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x2) >= (p[1] - y2) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    segs = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        L = x2 - x1
        slope = Fraction(y2 - y1, L)
        rho = -slope
        d = rho.denominator
        assert L % d == 0, (L, rho)
        rdeg = L // d
        R = [0] * (rdeg + 1)
        for kk in range(rdeg + 1):
            i = x1 + d * kk
            if pts[i][1] is not None and Fraction(pts[i][1]) == y1 + slope * (i - x1):
                R[kk] = units[i]
        assert R[0] != 0 and R[-1] != 0
        seg = dict(i0=x1, i1=x2, L=L, slope=slope, rho=rho, d=d, rdeg=rdeg, R=R, F=F)
        g = pgcd(F, R, pderiv(F, R)) if rdeg >= 1 else [1]
        seg['separable'] = (fdeg(g) == 0)
        degs, fac = factor_degrees(F, R)
        seg['factor_degrees'] = degs
        seg['factors'] = fac
        segs.append(seg)
    return segs


def ordinary_segments(coeffs, prime):
    pts = [(k, val_int(c, prime)) for k, c in enumerate(coeffs)]
    units = [unit_int(c, prime) if pts[k][1] is not None else None
             for k, c in enumerate(coeffs)]
    return segments_from_pts(pts, units, prime[3])


def shift_ordinary(coeffs, prime, rho, a0):
    """G(z) = pi^C * P(pi^rho*(a0+z)), integer coeffs. rho integer, a0 in Z[i].
    C chosen so all pi exponents >=0. Roots/slopes/residual roots as P-shift."""
    assert rho.denominator == 1
    rho = int(rho)
    n = len(coeffs) - 1
    pi = prime[2]
    C = max(0, -rho * n)
    # scaled coeffs c_i' = c_i * pi^(rho*i+C)
    scaled = []
    for i, c in enumerate(coeffs):
        scaled.append(gmul(c, gpow(pi, rho * i + C)))
    # Taylor shift by a0
    powers = [(1, 0)]
    for _ in range(n):
        powers.append(gmul(powers[-1], a0))
    out = [(0, 0)] * (n + 1)
    for i, c in enumerate(scaled):
        if c == (0, 0):
            continue
        for k in range(i + 1):
            coef = comb(i, k)
            t = gmul(c, powers[i - k])
            out[k] = (out[k][0] + coef * t[0], out[k][1] + coef * t[1])
    return out


# ---- ell=7 tower ----
class TowerPoly:
    def __init__(self, m, coeffs):
        # coeffs[k] = list length 7^m of Gaussian integers
        self.m = m
        self.N = 7 ** m
        self.coeffs = coeffs
        assert all(len(c) == self.N for c in coeffs)

    @classmethod
    def from_ordinary(cls, coeffs):
        return cls(0, [[c] for c in coeffs])

    def pts_units(self):
        prime7 = [p for p in PRIMES if p[0] == 7][0]
        pts, units = [], []
        for k, groups in enumerate(self.coeffs):
            best = None; bestr = None; bestS = None
            for r, S in enumerate(groups):
                if S == (0, 0):
                    continue
                v = self.N * val_int(S, prime7) + r
                if best is None or v < best:
                    best, bestr, bestS = v, r, S
            pts.append((k, best))
            units.append(unit_int(bestS, prime7) if best is not None else None)
        return pts, units

    def segments(self):
        pts, units = self.pts_units()
        return segments_from_pts(pts, units, F49)

    def shift(self, seg, alpha):
        """Substitute var = pi_{m'}^A * (a + newvar), where rho=A/d,
        d=1 (m'=m, beta=alpha) or d=7 (m'=m+1, beta^7=alpha, beta=alpha^7).
        alpha = residual root in F49. Returns TowerPoly level m'."""
        rho = seg['rho']; d = rho.denominator; A = rho.numerator
        if d == 1:
            mp = self.m; beta = alpha
        elif d == 7:
            mp = self.m + 1; beta = F49.pow(alpha, 7)
            assert F49.pow(beta, 7) == alpha
        else:
            raise ValueError(f"tower shift d={d} not implemented")
        a0 = (beta % 7, beta // 7)
        Np = 7 ** mp
        n = len(self.coeffs) - 1
        # exponent offset to clear negative 7 powers: E = base_r + A*(i-k),
        # base_r = 7r if mp>m else r. q=floor(E/Np); scale by 7^Q, Q=-min q.
        # Compute min q first
        min_q = 0
        for i in range(n + 1):
            for r in range(self.N):
                if self.coeffs[i][r] == (0, 0):
                    continue
                base_r = 7 * r if mp > self.m else r
                for k in range(i + 1):
                    # var = pi_mp^A (a0+newvar): coeff of newvar^k has
                    # pi_mp exponent base_r + A*(i-k) + A*k = base_r + A*i
                    E = base_r + A * i
                    q = E // Np
                    if q < min_q:
                        min_q = q
        Q = -min_q
        powers = [(1, 0)]
        for _ in range(n):
            powers.append(gmul(powers[-1], a0))
        out = [[(0, 0)] * Np for _ in range(n + 1)]
        for i in range(n + 1):
            for r in range(self.N):
                S = self.coeffs[i][r]
                if S == (0, 0):
                    continue
                base_r = 7 * r if mp > self.m else r
                for k in range(i + 1):
                    E = base_r + A * i
                    R = E % Np; q = E // Np + Q
                    coef = comb(i, k) * (7 ** q)
                    t = gmul(S, powers[i - k])
                    old = out[k][R]
                    out[k][R] = (old[0] + coef * t[0], old[1] + coef * t[1])
        return TowerPoly(mp, out)
