# Independent implementation of the K-prof transport bound (auditor). numpy only.
import numpy as np
from math import pi, exp, log, sinh, cosh, tanh, sqrt
def eps(D): return -0.5*log(1-4*exp(-D))
def bt(D): return eps(D)/(2*exp(-D))
def JR(R, n=4000):
    r = tanh(R/2); x, w = np.polynomial.legendre.leggauss(n); rho = r*(x+1)/2
    return float(np.sum(w*(r/2)*(1-rho**2/r**2)*(2/(1-rho**2))**2))
def G2(R): return 0.5*JR(R)*(2-1/cosh(R))
_G2 = {}
def g2(R):
    if R not in _G2: _G2[R] = G2(R)
    return _G2[R]
def gl(a, b, n, panels):
    x, w = np.polynomial.legendre.leggauss(n); xs=[]; ws=[]
    e = np.linspace(a, b, panels+1)
    for lo, hi in zip(e[:-1], e[1:]):
        xs.append((hi-lo)/2*x+(hi+lo)/2); ws.append((hi-lo)/2*w)
    return np.concatenate(xs), np.concatenate(ws)
TH, THW = gl(0.0, pi, 8, 256)          # theta in [0,pi]; |sin| weight, doubled for [pi,2pi]
def snodes(L, d):
    s0 = min((L+d)/2, L); pts = [0.0, s0, L] if 0 < s0 < L else [0.0, L]
    xs=[]; ws=[]
    for a, b in zip(pts[:-1], pts[1:]):
        if b > a:
            x, w = gl(a, b, 20, 8); xs.append(x); ws.append(w)
    return np.concatenate(xs), np.concatenate(ws)
def E(T, L, d, R=2.0, mode='prof2', exact_exp=False, sharp=False):
    """mode: 'prof2' (sub's F with min(2Xc,2e^d X1)), 'sharpX' majorant monotone in L (X1 -> max(coshR, X1))."""
    tm1 = T - min((L+d)/2, L)          # min_s D(s) = tm+1
    tR = tm1 - R
    if tm1 - 1 < 5 or tR < 5: return float('inf')
    s, ws = snodes(L, d)
    m = np.minimum(np.exp(s), np.exp(d+L-s))
    # translation term
    e1 = eps(tm1)
    if sharp:
        Ds = T - np.log(m); ep = -0.5*np.log(1-4*np.exp(-Ds)); Etr = float(np.sum(ws*ep*np.exp(ep)))
    else:
        Etr = 2*exp(-T)*bt(tm1)*exp(e1)*float(np.sum(ws*m))
    # linear gradient term: (1/(pi sinh R)) * int |sin th| |w| dth, |w| <= 2 bt_R e^{-T} min(...)
    S = s[:, None]; t = np.cos(TH)[None, :]
    Xc = np.cosh(S)*cosh(R) + np.sinh(S)*sinh(R)*t
    X1 = np.cosh(L-S)*cosh(R) - np.sinh(L-S)*sinh(R)*t
    if mode == 'sharpX': X1 = np.maximum(X1, cosh(R))
    if exact_exp:
        dc = np.arccosh(np.maximum(Xc, 1)); d1 = np.arccosh(np.maximum(X1, 1))
        g = np.minimum(np.exp(dc), exp(d)*np.exp(d1))
    else:
        g = np.minimum(2*Xc, 2*exp(d)*X1)
    Fth = 2*np.sum(THW[None, :]*np.sin(TH)[None, :]*g, axis=1)       # int_0^{2pi} |sin| g
    Ilin = float(np.sum(ws*Fth*np.sinh(L-s)))
    Elin = 2*bt(tR)*exp(-T)*Ilin/(pi*sinh(R))
    # nonlinear (v) term
    eR = eps(tR); M = exp(2*eR)-1-2*eR; kR = M/eR**2
    I2 = float(np.sum(ws*m**2*np.sinh(L-s)))
    Enl = g2(R)*kR*(2*bt(tR)*exp(R)*exp(-T))**2*I2
    return Etr + Elin + Enl
