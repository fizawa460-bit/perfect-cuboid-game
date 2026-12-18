"""Smooth vertex u at origin of H^2 (hyperboloid); link vertices q_k at distance l, angle k*pi/4.
K_u = Dirichlet cell of u w.r.t. q_0..q_7 (= union of its 8 kites, area 2pi/3).
share(S, j, s) = area{x in K_u : d(x,q_j) < s, d(x,q_j) <= d(x,q_i) for i in S}  (ties measure 0)."""
import math, numpy as np
pi = math.pi
L = math.acosh(1 + math.sqrt(2))
Rc = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3)))
Q = np.array([[math.cosh(L), math.sinh(L) * math.cos(k * pi / 4), math.sinh(L) * math.sin(k * pi / 4)] for k in range(8)])
def grid(n):
    # polar grid over one sector [0, pi/8] of K_u boundary radius rho(th) (bisector with q_0), mirrored to all 16 sectors
    pts = []; w = []
    ths = (np.arange(n) + 0.5) * (2 * pi) / (16 * n)   # th in [0, pi/8)
    for th in ths:
        # boundary: d(x,u)=d(x,q0) with x at angle th: cosh r = cosh L cosh r - sinh L sinh r cos th -> tanh r = (cosh L -1)/(sinh L cos th)
        R = math.atanh((math.cosh(L) - 1) / (math.sinh(L) * math.cos(th)))
        rs = (np.arange(n) + 0.5) * R / n
        for r in rs:
            pts.append((r, th)); w.append(math.sinh(r) * (R / n) * (2 * pi / (16 * n)))
    pts = np.array(pts); w = np.array(w)
    # 16 images: rotations by k*pi/4 and reflection th->-th
    allp = []; allw = []
    for k in range(8):
        for sg in (1, -1):
            th = sg * pts[:, 1] + k * pi / 4
            allp.append(np.stack([np.cosh(pts[:, 0]), np.sinh(pts[:, 0]) * np.cos(th), np.sinh(pts[:, 0]) * np.sin(th)], 1)); allw.append(w)
    X = np.concatenate(allp); W = np.concatenate(allw)
    D = np.arccosh(np.maximum(X[:, :1] * Q[:, 0] - X[:, 1:2] * Q[:, 1] - X[:, 2:3] * Q[:, 2], 1.0))   # (N,8)
    return D, W
_G = {}
def G(n):
    if n not in _G: _G[n] = grid(n)
    return _G[n]
def shares(S, s, n=200):
    """dict j -> share for j in S"""
    D, W = G(n); S = list(S)
    if not S: return {}
    sub = D[:, S]; am = np.argmin(sub, 1); mn = sub[np.arange(len(sub)), am]
    out = {}
    for i, j in enumerate(S):
        out[j] = float(W[(am == i) & (mn < s)].sum())
    return out
if __name__ == '__main__':
    D, W = G(200); print("area K_u %.6f vs 2pi/3 %.6f  Rc %.4f" % (W.sum(), 2 * pi / 3, Rc))
    for s in [1.0, 1.2, 1.5, 1.8, 2.0, 2.4]:
        print(s, shares([0], s), shares(range(8), s)[0] * 8)
