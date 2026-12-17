import math, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from recheck3 import *
import importlib.util
spec = importlib.util.spec_from_file_location('sh', '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/coef3-scripts/shells.py')
sh = importlib.util.module_from_spec(spec); spec.loader.exec_module(sh)
def logM(T, la, rf, K=10.0, SD=11.0, k=4, extra=True, shells=True):
    Lam = T - kap(T); rho = (Lam - L)/2; r = Lam/2 - L
    near = log(k) + logNv(T + L/2)
    flo = log(sig*k*2*math.pi/A_V) + lsinh(T)
    area = log(2*math.pi) + la - log(A_V) - c*(r - r1)
    old = lse(lse(near, area), flo)
    if extra: old = lse(old, log(k) + logNv(R0))
    base = log(SD) + old
    if not shells: return base
    n = math.floor((rf - rho)/L); q = K/(K+1)
    return lse(log(1+K) + log(k) + logNv(T), n*log(q) + base)
def solve(cst, tc, rfun, **kw):
    Ts = [R0 + 0.05*i for i in range(1, 1600)]
    Ts = [T for T in Ts if sh.checkT(T)]
    rfs = {T: rfun(T) for T in Ts}
    def rhs(la): return lse(log(cst), log(tc) + min(logM(T, la, rfs[T], **kw) for T in Ts))
    lo, hi = 1.0, 400.0
    for _ in range(60):
        m = (lo+hi)/2
        if rhs(m) >= m: lo = m
        else: hi = m
    Tb = min(Ts, key=lambda T: logM(T, lo, rfs[T], **kw))
    return lo/math.log(10), Tb, len(Ts)
if __name__ == '__main__':
    bad = [R0 + 0.05*i for i in range(1, 4000) if not sh.checkT(R0 + 0.05*i)]
    print("checkT failures on 0.05 grid above first pass:", [round(b,2) for b in bad][:10], len(bad))
    for lab, cst, tc in (("C''", 7, 5.5), ("K_near", 1, 1.5)):
        print(lab, "coef2 (no shells):", solve(cst, tc, sh.rho_f, shells=False))
        print(lab, "shells, script rho_f:", solve(cst, tc, sh.rho_f))
        print(lab, "shells, no extra 4Nv(R0):", solve(cst, tc, sh.rho_f, extra=False))
