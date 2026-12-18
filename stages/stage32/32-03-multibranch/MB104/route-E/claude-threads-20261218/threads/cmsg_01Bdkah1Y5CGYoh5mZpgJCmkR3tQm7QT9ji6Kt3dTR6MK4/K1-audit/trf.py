# Fast exact-in-t version of tr.E (piecewise-linear min/max integrated exactly by breakpoints).
import numpy as np
from math import pi, exp, log, sinh, cosh, tanh
from tr import eps, bt, g2
_x, _w = np.polynomial.legendre.leggauss(16)
def snodes(L, d, panels=6):
    s0 = min((L+d)/2, L); pts = [0.0, s0, L] if 0 < s0 < L else [0.0, L]
    xs=[]; ws=[]
    for a, b in zip(pts[:-1], pts[1:]):
        e = np.linspace(a, b, panels+1)
        for lo, hi in zip(e[:-1], e[1:]):
            xs.append((hi-lo)/2*_x+(hi+lo)/2); ws.append((hi-lo)/2*_w)
    return np.concatenate(xs), np.concatenate(ws)
def tint(s, L, d, R, sharpX):
    # 2 * int_{-1}^{1} min(2Xc, 2e^d X1~) dt, Xc = a1 + b1 t, X1 = a2 + b2 t (b2<0), X1~ = max(coshR, X1) if sharpX
    cR, sR, ed = cosh(R), sinh(R), exp(d)
    a1 = 2*np.cosh(s)*cR; b1 = 2*np.sinh(s)*sR
    a2 = 2*ed*np.cosh(L-s)*cR; b2 = -2*ed*np.sinh(L-s)*sR; c = 2*ed*cR
    def g(t):
        y2 = a2[:, None] + b2[:, None]*t
        if sharpX: y2 = np.maximum(y2, c)
        return np.minimum(a1[:, None] + b1[:, None]*t, y2)
    with np.errstate(divide='ignore', invalid='ignore'):
        cand = [np.full_like(s, -1.0), np.full_like(s, 1.0),
                (a2 - a1)/(b1 - b2),            # lin1 = lin2
                (c - a2)/b2,                    # lin2 = const
                (c - a1)/b1]                    # lin1 = const
    P = np.stack(cand, axis=1); P = np.where(np.isfinite(P), P, -1.0); P = np.clip(P, -1, 1); P.sort(axis=1)
    G = g(P)
    return 2*np.sum((G[:, 1:] + G[:, :-1])/2*(P[:, 1:] - P[:, :-1]), axis=1)
def E(T, L, d, R=2.0, sharpX=True):
    tm1 = T - min((L+d)/2, L); tR = tm1 - R
    if tm1 - 1 < 5 or tR < 5: return float('inf')
    s, ws = snodes(L, d)
    m = np.minimum(np.exp(s), np.exp(d+L-s))
    Etr = 2*exp(-T)*bt(tm1)*exp(eps(tm1))*float(np.sum(ws*m))
    Ilin = float(np.sum(ws*tint(s, L, d, R, sharpX)*np.sinh(L-s)))
    Elin = 2*bt(tR)*exp(-T)*Ilin/(pi*sinh(R))
    eR = eps(tR); kR = (exp(2*eR)-1-2*eR)/eR**2
    Enl = g2(R)*kR*(2*bt(tR)*exp(R)*exp(-T))**2*float(np.sum(ws*m**2*np.sinh(L-s)))
    return Etr + Elin + Enl
