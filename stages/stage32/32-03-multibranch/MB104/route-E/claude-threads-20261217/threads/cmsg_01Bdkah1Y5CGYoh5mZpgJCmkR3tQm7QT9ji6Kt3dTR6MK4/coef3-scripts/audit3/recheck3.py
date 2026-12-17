# independent recheck of sub-coef3 numbers: unsimplified integrals, own fixed point, fine T grid
import math
src = open('/home/user/work/chain22.py').read(); head = src[:src.index('L10 = log(10)')]
g = {}; exec(compile(head.replace('EPS0 = 0.2\n', 'EPS0 = 0.13\n'), 'm', 'exec'), g)
ch = g['chain'](); R0 = ch['R0']
L, K1, BETA, GAMMA, HFAC, A_V = g['L'], g['K1'], g['BETA'], g['GAMMA'], g['HFAC'], g['A_V']
eps, logNv, lse, lsinh = g['eps'], g['logNv'], g['lse'], g['lsinh']
al = g['ALPHA']; sig = math.sqrt(1 + al*al); c = 1/sig; r1 = math.asinh(1/sig)
EPS0, TAU, SEEDMAX = 0.13, 5.0, 4.8969
log = math.log
def kap(T): return 1 + log(BETA*K1/L) + log((1 + HFAC*GAMMA)*T + 0.5)
def integ(T, S, n=400):   # K1 * int_0^S eps(T-u-1) cosh(S-u) du, Simpson
    if S <= 0: return 0.0
    h = S/n; tot = 0
    for i in range(n+1):
        u = i*h; w = 1 if i in (0, n) else (4 if i % 2 else 2)
        tot += w*eps(T-u-1)*math.cosh(S-u)
    return K1*tot*h/3
def err(T, S):            # S = length from pinned anchor to the point q
    Lam = T - kap(T); top = max(Lam, SEEDMAX)
    rot = 0
    for j in range(41):
        Lm = L + (top - L)*j/40
        E = integ(T, Lm, 200)
        assert E < L, (T, Lm, E)   # E^- <= l_min (backward step)
        rot = max(rot, 2*math.sinh(E/2)*math.sinh(S)/math.sinh(Lm))
    return integ(T, S) + rot
def rho_f(T):
    lo, hi = 0.0, T
    for _ in range(40):
        m = (lo+hi)/2
        if T - m - 2 >= TAU and err(T, m+1) < EPS0: lo = m
        else: hi = m
    return lo
if __name__ == '__main__':
    for T in (R0+0.5, 20, 30, 37, 40, 50, 60, 100):
        Lam = T - kap(T); rho = (Lam - L)/2; rf = rho_f(T)
        print("T=%.2f Lam=%.2f rho=%.2f rho_f(exact)=%.3f  Lam-rho_f=%.3f" % (T, Lam, rho, rf, Lam - rf))
