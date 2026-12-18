import sys; sys.path.insert(0, "/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/CX2-scripts/audit")
import math, chain as C
for mode, kw in [('old', dict(ke=8)), ('hyb', dict(kc=3, ks=1))]:
    ch = C.Chain(mode, **kw)
    for T in (18.24, 18.74):
        p = ch.affine(T, 'disk', 2/11, 6/11)
        A, B, La, rf = p[-1]
        print(mode, "T=%.2f Lambda=%.3f rho_f=%.3f  T-La/2-1=%.3f T-La-1=%.3f T-rf-2=%.3f" % (T, La, rf, T-La/2-1, T-La-1, T-rf-2))
# area-only effect: hyb areas with old beta
ch = C.Chain('hyb', kc=3, ks=1); ch.beta = 1/(1-math.exp(-10)); ch.K1 = C.Kconst(2*math.atanh(math.exp(-5)))
print("hyb areas, old beta: plain %.4f disk %.4f" % (ch.bound('plain')[0], ch.bound('disk')[0]))
ch = C.Chain('old', ke=8)
print("old ke=8: plain %.4f disk %.4f" % (ch.bound('plain')[0], ch.bound('disk')[0]))
ch = C.Chain('hyb', kc=3, ks=1)
print("hyb full: plain %.4f disk %.4f" % (ch.bound('plain')[0], ch.bound('disk')[0]))
for tau in (6.41, 7.9):
    x = math.exp(-tau); print("beta~ at depth %.2f: %.5f" % (tau, -0.5*math.log(1-4*x)/(2*x)))
