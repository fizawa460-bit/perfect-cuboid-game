"""Union of discs B(corner, s) inside one equilateral hyperbolic triangle with angles pi/4 (side l = acosh(1+sqrt2)).
U_k(s) = area of (union of discs around k of its corners) intersected with the triangle (k = 1, 2, 3), computed by
polar quadrature around one corner (exact up to quadrature error; checked against closed forms).
u(s) = min_k U_k(s)/k = guaranteed area per P-corner (each P anchor has 4 corners)."""
import math, sys
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); h = None
# hyperboloid model: corner A at origin, AB along x-axis, AC at angle pi/4
def pt(r, th):   # point at distance r, angle th from A (hyperboloid coords)
    return (math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th))
def dist(p, q):
    v = p[0] * q[0] - p[1] * q[1] - p[2] * q[2]
    return math.acosh(max(v, 1.0))
A = pt(0, 0); B = pt(L, 0); Cc = pt(L, pi / 4)
# distance from A to opposite side BC along direction th: solve dist to the geodesic BC -> find r where point crosses BC
def normal(p, q):  # Minkowski cross product: normal n with <n,x>=0 on geodesic pq
    a = (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
    return (-a[0], a[1], a[2])   # so that mink(n,x) = n0 x0 - n1 x1 - n2 x2 is the euclid triple product
def side(n, x): return n[0] * x[0] - n[1] * x[1] - n[2] * x[2]
nBC = normal(B, Cc); sA = side(nBC, A)
def redge(th):    # distance from A to side BC along ray th in [0, pi/4]
    lo, hi = 0.0, 3.0
    for _ in range(60):
        m = (lo + hi) / 2
        if side(nBC, pt(m, th)) * sA > 0: lo = m
        else: hi = m
    return lo
def Uk(s, k, nth=400, nr=400):
    """area of {x in triangle : min_{corners j<k} d(x, corner_j) < s}; corners A, B, C in that order."""
    cs = [A, B, Cc][:k]; tot = 0.0
    for i in range(nth):
        th = (i + 0.5) * (pi / 4) / nth; R = redge(th)
        dr = R / nr; acc = 0.0
        for j in range(nr):
            r = (j + 0.5) * dr; x = pt(r, th)
            if min(dist(x, c) for c in cs) < s: acc += math.sinh(r) * dr
        tot += acc * (pi / 4) / nth
    return tot
if __name__ == '__main__':
    h = redge(pi / 8); print("height %.5f  l/2 %.5f  area check %.6f (pi/4=%.6f)" % (h, L / 2, Uk(10, 1, 200, 200), pi / 4))
    s0 = L / 2; print("U1(s0) %.6f vs sector (pi/4)(cosh s0-1) %.6f" % (Uk(s0, 1), pi / 4 * (math.cosh(s0) - 1)))
    for s in [0.7643, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3]:
        u = [Uk(s, k, 240, 240) / k for k in (1, 2, 3)]
        print("s=%.4f  U1=%.5f U2/2=%.5f U3/3=%.5f  min=%.5f" % (s, *u, min(u)), flush=True)
