# checks for sub-K1: closed forms, profile inequalities, GL accuracy, rotation monotonicity (stdlib only)
import sys; sys.path.insert(0, '.')
import chain3 as C
from chain3 import *
import random
def mid(f, a, b, n=200000):
    h = (b - a) / n; return h * sum(f(a + (i + .5) * h) for i in range(n))
print("== closed forms vs midpoint quadrature")
for L, d in ((11.25, 0), (10.2, 1.2), (3.0, 5.0), (1.53, 0)):
    u0 = min((L + d) / 2, L)
    m = lambda u: exp(u) if u <= u0 else exp(d + L - u)
    v = lambda u: u if u <= u0 else L - u
    print(" L=%.2f d=%.1f  J0 %.10e/%.10e  I0s %.10e/%.10e  I1x %.10e/%.10e  I2s %.10e/%.10e" % (L, d,
        J0(L, d), mid(m, 0, L), I0s(L, d), mid(lambda u: m(u) * sinh(L - u), 0, L),
        I1x(L, d), mid(lambda u: m(u) * exp(-2 * v(u)) * sinh(L - u), 0, L),
        I2s(L, d), mid(lambda u: m(u) ** 2 * sinh(L - u), 0, L)))
print("== e^{d(c,zeta)} <= 2X_c and the circle integrals (random points)")
rng = random.Random(3); worst = 0
for _ in range(20000):
    u = rng.uniform(0, 12); R = rng.uniform(0.1, 4); th = rng.uniform(0, 2 * pi)
    X = cosh(u) * cosh(R) - sinh(u) * sinh(R) * cos(th)         # law of cosines
    worst = max(worst, exp(acosh(max(X, 1.0))) / (2 * X))
print(" max e^d/(2X) = %.6f (<= 1)" % worst)
for a, b in ((3.0, 2.9), (1.0, -0.7)):
    for phi in (0.0, 0.7, pi / 2):
        print(" int (a+b cos)|cos(th-phi)| = %.8f   4a = %.8f" % (mid(lambda t: (a + b * cos(t)) * abs(cos(t - phi)), 0, 2 * pi, 20000), 4 * a))
print("== Fperp vs theta quadrature of min(2X_c, 2e^d X_1)|sin|")
for L, d, R, u in ((11.25, 0, 2, 5.4), (11.25, 0, 2, 6.0), (10.2, 1.2, 2, 5.9), (10.2, 1.2, 2, 2.0)):
    q = mid(lambda t: min(2 * (cosh(u) * cosh(R) + sinh(u) * sinh(R) * cos(t)),
                          2 * exp(d) * (cosh(L - u) * cosh(R) - sinh(L - u) * sinh(R) * cos(t))) * abs(sin(t)), 0, 2 * pi, 200000)
    print(" L=%.2f d=%.1f R=%g u=%.1f  Fperp %.8f  quad %.8f" % (L, d, R, u, Fperp(u, L, d, R), q))
print("== Gauss-Legendre 40 vs 80 nodes for Ilin2")
for L, d, R in ((11.25, 0, 2.0), (10.2, 1.2, 2.0), (4.9, 0, 2.0), (1.53, 0, 2.0)):
    a = Ilin2(L, d, R); C.GLX, C.GLW = C._gl(80); b = C.Ilin2(L, d, R); C.GLX, C.GLW = C._gl(40)
    print(" L=%.2f d=%.1f  %.12e  %.12e  rel %.1e" % (L, d, a, b, abs(a / b - 1)))
print("== M(eps)/eps^2 increasing, (G1-type) constants")
for e in (1e-4, 1e-3, 1e-2, 0.1): print(" eps=%g  M/eps^2=%.6f" % (e, (exp(2 * e) - 1 - 2 * e) / e ** 2))
print("== rotation: sup_{L in [l, top]} sinh(E(L)/2)/sinh L attained at top (grid 2000)")
for K in ('prof', 'prof2'):
    cf = Cfg(K=K, R=2.0); bad = 0; cnt = 0
    for T in [12.3 + 0.1 * k for k in range(120)]:
        for top in (SEEDMAX, 8.0, 11.0, 12.5, 14.0):
            if T - top / 2 - 1 < TAUSTAR + 1 or direct(T, top, 0, cf) >= ELL: continue
            r_top = sinh(direct(T, top, 0, cf) / 2) / sinh(top); cnt += 1
            prev = 0
            for k in range(2001):
                L = ELL + (top - ELL) * k / 2000
                r = sinh(direct(T, L, 0, cf) / 2) / sinh(L)
                if r < prev * (1 - 1e-12) or r > r_top * (1 + 1e-12): bad += 1
                prev = r
    print(" K=%s  cases %d  violations of monotonicity %d" % (K, cnt, bad))
