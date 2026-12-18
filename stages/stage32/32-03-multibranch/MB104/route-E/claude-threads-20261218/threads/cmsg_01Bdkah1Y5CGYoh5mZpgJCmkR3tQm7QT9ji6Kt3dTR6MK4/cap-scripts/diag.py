"""Diagnostic for sub-cap.md: at the C'' optimum (a = 10^11.358, T = 18.24) compare the cap forcing R(s) with the
room Ehat_Y(s)(1 - c/sigma) the E1' branch needs, at the chain's two levels s1 = rho_f - Rc, s2 = Lambda - l - Rc."""
import math, cap_chain as K
a = 10 ** 11.358; T = 18.24
ch = K.CapChain(); La = ch.bis(lambda m: ch.err(T, m, m) < K.L, 0.0, T)
rf = ch.bis(lambda m: ch.err(T, m + 1, La) < K.B.EPS0 and T - m - 2 >= K.B.TAU, 0.0, T)
s1, s2 = rf - K.Rc, La - K.L - K.Rc; LF = ch.LF(T - K.Rc)
EY = ch.Ehat(a, K.r1, 2 * math.pi * a, LF, [s1, s2])
print("T=%.2f s1=%.3f s2=%.3f  Ehat_Y/a = %.4f, %.4f" % (T, s1, s2, EY[0] / a, EY[1] / a))
for model in ('rig', ('tree', 0.5713, 2), ('tree', 0.6143, 2), 'ann'):
    for c in (1.8, 1.8936, 2.1):
        rho = K.rho_table(c, model)
        out = []
        for s, E in zip((s1, s2), EY):
            R = (2 * a + 4) * rho[int(s / 0.01)]
            out.append("s=%.2f R/room=%.2f G(s-D(L*))=%.0f" % (s, R / (E * (1 - c / K.SIG)),
                       K.G(s - K.Dof(K.l0 * c / math.sqrt(c * c - 1)), model)))
        print("%-20s c=%.4f  " % (str(model), c) + " | ".join(out))
# G needed for break-even (c -> sigma limit): G > (2a+4) * 3.40 * sigma / Ehat  (per unit (sigma-c))
for s, E in zip((s1, s2), EY):
    print("break-even G(s - 0.62) at s=%.2f (c->sigma): %.0f" % (s, (2 * a + 4) * K.l0 * K.SIG / math.sqrt(K.SIG**2 - 1) * K.SIG / E))
