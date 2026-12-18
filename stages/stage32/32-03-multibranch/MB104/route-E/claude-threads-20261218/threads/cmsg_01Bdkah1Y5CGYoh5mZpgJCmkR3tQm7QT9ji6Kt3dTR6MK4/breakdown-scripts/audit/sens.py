import sys, math
sys.path.insert(0, sys.argv[1])
import bd2, bd
M = bd.M; L = bd.CL.L
base = dict(start='face', cfl=1.0, kite=True)
# start islands with Lipschitz delta = l/2 instead of convexity 0.27
orig = bd2.log_M
fz0 = None
def patched(T, la, P):
    f = M.FZ
    M.FZ = lambda r: f(r - (L/2 - M.DELTA)) if abs(r - ((T - bd.S.kappaT(T) - L)/2 + L)) < 1e-9 else f(r)
    try: return orig(T, la, P)
    finally: M.FZ = f
bd.log_M = patched
print("(i)+(ii)+(iii), start delta=l/2: %.3f (T*=%.1f)" % bd.bound(**base), flush=True)
bd.log_M = orig
bd2.KFF = 2.0
# start island charge x10 (robustness)
def patched2(T, la, P):
    f = M.FZ
    M.FZ = lambda r: 10*f(r) if abs(r - ((T - bd.S.kappaT(T) - L)/2 + L)) < 1e-9 else f(r)
    try: return orig(T, la, P)
    finally: M.FZ = f
bd.log_M = patched2
print("(i)+(ii)+(iii), start island x10: %.3f (T*=%.1f)" % bd.bound(**base), flush=True)
