r"""sub-collar2.md: collar lemma with the P''-type (reverse Minkowski) bound per component.
For a component W of Y_v = {p in Y : d(p, gamma) >= v} with m_W cone points (all cone points of the island have
d(., gamma) >= D, v <= D - t):
   pi m_W - A_W = 2pi + tanh(v) L_W - sum ext_W            (GB on W, exact)
   pi m_W - A_W <= 2pi + area(A cap Y_W) <= 2pi + int sinh w+ dt <= 2pi + sqrt(L_W^2 - l_W^2)   (m_W >= 3; lift to
        X_W = H^2/Gamma_W, annular cover of gamma_W, Fermi coordinates, coarea/degree, Jensen for sqrt(c^2-1))
   => pi m_W - A_W <= beta(v) L_W,  beta(v) = sup_{x>=1} [alpha/x + min(tanh v, sqrt(1 - 1/x^2))]
                                            = alpha/cosh v + tanh v (v <= v0 = arcsinh(1/alpha)),  sigma (v >= v0).
   m_W = 2: 2pi <= alpha l0 <= alpha L_W <= beta L_W;  m_W = 0: <= 0;  m_W = 1: Bol-Fiala, needs cosh s + beta sinh s >= 2,
   s = D - v.
Groenwall: A_c(v) + 2pi >= 2pi E(v), E(x) = exp int_0^x dv / beta(v);  end: m >= 2 E(D - t) / (2 - cosh t)."""
import math, random
L = math.acosh(1 + math.sqrt(2)); L0 = 2 * L; AL = 2 * math.pi / L0; SIG = math.sqrt(1 + AL * AL)
V0 = math.asinh(1 / AL)
def bisect(f, lo, hi, n=200):
    for _ in range(n):
        m = (lo + hi) / 2
        if f(m) > 0: hi = m
        else: lo = m
    return hi
def beta(v): return SIG if v >= V0 else AL / math.cosh(v) + math.tanh(v)
def beta_old(v): return AL + math.tanh(v)
def tstar(b): return bisect(lambda t: math.cosh(t) + b * math.sinh(t) - 2, 0, 2)
TS_SIG = tstar(SIG); TS_AL = tstar(AL)
def _int(f, x, n):
    h = x / n; return sum(h / f((i + 0.5) * h) for i in range(n))
def logE(x, n=2000):
    """lower bound for int_0^x dv/beta: 1/beta is decreasing on [0, v0] and constant after -> right-endpoint rule"""
    if x <= 0: return 0.0
    x1 = min(x, V0); h = x1 / n
    s = sum(h / beta((i + 1) * h) for i in range(n))
    return s + max(0.0, x - V0) / SIG
def logE_old(x, n=2000):
    if x <= 0: return 0.0
    return _int(beta_old, x, n)
def valid_t(D, t, n=400):
    """m_W = 1 components are fine for every v in [0, D - t]: cosh(D-v) + beta(v) sinh(D-v) >= 2"""
    if D - t < 0: return False
    for i in range(n + 1):
        v = (D - t) * i / n; s = D - v
        if math.cosh(s) + beta(v) * math.sinh(s) < 2 - 1e-12: return False
    return True
def log_mlow(D):
    """log of the proved lower bound m >= max_t 2E(D-t)/(2 - cosh t) (t on a grid, validity checked); also m >= 3"""
    best = math.log(3.0)
    for i in range(0, 61):
        t = TS_SIG + 0.01 * i          # t <= l/2: the radius-t balls about cone points are embedded and disjoint
        if t > L / 2 or not valid_t(D, t): continue
        best = max(best, math.log(2) + logE(D - t) - math.log(2 - math.cosh(t)))
    return best
def log_mlow_old(D):
    t = TS_AL; return math.log(2) + logE_old(D - t) - math.log(2 - math.cosh(t))
if __name__ == '__main__':
    print("alpha=%.5f sigma=%.5f v0=arcsinh(1/alpha)=%.4f  t*(alpha)=%.4f t*(sigma)=%.4f" % (AL, SIG, V0, TS_AL, TS_SIG))
    print("beta(v): " + " ".join("%.2f:%.4f" % (v, beta(v)) for v in (0, .1, .2, .3, .4, V0, 1, 3)))
    # 1) sup check of beta on a grid (x = L/l >= 1, alpha_l <= alpha)
    worst = 0
    for i in range(0, 200):
        v = 0.01 * i
        g = max(AL / x + min(math.tanh(v), math.sqrt(1 - 1 / x ** 2)) for x in [1 + 0.0005 * j for j in range(20000)])
        worst = max(worst, g - beta(v))
    print("grid sup_x[...] - beta(v) <= %.2e (should be <= ~1e-7)" % worst)
    # 2) random functions w(t): (2pi + min(tanh v * int cosh w, int sinh w+)) / int cosh w <= beta(v)
    random.seed(7); worst = -9
    for _ in range(20000):
        l = L0 * (1 + random.expovariate(1.0) * random.choice([0, 1])); n = random.choice([1, 2, 5, 20])
        ws = [random.uniform(-1, 3) * random.random() for _ in range(n)]; v = random.uniform(0, 3)
        X = sum(math.cosh(w) for w in ws) * l / n; Y = sum(math.sinh(max(0, w)) for w in ws) * l / n
        worst = max(worst, (2 * math.pi + min(math.tanh(v) * X, Y)) / X - beta(v))
    print("random step functions: max ratio - beta = %.3e (<= 0 required)" % worst)
    print("E new vs old (log10):")
    for x in (2, 5, 8, 10, 12, 15):
        print("  x=%4.1f  log10 E_new %.3f  E_old %.3f   gain %.3f" % (x, logE(x) / math.log(10), logE_old(x) / math.log(10), (logE(x) - logE_old(x)) / math.log(10)))
    for D in (5, 8, 10, 12, 15):
        tb = max((t for t in [TS_SIG + 0.01 * i for i in range(61)] if t <= L / 2 and valid_t(D, t)),
                 key=lambda t: logE(D - t) - math.log(2 - math.cosh(t)))
        print("  D=%4.1f  m >= %.4g (new, best t=%.2f)  vs %.4g (old)" % (D, math.exp(log_mlow(D)), tb, math.exp(log_mlow_old(D))))
