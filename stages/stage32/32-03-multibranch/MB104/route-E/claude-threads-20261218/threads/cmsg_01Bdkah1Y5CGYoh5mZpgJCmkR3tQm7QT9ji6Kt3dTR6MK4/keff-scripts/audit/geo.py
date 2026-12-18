"""MC check: pi/4 equilateral triangle, sectors of radius s0 = l/2 at the vertices lie in the triangle and overlap only
on a null set; area of the union = 3*(pi/4)(cosh s0 - 1)."""
import math, random
random.seed(1)
L = math.acosh(1 + math.sqrt(2)); s0 = L / 2; al = math.pi / 4
def pt(r, th): return (math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th))
def mink(u, v): return u[0]*v[0] - u[1]*v[1] - u[2]*v[2]
def dist(u, v): return math.acosh(max(1.0, mink(u, v)))
V = [pt(0, 0), pt(L, 0), pt(L, al)]
def cross(u, v):  # Lorentz normal of plane through 0,u,v
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    return (n[0], -n[1], -n[2])
N = [cross(V[1], V[2]), cross(V[2], V[0]), cross(V[0], V[1])]
sg = [math.copysign(1, mink(N[i], V[i])) for i in range(3)]
def inside(x): return all(sg[i] * mink(N[i], x) >= -1e-12 for i in range(3))
print("check edge lengths", [round(dist(V[i], V[(i+1)%3]), 6) for i in range(3)])
bad = 0; both = 0; n = 200000
for _ in range(n):
    r = s0 * random.random(); th = al * random.random()
    x = pt(r, th)
    if not inside(x): bad += 1
    d1, d2 = dist(x, V[1]), dist(x, V[2])
    if min(d1, d2) < s0 - 1e-9: both += 1
print("sector-0 points outside triangle:", bad, "; also within s0 of another vertex:", both)
# area: sample triangle uniformly via rejection in polar coords around V0 (area element sinh r dr dth)
cnt = tot = 0
Rmax = max(dist(V[0], V[1]), dist(V[0], V[2])) + 0.01
for _ in range(400000):
    u = random.random(); r = math.acosh(1 + u * (math.cosh(Rmax) - 1)); th = al * random.random()
    x = pt(r, th)
    if inside(x):
        tot += 1
        if min(dist(x, v) for v in V) < s0: cnt += 1
print("fraction of triangle covered by the 3 sectors: MC %.4f vs exact %.4f" % (cnt / tot, 3 * (math.cosh(s0) - 1)))
