"""Sensitivity (not a proof): C'' row with (L)+(N), forcing multiplied by a factor (what a better island lemma would buy)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain_layer as CLY
M = CLY.M; CL = CLY.CL
CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
CLY.LAYER = False; M.CMAX = 2; M.USTAR.clear(); M.USTAR.update(CLY.USTAR_NEW)
base = M.forcing('new', 'max')
for fac in (1.0, 0.5, 0.25, 0.1):
    M.FZ = (lambda f: (lambda r: f * base(r)))(fac); M._P.clear()
    print("forcing x %.2f: C'' %.2f (T*=%.1f)" % ((fac,) + CL.bound(9, 5.5, wC=2/11, wE=6/11)), flush=True)
