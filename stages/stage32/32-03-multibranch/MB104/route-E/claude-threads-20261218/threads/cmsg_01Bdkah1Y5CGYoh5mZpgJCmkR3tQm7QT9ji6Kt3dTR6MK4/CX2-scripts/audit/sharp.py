import sys; sys.path.insert(0, "/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/CX2-scripts/audit")
import math, chain as C
class Sharp(C.Chain):
    def affine(self, T, start, wC, wE):
        p = super().affine(T, start, wC, wE)
        if p and T - p[0][3] - 2 < 7.2: return None      # all transport depths >= 7.2 (Lambda paths: >= T-La/2-1 ~ 11)
        return p
ch = Sharp('hyb', kc=3, ks=1, tau=7.2)
print("beta~(7.2)=%.5f" % ch.beta)
for st in ('plain', 'disk'):
    print(st, " | ".join("%s %.3f (T*=%.2f)" % (l, *(lambda r: (r[0], r[1][0]))(ch.bound(start=st, **k))) for l, k in C.ROWS))
