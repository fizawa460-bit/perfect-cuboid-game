r"""Model: erosion of a binary tree of pants with all cuffs l0 (= the per-level extremal configuration of P'').
Front speed through the tree: D = lim f_n / n, f_n(x) = min over child cuff and exit point of
  [ d((X, x), (Y, y)) + f_{n-1}(y on Y, feet of Y at tau, tau + l0/2) ],
  cosh d = cosh h cosh(x - f) cosh y - eps sinh(x - f) sinh y  (common perpendicular h between two cuffs).
Area at distance >= v from the leaves ~ 2^{-v/D}  =>  model decay rate kappa = ln 2 / D.
Uniform twist tau (adversary takes the worst tau, both orientation signs eps)."""
import math
import numpy as np
l = math.acosh(1 + math.sqrt(2)); l0 = 2 * l
ch = math.cosh(l0 / 2); sh = math.sinh(l0 / 2)
h = math.acosh((ch + ch * ch) / (sh * sh))
N = 240
xs = np.arange(N) * l0 / N
def step_cost():
    # C[i, j]: cost from coordinate xs[i] (relative to foot f=0) to coordinate xs[j] on Y (relative to F_YX); min over lifts
    best = np.full((N, N), np.inf)
    for kx in (-1, 0, 1):
        for ky in (-1, 0, 1):
            X = (xs + kx * l0)[:, None]; Y = (xs + ky * l0)[None, :]
            for eps in (1,):
                c = np.cosh(h) * np.cosh(X) * np.cosh(Y) - eps * np.sinh(X) * np.sinh(Y)
                best = np.minimum(best, np.arccosh(np.maximum(c, 1)))
    return best
C = step_cost()
def speed(tau_idx, eps_flip, n=200):
    f = np.zeros(N)                                  # f(x): cost-to-leaves from abs coordinate x on current cuff
    sh_half = N // 2
    vals = []
    for it in range(n):
        # child feet on current cuff at 0 and l0/2 (abs coords); relative coordinate x - foot
        # next cuff Y: coordinate y relative to F_YX; its own child feet at tau, tau + l0/2 -> f evaluated at y - tau
        g = np.roll(f, tau_idx)                    # g[y] = f(y - tau) : cost-to-go after arriving at y on Y
        if eps_flip: g = g[(-np.arange(N)) % N]     # orientation reversal on Y
        cand = (C + g[None, :]).min(axis=1)         # from relative x to Y
        f_new = np.minimum(cand, np.roll(cand, sh_half))   # choose child at foot 0 or l0/2
        vals.append(f_new.min()); f = f_new
    return (vals[-1] - vals[-51]) / 50
if __name__ == '__main__':
    print("l0=%.4f h(cuff-cuff)=%.4f  aligned rate ln2/h = %.4f   1/sigma = %.4f" % (l0, h, math.log(2) / h, l0 / math.hypot(l0, 2 * math.pi)))
    worst = (0, None)
    for eps_flip in (0, 1):
        for ti in range(0, N // 2 + 1, 6):
            D = speed(ti, eps_flip)
            if D > worst[0]: worst = (D, (ti * l0 / N, eps_flip))
            if ti % 24 == 0: print("eps_flip=%d tau=%.3f  D=%.4f  rate=%.4f" % (eps_flip, ti * l0 / N, D, math.log(2) / D))
    print("slowest: D=%.4f at tau=%.3f flip=%d  -> model rate ln2/D = %.4f" % (worst[0], worst[1][0], worst[1][1], math.log(2) / worst[0]))
