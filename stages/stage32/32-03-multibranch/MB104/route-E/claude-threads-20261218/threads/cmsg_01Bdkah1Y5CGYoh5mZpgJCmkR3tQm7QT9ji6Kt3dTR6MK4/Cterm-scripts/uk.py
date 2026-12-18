"""Independent U_k(s): area of {x in equilateral pi/4 triangle : min_{j<k} d(x, corner_j) < s}.
Polar coords about corner A; for each ray the disc around B or C meets it in an exact r-interval
(a cosh r - b sinh r < cosh s  <=>  |r - r0| < acosh(cosh s / sqrt(a^2-b^2))), radial integral exact
(cosh differences), angular integral by composite Gauss-Legendre with breakpoints at the kinks."""
import math
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); chL, shL = math.cosh(L), math.sinh(L)
def Redge(th):  # distance from A to side BC along ray th (four-part formula)
    return math.atanh(shL / (chL * math.cos(th) + math.sin(th)))
def disc_iv(th, phi, s):  # r-interval on ray th inside disc radius s about corner at (L, phi)
    a = chL; b = shL * math.cos(th - phi); m = a * a - b * b
    if m <= 0: return None
    K = math.cosh(s) / math.sqrt(m)
    if K <= 1: return None
    r0 = math.atanh(b / a); w = math.acosh(K)
    return (max(r0 - w, 0.0), r0 + w)
def radial(th, s, k):
    R = Redge(th); ivs = []
    if k >= 1: ivs.append((0.0, s))            # corner A
    if k >= 2:
        iv = disc_iv(th, 0.0, s);  ivs.append(iv) if iv else None
    if k >= 3:
        iv = disc_iv(th, pi / 4, s); ivs.append(iv) if iv else None
    ivs = sorted((lo, min(hi, R)) for lo, hi in ivs if lo < R)
    tot = 0.0; cur = None
    for lo, hi in ivs:
        if hi <= lo: continue
        if cur is None: cur = [lo, hi]
        elif lo <= cur[1]: cur[1] = max(cur[1], hi)
        else: tot += math.cosh(cur[1]) - math.cosh(cur[0]); cur = [lo, hi]
    if cur: tot += math.cosh(cur[1]) - math.cosh(cur[0])
    return tot
GL = [(-0.9602898564975363, 0.1012285362903763), (-0.7966664774136267, 0.2223810344533745),
      (-0.5255324099163290, 0.3137066458778873), (-0.1834346424956498, 0.3626837833783620),
      (0.1834346424956498, 0.3626837833783620), (0.5255324099163290, 0.3137066458778873),
      (0.7966664774136267, 0.2223810344533745), (0.9602898564975363, 0.1012285362903763)]
def Uk(s, k, panels=400):
    a, b = 0.0, pi / 4; h = (b - a) / panels; tot = 0.0
    for i in range(panels):
        c = a + (i + 0.5) * h
        for x, w in GL: tot += w * h / 2 * radial(c + x * h / 2, s, k)
    return tot
def ustar(s, panels=400):
    U1, U2, U3 = (Uk(s, k, panels) for k in (1, 2, 3))
    p = {'0': 4 * U1, '1': 2 * U1 + U2, '2adj': U1 + U2 + U3 / 3, '2opp': 2 * U2, 'clu3': U1 / 2 + U2 + U3 / 2}
    return min(p.values()), p, (U1, U2, U3)
if __name__ == '__main__':
    print("area full %.10f vs pi/4 %.10f" % (Uk(5, 1), pi / 4))
    s0 = L / 2; print("U1(l/2) %.10f closed %.10f ; U2(l/2)-2U1 %.2e ; U3(l/2)-3U1 %.2e" % (Uk(s0, 1), pi / 4 * (math.cosh(s0) - 1), Uk(s0, 2) - 2 * Uk(s0, 1), Uk(s0, 3) - 3 * Uk(s0, 1)))
    for s in (1.2393, 1.2393 - 1e-4):
        for P in (200, 400, 800):
            u, p, U = ustar(s, P)
            print("s=%.5f panels=%d U=%s u*=%.6f " % (s, P, ["%.7f" % x for x in U], u) + " ".join("%s %.6f" % kv for kv in p.items()))
