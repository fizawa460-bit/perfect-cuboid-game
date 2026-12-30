import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from periods import *
R1, R2 = 0.3137 + 0.2718j, -0.5772 + 1.4142j
def mob(x): return (x - R1) / (x - R2)
# control 1: y^2 = x^6 - 1, om1 = x dx / y (pullback from u = x^2), complement should be CM by Q(sqrt-3)
W = np.exp(2j * np.pi * np.arange(6) / 6)
# move to generic chart s = mob(x): forms transform; easier: keep x chart (all finite, deg 6)
print('ctrl1 x^6-1:', complement_test(W, 0.0, D=3))
print('ctrl1 tested vs Q(i):', complement_test(W, 0.0, D=1)['comp_CM'])
# control 2: n=2 leg f = t^2/(t^2-1): L0 = roots of t^2=1/2, t^2=-i/(1-i), t^2=i/(1+i); d=0; complement j=128 (not CM)
r = [np.sqrt(0.5), np.sqrt(-1j / (1 - 1j)), np.sqrt(1j / (1 + 1j))]
W2 = np.array([r[0], -r[0], r[1], -r[1], r[2], -r[2]])
res = complement_test(W2, 0.0, D=1); print('ctrl2 n=2 leg:', res)
t = res['tau2']
if t is not None:
    if t.imag < 0: t = -t
    q = np.exp(2j*np.pi*t)
    # j via Eisenstein: E4, E6
    nn = np.arange(1, 200)
    s3 = np.array([sum(dd**3 for dd in range(1, k+1) if k % dd == 0) for k in nn]); s5 = np.array([sum(dd**5 for dd in range(1, k+1) if k % dd == 0) for k in nn])
    E4 = 1 + 240 * np.sum(s3 * q**nn); E6 = 1 - 504 * np.sum(s5 * q**nn)
    print('  j(tau2) =', 1728 * E4**3 / (E4**3 - E6**2))
