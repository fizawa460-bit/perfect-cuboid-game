"""[sub-Cterm] Lemma N3 Koebe condition with the 4-fold symmetric (class S^(4)) Goluzin bound.
Disc coordinate s, good vertex e at 0.  Ghat holomorphic on |s|<tanh(1/2), |Ghat s - s| <= delta(|s|) = t(1-|s|^2)/(1-t|s|),
t = tanh(eps0/2).  H = (pi_F - c)^{1/4} univalent on |s| < R = tanh(d/4), d = 2.4485 (Gamma_F orbit distance), and
H(i s) = i H(s) (Stab(e) = <x^2> = rotation by pi/2).  H = s k(s).
  arg(H(Gs)/H(s)) = arg(Gs/s) + Im[log k(Gs) - log k(s)]
  |arg(Gs/s)| <= asin(delta/r);   |log k(Gs) - log k(s)| <= delta * D(r+delta)
  old  D(x) = 2/(R - x)                      (Goluzin for S: |f'/f - 1/z| <= 2/(1-|z|))
  new  D(x) = 2 x^3/(R^4 - x^4)              (f in S^(4): f(z) = g(z^4)^{1/4}, g in S, chain rule)
Condition (A): asin(delta/r) + delta*D(r+delta) < pi/4 (width < pi/2).  Side conditions reconstructed from the notes:
 (B) 2 atanh(r) < l/2 (discs disjoint), (C) Cauchy |G'-1| < 1 on |s|<=r, (D) r+delta < R, (E) delta < r."""
import math
L = math.acosh(1 + math.sqrt(2)); d = 2.448452; R = math.tanh(d / 4); RG = math.tanh(0.5)
def delta(x, t): return t * (1 - x * x) / (1 - t * x)
def condA(r, eps, new):
    t = math.tanh(eps / 2); dl = delta(r, t); x = r + dl
    if dl >= r or x >= R: return math.inf
    D = 2 * x ** 3 / (R ** 4 - x ** 4) if new else 2 / (R - x)
    return math.asin(dl / r) + dl * D
def cauchy(r, eps, n=400):
    """sup_{|s|<=r} |G'(s)-1| <= min_rho max_{|zeta-s|=rho} delta(|zeta|)/rho  (worst s on |s|=r; delta decreasing in |zeta|)"""
    t = math.tanh(eps / 2); best = math.inf
    for i in range(1, n):
        rho = (RG - r) * i / n; zmin = max(0.0, r - rho)
        best = min(best, delta(zmin, t) / rho)
    return best
def sideok(r, eps):
    t = math.tanh(eps / 2)
    return 2 * math.atanh(r) < L / 2 and cauchy(r, eps) < 1 and r + delta(r, t) < R and delta(r, t) < r
def epsmax(new, side=True):
    best = (0, None)
    for i in range(1, 3000):
        r = 0.4 * i / 3000
        lo, hi = 0.0, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            ok = condA(r, m, new) < math.pi / 4 and (not side or sideok(r, m))
            lo, hi = (m, hi) if ok else (lo, m)
        if lo > best[0]: best = (lo, r)
    return best
if __name__ == '__main__':
    print("R = tanh(d/4) = %.6f, tanh(1/2) = %.6f, tanh(l/4) = %.6f" % (R, RG, math.tanh(L / 4)))
    print("old Goluzin (no side cond.)  eps0_max = %.5f at r = %.4f" % epsmax(False, False))
    print("old Goluzin (with side)      eps0_max = %.5f at r = %.4f" % epsmax(False, True))
    print("S^(4) Goluzin (no side)      eps0_max = %.5f at r = %.4f" % epsmax(True, False))
    print("S^(4) Goluzin (with side)    eps0_max = %.5f at r = %.4f" % epsmax(True, True))
    for eps in (0.2, 0.235):
        t = math.tanh(eps / 2)
        for r in (0.25, 0.28, 0.30, 0.32, 0.34):
            print("eps=%.3f r=%.2f  A=%.4f (pi/4=%.4f)  asin=%.4f  cauchy=%.3f  2atanh(r)=%.3f  r+delta=%.4f" % (
                eps, r, condA(r, eps, True), math.pi / 4, math.asin(delta(r, t) / r), cauchy(r, eps), 2 * math.atanh(r), r + delta(r, t)))
