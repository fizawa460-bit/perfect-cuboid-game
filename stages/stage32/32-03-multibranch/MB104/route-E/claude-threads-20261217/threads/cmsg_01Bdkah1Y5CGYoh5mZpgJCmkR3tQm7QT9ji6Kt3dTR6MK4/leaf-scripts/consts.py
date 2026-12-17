r"""sub-leaf.md: geometric constants and the per-corner weight LP with the coast charge eps*(s-1).
 l = arccosh(1+sqrt2) (edge = min cone distance), l0 = 2l (systole), alpha = 2pi/l0, gd = Gudermannian.
 (B) bump lemma: coast length >= 2 gd(min(u0, l)) cosh u0 (m>=3, u0 = R - d(C, gamma)),
     >= 4 gd(l/2) cosh R (m=2),  >= pi sinh R (m=1).
 (C) collar lemma: m >= 2 E(d(C,gamma) - t*),  E(x) = exp int_0^x dv/(alpha + tanh v),  t*: cosh t + alpha sinh t = 2.
"""
import math, itertools
from fractions import Fraction as Fr
L = math.acosh(1 + math.sqrt(2)); L0 = 2 * L; AL = 2 * math.pi / L0
def gd(x): return 2 * math.atan(math.tanh(x / 2))
def bisect(f, lo, hi, n=200):
    for _ in range(n):
        m = (lo + hi) / 2
        if f(m) > 0: hi = m
        else: lo = m
    return hi
TSTAR = bisect(lambda t: math.cosh(t) + AL * math.sinh(t) - 2, 0, 2)
def coast_min(u0):      # lemma B, m >= 3
    return 2 * gd(min(u0, L)) * math.cosh(u0) if u0 > 0 else 0.0
def ustar(Estar):       # coast <= (Estar-1) edges of length l  =>  u0 <= ustar
    Lmax = (Estar - 1) * L
    return bisect(lambda u: coast_min(u) - Lmax, 1e-9, 20)
def logE(x, n=4000):
    if x <= 0: return 0.0
    h = x / n; return sum(h / (AL + math.tanh((i + 0.5) * h)) for i in range(n))
def delta(r): return r - math.acosh(math.cosh(r) / math.cosh(L / 2))
# ---- weights: per corner (2-s)/2 + eps (s-1); cyclic star of d positions (True = in Omega_r) ----
def runs(lab):
    d = len(lab)
    if all(lab) or not any(lab): return None
    k = lab.index(False); Lb = lab[k:] + lab[:k]; out = []; s = 0
    for x in Lb + [False]:
        if x: s += 1
        elif s: out.append(s); s = 0
    return out
def maxout(lab):
    d = len(lab); best = 0
    for i in range(d):
        k = 0
        while k < d and not lab[(i + k) % d]: k += 1
        best = max(best, k)
    return best
def weights(eps):
    K = {}
    for d, tag in ((8, 's'), (4, 'c')):
        for lab in itertools.product([False, True], repeat=d):
            lab = list(lab); R = runs(lab)
            if R is None: continue
            w = sum(Fr(2 - s, 2) + eps * (s - 1) for s in R); m = maxout(lab)
            for n in range(2, min(m, 7) + 1): K[(tag, n)] = max(K.get((tag, n), Fr(-99)), w)
            K[(tag, 'f')] = max(K.get((tag, 'f'), Fr(-99)), w)
    return K
if __name__ == '__main__':
    print("l=%.5f l0=%.5f alpha=%.5f  t*=%.4f  delta(5)=%.4f delta(inf)=%.4f  max_{r>=5} delta=%.4f" % (
        L, L0, AL, TSTAR, delta(5), math.log(math.cosh(L / 2)), max(delta(5 + 0.01 * i) for i in range(3000))))
    print("bump constants: 2gd(l)=%.4f (m>=3, u0>=l), 4gd(l/2)=%.4f (m=2)" % (2 * gd(L), 4 * gd(L / 2)))
    for Es in (3, 4, 5, 6, 7):
        print("  E*=%d (coast <= %d edges = %.3f): u* = %.4f ; shift u*+t*+0.27 = %.3f" % (Es, Es - 1, (Es - 1) * L, ustar(Es), ustar(Es) + TSTAR + 0.27))
    print("E(x): x=5,10,15: %.3f %.3f %.3f ; asymptotic rate 1/(1+alpha) = %.4f" % (math.exp(logE(5)), math.exp(logE(10)), math.exp(logE(15)), 1 / (1 + AL)))
    base = weights(Fr(0))
    for eps in (Fr(0), Fr(1, 2), Fr(3, 5), Fr(3, 4), Fr(1)):
        K = weights(eps)
        print("eps=%s: shell K_n" % eps, [str(K[('s', n)]) for n in range(2, 8)], " floor smooth", str(K[('s', 'f')]),
              " cone K^c_n", [str(K.get(('c', n), '-')) for n in range(2, 8)], " cone floor", str(K[('c', 'f')]))
