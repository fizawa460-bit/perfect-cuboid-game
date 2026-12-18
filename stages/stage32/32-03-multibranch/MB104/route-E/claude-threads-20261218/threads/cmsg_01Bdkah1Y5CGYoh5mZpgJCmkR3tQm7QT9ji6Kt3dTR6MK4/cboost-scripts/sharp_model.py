r"""Proposition S check: per-level extremal model for A - pi n <= sigma L at level s.
Pants tree with k' leaf cuffs (all l0, smooth), each leaf cuff = core geodesic of a funnel (annular cover, Fermi (t,u),
area cosh u du dt).  Anchors (cone points, mutual distance >= edge l) placed on the equidistant u = H := s + u*,
spacing = l (hyperbolic).  U_s in the funnel = {x : d(x, anchors) >= s}; its top envelope u_top(t) computed exactly
(min over anchors and lifts of the height where the vertical line meets the ball of radius s), then
  funnel area = int sinh(u_top) dt,  boundary length = int sqrt(cosh^2 u dt^2 + du^2).
Ratio (A - pi n)/L = (2 pi (k'-2) + k' * area) / (k' * length)  ->  sigma as k' -> infinity."""
import math
l = math.acosh(1 + math.sqrt(2)); l0 = 2 * l; al = 2 * math.pi / l0; sig = math.hypot(1, al)
ustar = math.asinh(1 / al)
def envelope(s, H, spacing=l, n=4000):
    Lcirc = l0 * math.cosh(H); m = max(1, int(Lcirc / spacing)); dt0 = l0 / m     # anchors' t-positions
    ts = [i * l0 / n for i in range(n)]; us = []
    for t in ts:
        # nearest anchors in t (with lifts); top of U at t = sup{u : d((t,u),anchor) >= s for all anchors}
        j = round(t / dt0); best = H
        for jj in (j - 2, j - 1, j, j + 1, j + 2):
            tau = t - jj * dt0
            # d((t,u),(t0,H)): cosh d = cosh u cosh H cosh tau - sinh u sinh H ; solve cosh d = cosh s for the lower u
            A = math.cosh(H) * math.cosh(tau); B = math.sinh(H); Cs = math.cosh(s)
            # A cosh u - B sinh u = Cs  -> with R = sqrt(A^2 - B^2), cosh(u - phi) = Cs / R, tanh phi = B / A
            R = math.sqrt(A * A - B * B); phi = math.atanh(B / A)
            if Cs / R <= 1: u = phi
            else: u = phi - math.acosh(Cs / R)
            best = min(best, u)
        us.append(best)
    area = sum(math.sinh(max(u, 0)) for u in us) * l0 / n
    length = sum(math.hypot(math.cosh(us[i]) * l0 / n, us[(i + 1) % n] - us[i]) for i in range(n))
    return area, length, min(us), max(us)
if __name__ == '__main__':
    print("sigma = %.5f, u* = %.4f, L* = l0 cosh u* = %.4f" % (sig, ustar, l0 * math.cosh(ustar)))
    for s in (2.0, 5.0, 8.0, 10.0):
        a, L, umin, umax = envelope(s, s + ustar)
        for kp in (10, 100, 10**4):
            print("s=%5.1f k'=%6d  funnel A=%.4f L=%.4f  u in [%.4f, %.4f]  ratio=%.5f" % (
                s, kp, a, L, umin, umax, (2 * math.pi * (kp - 2) + kp * a) / (kp * L)))
