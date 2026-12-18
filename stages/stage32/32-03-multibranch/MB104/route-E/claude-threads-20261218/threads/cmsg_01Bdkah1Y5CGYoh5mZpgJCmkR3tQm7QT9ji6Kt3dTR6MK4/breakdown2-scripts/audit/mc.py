"""Monte Carlo cross-check of U_k(1.2393) with an independent inside-test (hyperboloid, Minkowski normals)."""
import numpy as np, math
rng = np.random.default_rng(1); pi = math.pi
L = math.acosh(1 + math.sqrt(2))
def P(r, t): return np.stack([np.cosh(r), np.sinh(r) * np.cos(t), np.sinh(r) * np.sin(t)], -1)
def mink(x, y): return x[..., 0] * y[..., 0] - x[..., 1] * y[..., 1] - x[..., 2] * y[..., 2]
A = P(np.array(0.), np.array(0.)); B = P(np.array(L), np.array(0.)); C = P(np.array(L), np.array(pi / 4))
def nrm(p, q):  # Minkowski normal: mink(n, x) = det(x,p,q) up to sign
    c = np.cross(p, q); return np.array([c[0], -c[1], -c[2]])
nBC = nrm(B, C); sgn = np.sign(mink(nBC, A))
N = 4_000_000; s = 1.2393
u = rng.random(N); r = np.arccosh(1 + u * (math.cosh(L) - 1)); t = rng.random(N) * pi / 4   # uniform in sector of radius L
X = P(r, t); inside = np.sign(mink(nBC, X)) == sgn
dA = r; dB = np.arccosh(np.maximum(mink(X, B), 1)); dC = np.arccosh(np.maximum(mink(X, C), 1))
sect = pi / 4 * (math.cosh(L) - 1)
for k, d in ((1, dA), (2, np.minimum(dA, dB)), (3, np.minimum(np.minimum(dA, dB), dC))):
    f = np.mean(inside & (d < s)); print("U%d MC %.5f +- %.5f" % (k, f * sect, math.sqrt(f * (1 - f) / N) * sect))
print("tri area MC %.5f (pi/4 %.5f)" % (np.mean(inside) * sect, pi / 4))
