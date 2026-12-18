"""sub-label5: chain values for the Theorem-Z + mixed-simplex certificate (loss per bad vertex 1 + m D').
Rows (label, cst, tc, wE = cone/smooth loss, wC = matched-anchor/smooth loss); smooth m = 2, cone m = 1:
   loss_smooth = 1 + 2D', loss_cone = 1 + D', a <= cst + loss_smooth/2 * M.
Bases: collar2 chain (13.88, audited) via label4-scripts/chain4.py's setup, and the layer chain (13.65, unaudited)
via layer-scripts/chain_layer.py run(layer=False, neck=True)."""
import sys, os
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(ROOT, 'layer-scripts')); sys.path.insert(0, os.path.join(ROOT, 'collar2-scripts'))
import chain_layer as LY
CC = LY.M; CL = LY.CL
CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
def row(lab, D, cst=23):
    D = Fr(D); ls, lc = 1 + 2 * D, 1 + D
    return (lab, cst, float(ls / 2), float(lc / ls), float(lc / ls))
rows = [("check C'' (7+2, 5.5, 6/11, 2/11)", 9, 5.5, 6/11, 2/11),
        row("unconditional S24+Z+mixed: D'=23/3 (=C')", Fr(23, 3)),
        row("H2  (<=2 S4-types/net): D'=1", 1),
        row("H2bar (<=2 C''-types/net): D'=3", 3),
        row("H2bar with cst 100", 3, 100),
        row("Hstar (<=2 C''-types or one parity): D'=11/3", Fr(11, 3)),
        row("H3  (<=3 S4-types/net): D'=235/42", Fr(235, 42)),
        row("H3 minus worst two classes: D'=10/3", Fr(10, 3))]
def show(title):
    print(title, flush=True)
    for lab, cst, tc, wE, wC in rows:
        b, T = CL.bound(cst, tc, wC=wC, wE=wE)
        print("  %-44s a <= %3d + %.3f M : %.2f (T*=%.1f)" % (lab, cst, tc, b, T), flush=True)
CC.run('new', 'max', cmax=2); show("collar2 chain (a)+(b)+(c) (13.88 basis, audited)")
LY.run(layer=False, neck=True); show("layer chain (L)+(N) (13.65 basis, unaudited)")
