import sys, math; sys.path.insert(0, '.')
import bd
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))   # circumradius of the (pi/4)-equilateral triangle
cfg = [
 ("label: tc 5.5->1.5 only", dict(tc=1.5)),
 ("label: full K_near row", dict(tc=1.5, cst=3, wC=0.0, wE=2/3)),
 ("cone loss wC 2/11->0", dict(wC=0.0)),
 ("c: P''' min (0.4471)", dict(P3=True)),
 ("c -> 0.5", dict(c=0.5)), ("c -> 0.6", dict(c=0.6)), ("c -> 0.647", dict(c=0.647)), ("c -> 1", dict(c=1.0)),
 ("c -> inf (area term 0)", dict(c='inf')),
 ("start KF 16/5 -> 0", dict(KF=0.0)),
 ("renewal K'' x5/6", dict(Kscale=5/6)), ("renewal K'' x1/2 (lam~c)", dict(Kscale=0.5)), ("renewal K'' -> 0", dict(Kscale=1e-6)),
 ("start+renewal -> 0 (no seedless)", dict(KF=0.0, Kscale=1e-6)),
 ("cell 2pi/3, shift R_c (rigorous?)", dict(cellA=2 * math.pi / 3, shift=RC)),
 ("cell 2pi/3, shift l/2", dict(cellA=2 * math.pi / 3)),
 ("kappa_T - 1", dict(dkap=1.0)), ("kappa_T - 2", dict(dkap=2.0)),
 ("rho_f + 1", dict(drf=1.0)), ("rho_f -> Lam - l", dict(drf=50.0)),
 ("island term off (ceiling)", dict(island=False)),
 ("floor source F -> 0", dict(Fsrc=0.0)), ("2 f_L -> 0", dict(fL=0.0)), ("L_F (sigma k pi sinh T) -> 0", dict(floorL=0.0)),
 ("wE 6/11 -> 0", dict(wE=0.0)),
]
START = int(sys.argv[1]) if len(sys.argv) > 1 else 0
for lab, kw in cfg[START:]:
    b, T = bd.bound(**kw)
    print("%-38s %.3f  (T*=%.1f)  gain %.3f" % (lab, b, T, 13.646 - b), flush=True)
