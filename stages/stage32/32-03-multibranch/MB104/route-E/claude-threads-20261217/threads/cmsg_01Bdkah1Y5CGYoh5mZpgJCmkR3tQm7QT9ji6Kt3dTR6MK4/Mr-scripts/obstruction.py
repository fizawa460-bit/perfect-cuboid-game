# HEURISTIC (not a proof): why an area/packing bound cannot give M_r <= c a with c < c* = 10^-1.87 (needc.py).
# Model: a cone-point-free trivalent "tree of pants" with all cuffs of length l0 = 2 l (the systole), seeded clusters
# = 2-cone-point caps (two cone points at distance l, cuff l0 = folded segment) at some leaves.
import math
L = math.acosh(1 + math.sqrt(2)); l0 = 2 * L; al = 2 * math.pi / l0; sig = math.sqrt(1 + al * al)
c = math.cosh(l0 / 2); s = math.acosh((c * c + c) / (c * c - 1))          # seam of the pants with three cuffs l0
# centre O of the symmetric right-angled hexagon: Lambert quadrilateral O-M-V-N, MV = l0/4, VN = s/2, angle O = pi/3
# tanh(OM) = tanh(VN) cosh(MV)?  -> solve numerically in the hyperboloid model instead
def pt(x, y):  # point reached from origin V: along x-axis by x then perpendicular by y
    return (math.cosh(x) * math.cosh(y), math.sinh(x) * math.cosh(y), math.sinh(y))
def dist(p, q): return math.acosh(max(1.0, p[0] * q[0] - p[1] * q[1] - p[2] * q[2]))
# geodesic through M=(l0/4 on x-axis) perpendicular to x-axis: points pt(l0/4, y); through N (s/2 on y-axis) perp to
# y-axis: by symmetry swap coordinates.  Find intersection by bisection on y.
def q(x, y): return (math.cosh(y) * math.cosh(x), math.sinh(y) * math.cosh(x) * 0 + math.cosh(y) * math.sinh(x) * 0 + math.sinh(x) * math.cosh(y), math.sinh(y))
a = l0 / 4; b = s / 2
# line 1: {pt(a, y)}, line 2: {(cosh u cosh b, sinh u ... )} built as rotation of pt by 90 deg: (X, -Y?, ...)
def pt2(u):  # from V along y-axis by b, then perpendicular (towards +x) by u
    return (math.cosh(b) * math.cosh(u), math.sinh(u), math.sinh(b) * math.cosh(u))
best = min(((dist(pt(a, y1), pt2(u1)), y1, u1) for y1 in [i * 0.002 for i in range(1500)] for u1 in [j * 0.02 for j in range(150)]))
_, y1, u1 = best
for _ in range(3):   # refine
    best = min(((dist(pt(a, y), pt2(u)), y, u) for y in [y1 + (i - 50) * 2e-5 for i in range(101)] for u in [u1 + (j - 50) * 2e-4 for j in range(101)]))
    _, y1, u1 = best
dOM = y1; D = 2 * dOM
print("pants with cuffs l0=%.4f: seam %.4f, centre-to-cuff %.3f, centre-to-centre D ~ %.3f (residual %.1e)" % (l0, s, dOM, D, best[0]))
g = math.log(2) / D
print("tree growth rate ln2/D = %.3f   (GB rate 1/(1+alpha) = %.3f, P'' rate 1/sigma = %.3f, H^2 rate 1)" % (g, 1 / (1 + al), 1 / sig))
for T in (26.9,):
    Lam = 19.786; R = (Lam - L) / 2 - 0.27; need = 2 * math.pi / 10 ** -1.87
    print("T=%.1f: Lambda=%.2f, smallest radius R = rho - delta = %.2f; area needed per island 2pi/c* = %.0f" % (T, Lam, R, need))
    # pants within distance R of a cap centre: 1 + 2 + 4 + ... up to depth R/D  (cap sits on a leaf cuff)
    k = int(R / D); npants = 2 ** (k + 1) - 1
    print("   pants-tree island around a cap: ~%d pants within R -> area ~ %.0f (vs half-disc pi(cosh R - 1) = %.0f)"
          % (npants, 2 * math.pi * npants, math.pi * (math.cosh(R) - 1)))
    # leaves within distance Lam of a seeded leaf must be unseeded: ~ 2^(Lam/(2D)) -> fraction of seeded leaves
    nl = 2 ** (Lam / (2 * D)); print("   leaves within Lambda of a seeded leaf ~ %.0f -> N_P ~ a/%.0f  (c ~ %.3f vs c* = %.4f)"
                                    % (nl, nl + 1, 1 / (nl + 1), 10 ** -1.87))
