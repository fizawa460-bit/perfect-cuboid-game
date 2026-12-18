"""Two-ended transport bound (sub-rhof).  Pure functions, no project imports.
Path z(u), 0<=u<=L, from anchor c (depth >= T) to an end point of depth >= T - d
(d = 0: another A_T anchor; d = 1: point q of the unit disc of a vertex x of depth >= T).
Depth D_h is 1-Lipschitz, so tau(u) := inf depth on B(z(u),1) >= max(T-u, T-d-(L-u)) - 1.
eps(tau) <= -1/2 log(1-4e^{-tau}) <= 2 beta(tau_min) e^{-tau}, K1 at eps(tau_min) (both monotone),
E21.1(2):  d(G z1, A_{z0} z1) <= K1 * int_0^L eps(u) cosh(L-u) du  <=  2 beta K1 e^{1-T} I(L,d),
I(L,d) := int_0^L min(e^u, e^{d+L-u}) cosh(L-u) du   (closed form below).
Rotation (E21.1(3), exact arcsinh):  2 asinh( sinh(E/2) sinh s / sinh L^- ),  E = E(L^-) with d = 0, L^- = top."""
import math
L_ = math.acosh(1 + math.sqrt(2)); SEEDMAX = 4.8969; TAU = 5.0
def Kconst(e):
    rr = math.tanh(0.5); lam = 2 / (1 - rr * rr); ff = lam ** 2 * math.expm1(2 * e)
    K = (((2 / rr) * (e + rr * rr / 4 * ff) + rr * ff) / 2 + e) / e
    return K - 1 + math.exp(e)
def consts(tau):
    x = math.exp(-tau); e = -0.5 * math.log1p(-4 * x); return e / (2 * x), Kconst(e)
def I(L, d):
    u0 = (L + d) / 2
    if u0 >= L: return 0.5 * (L * math.exp(L) + math.sinh(L))          # one-ended (old) integral
    p1 = 0.5 * (u0 * math.exp(L) + (math.exp(2 * u0 - L) - math.exp(-L)) / 2)
    v0 = L - u0; p2 = math.exp(d) * 0.5 * ((math.exp(2 * v0) - 1) / 2 + v0)
    return p1 + p2
def taumin(T, L, d): return T - min((L + d) / 2, L) - 1
def direct2(T, L, d, sharp=True, tau_fixed=TAU):
    tm = taumin(T, L, d)
    if tm < TAU: return math.inf
    b, K1 = consts(tm if sharp else tau_fixed)
    return 2 * b * K1 * math.exp(1 - T) * I(L, d)
def err2(T, s, La, d, sharp=True, asinh=True):
    top = max(La, SEEDMAX); E = direct2(T, top, 0, sharp)
    if E >= L_: return math.inf
    x = math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
    rot = 2 * math.asinh(x) if asinh else 2 * x
    return direct2(T, s, d, sharp) + rot
