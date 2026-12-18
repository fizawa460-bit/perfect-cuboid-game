"""Independent kite-share geometry (no project imports).
Smooth star: u at origin of H^2, link vertex k at distance L, angle k*pi/4.  K_u = union of u's 8 kites.
Along a ray from u the model distances to link vertices are ordered by angular distance (r-independent), so the
model Voronoi split is by angle; the radial set {d(x,q_j)<s} is an exact interval |r-r0|<t.  Area = int (cosh hi - cosh lo) dtheta."""
import math, numpy as np
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); cL, sL = math.cosh(L), math.sinh(L)
Rc = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3)))
def rmax(th):
    a = np.abs(((th + pi / 8) % (pi / 4)) - pi / 8)          # angular distance to nearest link vertex
    return np.arctanh((cL - 1) / (sL * np.cos(a)))
_cache = {}
def grid(N):
    if N not in _cache:
        th = (np.arange(N) + 0.5) * 2 * pi / N
        _cache[N] = (th, rmax(th), 2 * pi / N)
    return _cache[N]
def shares(P, s, N=1 << 16):
    """P: competitor positions (subset of 0..7). returns dict j-> area of {x in K_u: j angular-nearest in P, d(x,q_j)<s}"""
    th, R, dth = grid(N); P = sorted(set(P)); out = {}
    if not P: return out
    ang = np.array([k * pi / 4 for k in P])
    d = np.abs(((th[:, None] - ang[None, :]) + pi) % (2 * pi) - pi)
    am = np.argmin(d, 1)
    for i, j in enumerate(P):
        msk = am == i; a = d[msk, i]; Rm = R[msk]
        A = cL; B = sL * np.cos(a); m = np.sqrt(A * A - B * B)
        r0 = np.arctanh(B / A); ratio = math.cosh(s) / m
        t = np.arccosh(np.maximum(ratio, 1.0)); ok = ratio > 1
        lo = np.clip(r0 - t, 0, Rm); hi = np.clip(r0 + t, 0, Rm)
        val = np.where(ok & (hi > lo), np.cosh(hi) - np.cosh(lo), 0.0)
        out[j] = float(val.sum() * dth)
    return out
if __name__ == '__main__':
    th, R, dth = grid(1 << 16)
    print("area K_u", float(((np.cosh(R) - 1) * dth).sum()), 2 * pi / 3, "rmax(pi/8)", float(rmax(np.array([pi / 8]))[0]), Rc)
    for s in [0.9, 1.2, 1.3375, 2.5, 3.5]:
        print(s, shares([0], s), sum(shares(range(8), s).values()))
