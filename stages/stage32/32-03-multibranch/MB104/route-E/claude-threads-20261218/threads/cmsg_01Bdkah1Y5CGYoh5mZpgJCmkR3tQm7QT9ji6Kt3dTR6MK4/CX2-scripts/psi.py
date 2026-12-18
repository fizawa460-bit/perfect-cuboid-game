"""Psi(tau): sup of rho_Y/rho_H at a point y with d_H(y, C2) = tau  (C2 = lifts of D_c in the X2 picture, pairwise
>= s apart): orbifold (Omega; v), Omega = B(y,tau) u B(v,s), metric at the centre y.  rho_orb = rho_Omega / tanh(G),
G = orbifold distance y--v.  I(g) = int_g^inf (Psi - 1).  Used for d2(x,D_s) >= min(d2(x,D_c), d1(x,D_s) - I(0))."""
import math, cmath, sys
import biangle as B
def ratio_omega(d, s):
    """rho_Omega(c)/rho_H(c), c = i e^d (UHP), Omega = B(c,d) u B(v,s)"""
    c = complex(0, math.exp(d))
    if 2*d <= s:      # Omega = B(v,s); unit-disc formula with |z| = tanh(d/2)
        T = math.tanh(s/2); z = math.tanh(d/2)
        return T*(1 - z*z)/(T*T - z*z)
    pp, pm = B.corners(d, s)
    # recompute the sector data exactly as in biangle.d_omega
    M = lambda z: (z - pp)/(z - pm)
    a_top = cmath.phase(M(complex(0, math.exp(2*d))))
    a_bot = cmath.phase(M(complex(0, math.exp(-s))))
    a_v = cmath.phase(M(1j)); norm = lambda t: t % (2*math.pi)
    t0 = a_top; Th = norm(a_bot - t0)
    if not (0 < norm(a_v - t0) < Th): t0 = a_bot; Th = norm(a_top - t0)
    w = M(c)*cmath.exp(-1j*t0); a = math.pi/Th
    Z = abs(w)**a * cmath.exp(1j*a*norm(cmath.phase(w)))
    dM = abs(pp - pm)/abs(c - pm)**2
    dZ = a*abs(Z)*dM/abs(M(c))
    return (dZ/Z.imag) * c.imag
def Psi(tau, s):
    g, dO, Th = B.G(tau, s)
    return ratio_omega(tau, s)/math.tanh(g)
def I(g0, s, n=20000, tmax=40.0):
    # substitution tau = g0 + u^2 to handle the integrable tau^{-1/2}-type singularity at 0
    U = math.sqrt(tmax - g0); h = U/n; tot = 0.0
    for k in range(n):
        u = (k + 0.5)*h; tau = g0 + u*u
        tot += (Psi(tau, s) - 1)*2*u*h
    return tot + 4*math.exp(-tmax)       # tail: Psi - 1 <= 2/sinh-type ~ 2 e^{-tau}, generous
if __name__ == '__main__':
    s = math.acosh(1 + math.sqrt(2))
    for tau in [0.01, 0.1, 0.5, 1, 2, 3, 5, 8, 12]:
        print("tau=%5.2f Psi=%.6f  (Psi-1)e^tau=%.4f" % (tau, Psi(tau, s), (Psi(tau, s)-1)*math.exp(tau)))
    for n in [4000, 20000]:
        print("I(0) n=%d: %.5f" % (n, I(0.0, s, n=n)))

def I_env(s, n=6000, tmax=40.0):
    """I(0) with Psi replaced by its non-increasing envelope sup_{t' >= t} Psi(t') (needed: Psi is not monotone)."""
    U = math.sqrt(tmax); h = U/n
    taus = [((k + 0.5)*h)**2 for k in range(n)]
    vals = [Psi(t, s) for t in taus]
    env = vals[:]; m = 0.0
    for k in range(n - 1, -1, -1):
        m = max(m, vals[k]); env[k] = m
    tot = sum((env[k] - 1)*2*((k + 0.5)*h)*h for k in range(n))
    return tot + 4*math.exp(-tmax)
