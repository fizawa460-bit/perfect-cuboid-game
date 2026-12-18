import sys, tr
sys.path.insert(0, '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/K1-scripts')
import chain3 as c3
cf = c3.Cfg(K='prof2', R=2.0, tND=c3.L2, FH=True, FD=True, Ct=True)
for T, L, d in [(13.658, 11.252, 0), (13.658, 4.9, 0), (13.658, 9.0+1.2, 1.2), (13.658, 6.0, 1.2), (12.3086, 9.97, 0), (13.658, 2.0, 0)]:
    a = c3.direct(T, L, d, cf); b = tr.E(T, L, d); bx = tr.E(T, L, d, mode='sharpX'); be = tr.E(T, L, d, exact_exp=True, sharp=True)
    print("T=%.3f L=%.3f d=%.2f  chain3 %.10e  mine %.10e  rel %.1e | sharpX/mine %.6f | exact-exp&sharp-tr/mine %.4f" % (T, L, d, a, b, b/a-1, bx/b, be/b))
