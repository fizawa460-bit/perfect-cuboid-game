# Independent check of (a): |X(v)(q)| = sqrt((e^w-1)^2 + (d_perp w)^2 sinh^2 r) for q on the geodesic through z in direction v,
# and the integrated transport inequality. Upper half-plane model this time (sub used the disk).
import cmath, math, random
from math import log, sinh, cosh, sqrt, acosh, exp
def dH(a, b): return acosh(1 + abs(a - b) ** 2 / (2 * a.imag * b.imag))
def mob(M, z): a, b, c, d = M; return (a * z + b) / (c * z + d)
def mul(M, N): a,b,c,d=M; e,f,g,h=N; return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
def inv(M): a,b,c,d=M; return (d,-b,-c,a)
def to_i(z):   # PSL2R map sending z to i (x+iy -> (u-x)/y)
    x, y = z.real, z.imag; s = sqrt(y); return (1/s, -x/s, 0, s)
def rot(t):    # rotation about i by angle t (derivative at i = e^{it})
    c, s = math.cos(t/2), math.sin(t/2); return (c, s, -s, c)
def Aiso(G, Gp, z):  # isometry with A(z)=G(z) and same rotation as G at z
    g = G(z); arg = cmath.phase(Gp(z)); # in H, derivative of isometry at z is real-positive*e^{i theta} relative frame
    return mul(inv(to_i(g)), mul(rot(arg), to_i(z)))
def wf(G, Gp, z): return log(abs(Gp(z)) * z.imag / G(z).imag)
rng = random.Random(11); worst = 0; worstR = 0; n = 0
for trial in range(200):
    a2 = complex(rng.uniform(-.3,.3), rng.uniform(-.3,.3)); a3 = complex(rng.uniform(-.1,.1), rng.uniform(-.1,.1)); k = rng.uniform(.6, 1.6)
    G = lambda z: k*z + a2*(z-1j)**2/3 + a3*(z-1j)**3/5 + 0.1
    Gp = lambda z: k + 2*a2*(z-1j)/3 + 3*a3*(z-1j)**2/5
    z0 = complex(rng.uniform(-.3,.3), rng.uniform(.8,1.3)); z1 = complex(rng.uniform(-.3,.3), rng.uniform(.8,1.3))
    if G(z0).imag <= 0 or G(z1).imag <= 0: continue
    L = dH(z0, z1)
    if L < 0.05: continue
    M0 = to_i(z0); p = mob(M0, z1); th = cmath.phase((p - 1j) / (p + 1j))   # direction at i (disk coords via Cayley)
    def zs(s):   # geodesic from z0 toward z1: in disk coords radial ray at angle th, then back
        r = math.tanh(s/2) * cmath.exp(1j*th); u = 1j*(1 + r)/(1 - r); return mob(inv(M0), u)
    try:
        ok = all(G(zs(L*j/50)).imag > 0 for j in range(51))
    except ZeroDivisionError: ok = False
    if not ok: continue
    A0inv = inv(Aiso(G, Gp, z0)); N = 300; rhs = 0
    for i in range(N):
        s = (i + .5) * L / N; z = zs(s); h = 1e-5
        zf, zb = zs(s + h), zs(s - h); v = (zf - zb); v /= abs(v); nv = 1j * v; y = z.imag
        dperp = (wf(G,Gp,z + 1e-6*nv) - wf(G,Gp,z - 1e-6*nv)) / 2e-6 * y
        ww = wf(G, Gp, z); r = L - s
        pred = sqrt((exp(ww) - 1)**2 + dperp**2 * sinh(r)**2)
        K = lambda t: mob(mul(A0inv, Aiso(G, Gp, zs(t))), z1)
        q1, q2, qm = K(s - h), K(s + h), K(s)
        speed = abs(q2 - q1) / (2*h) / qm.imag
        if pred > 1e-8: worst = max(worst, abs(speed/pred - 1))
        rhs += (abs(exp(ww) - 1) + abs(dperp) * sinh(r)) * L / N
    lhs = dH(G(z1), mob(Aiso(G, Gp, z0), z1)); n += 1; worstR = max(worstR, lhs/rhs)
print("trials %d  max|speed/pred-1| %.2e  max LHS/RHS %.4f" % (n, worst, worstR))
