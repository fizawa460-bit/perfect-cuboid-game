"""sub-label6, Lemma W constants.
|w_C^y(x)| <= L(C)/lam,  lam = min( circumference of the excluded disc at x, at y, sys(X0) ).
Excluded radii from sub-label4 (R-boundary'): B points 0.17 (cone angle pi), edge midpoints 0.07, face centres 0.08 (regular).
sys(X0): shortest closed geodesic of the octahedral orbifold H/Gamma0. Every element of Gamma0 = PQ^1(P^2) has
tr in +-(2 + sqrt2*Z[sqrt2]) (level >= 2) and |sigma(tr)| <= 2; we search that superset for the least |tr| > 2."""
from math import sinh, pi, sqrt, acosh
r = {'B': 0.17, 'E': 0.07, 'F': 0.08}
circ = {'B': pi*sinh(r['B']), 'E': 2*pi*sinh(r['E']), 'F': 2*pi*sinh(r['F'])}
best = None
for c in range(-40, 41):
    for d in range(-40, 41):
        t = 2 + sqrt(2)*(c + d*sqrt(2)); s = 2 - sqrt(2)*(c - d*sqrt(2))   # t = (2+2d) + c*sqrt2, s = sigma(t)
        if abs(t) > 2 + 1e-12 and abs(s) <= 2 + 1e-12:
            if best is None or abs(t) < best[0]: best = (abs(t), c, d)
sys_lb = 2*acosh(best[0]/2)
print("disc circumferences:", {k: round(v, 4) for k, v in circ.items()})
print("least hyperbolic |tr| in superset: %.4f (c=%d,d=%d) -> sys(X0) >= %.4f" % (best + (sys_lb,)))
print("lam(B,B) = %.4f ; lam(any special pair) = %.4f" % (min(circ['B'], sys_lb), min(list(circ.values()) + [sys_lb])))
print("edge length of the triangulation (equilateral, angles pi/4): %.4f" % acosh((0.5**0.5 + 0.5)/0.5))
print("=> winding per unit boundary length <= %.3f ; per boundary edge (~1.53) <= %.2f" % (1/min(circ.values()), 1.5286/min(circ.values())))
