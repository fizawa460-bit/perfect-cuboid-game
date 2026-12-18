"""Certify Delta(s) := sup_{d>0} (G(d) - d) on a grid + the nesting bracket:
for d' in (d, d+h]:  G(d') <= G(d) + 2 artanh(tanh((d'-d)/2)/tanh(d'/2))   (Omega_d c Omega_d', B(c_d',d') has no cone),
so G(d') - d' <= G(d) - d + br(d, d'),  br = 2artanh(tanh(h'/2)/tanh(d'/2)) - h' <= value at h' = h, d' = d + h (checked).
Tail d' > DMAX: same bracket with d = DMAX, br <= -log(1 - e^{-DMAX}) + 1e-12."""
import math, sys
import biangle as B
def br(d, dp):
    h = dp - d
    return 2*math.atanh(math.tanh(h/2)/math.tanh(dp/2)) - h
def certify(s, h=0.002, DMAX=40.0):
    worst = -1.0; arg = None
    # (0, s/2]: Omega = B(v,s) fixed, G increasing in d -> sup on [d_k, d_k+1] <= G(d_k+1) - d_k
    n = 20000; xs = [s/2*k/n for k in range(n + 1)]
    for a, b in zip(xs, xs[1:]):
        g = B.G(b, s)[0] - a
        if g > worst: worst, arg = g, a
    d = s/2
    while d < DMAX:
        g = B.G(d, s)[0] - d
        b = max(br(d, d + h*t) for t in (0.25, 0.5, 0.75, 1.0))
        if g + b > worst: worst, arg = g + b, d
        d += h
    gl = B.G(DMAX, s)[0] - DMAX
    tail = gl - math.log(1 - math.exp(-DMAX)) + 1e-12
    lim = B.G(math.inf, s)[0] if False else None
    return max(worst, tail), arg, gl
if __name__ == '__main__':
    for s in [math.acosh(1 + math.sqrt(2)), 2.4485, 3.0571]:
        w, arg, gl = certify(s)
        print("s=%.4f  sup bound=%.5f (grid max at d=%.2f)  G(40)-40=%.6f  e^Delta=%.4f" % (s, w, arg, gl, math.exp(w)))
