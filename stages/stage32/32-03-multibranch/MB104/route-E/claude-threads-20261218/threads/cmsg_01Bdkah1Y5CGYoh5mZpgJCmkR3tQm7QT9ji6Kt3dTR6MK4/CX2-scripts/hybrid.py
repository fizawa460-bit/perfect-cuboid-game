"""Hybrid depth (sub-CX2 Lemma B): bad set = union of depth balls, each defect family with its own area weight (units of pi),
no shifts.  Sheet-wise (E14 B'): D_s via d1 (2pi), D_c via d2 (2pi) -> units 2kc + 2ks.
E13-literal: + D_c via d1 (pi) + D_s via d2 (pi, X_U-area <= X2-area + pi m1) -> 3kc + 3ks."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rn_cx2 as R
for start in ('plain', 'disk'):
    for lab, units in [("sheet-wise (2,2)/(3,1)", 8), ("E13-literal (2,2)/(3,1)", 12)]:
        R.DEF = [(1, 0.0)] * units; R.START = start
        out = []
        for l, kw in R.ROWS:
            b, Tb = R.bd.bound(cfl=1.0, **kw); out.append("%s %.3f (T*=%.1f)" % (l, b, Tb))
        print("%-6s %-26s units=%2d  " % (start, lab, units) + " | ".join(out), flush=True)
