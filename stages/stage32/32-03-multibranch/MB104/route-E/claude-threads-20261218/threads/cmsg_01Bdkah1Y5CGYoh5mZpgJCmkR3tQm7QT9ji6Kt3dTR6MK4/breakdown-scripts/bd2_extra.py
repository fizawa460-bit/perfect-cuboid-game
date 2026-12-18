"""Remaining start loss after the face-form start (bd2): K''_f 2 -> 0 and start island term -> 0."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bd2, bd
base = dict(start='face', cfl=1.0, kite=True)
print("new chain (i)+(ii)+(iii)   %.3f (T*=%.1f)" % bd.bound(**base), flush=True)
bd2.KFF = 0.0
print("  + start weight K''_f 2 -> 0  %.3f (T*=%.1f)" % bd.bound(**base), flush=True)
bd2.KFF = 2.0
f0 = bd.M.FZ; bd.M.FZ = lambda r: 1e-300
print("  + all island forcing 0       %.3f (T*=%.1f)" % bd.bound(**base), flush=True)
