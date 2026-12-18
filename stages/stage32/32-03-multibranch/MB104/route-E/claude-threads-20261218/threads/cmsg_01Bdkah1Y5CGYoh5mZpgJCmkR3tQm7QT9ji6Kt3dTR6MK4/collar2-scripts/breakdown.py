"""Where the remaining island cost sits (C'' unconditional row, cone loss 2): zero forcing, and no layer/defect charge."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain_collar2 as M
M.CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
for lab, f, cm in [("final (a)+(b)+(c)", M.forcing('new', 'max'), 2), ("forcing set to 0, layer charge 2", lambda r: 1e-300, 2)]:
    M.FZ = f; M.CMAX = cm; M._P.clear()
    print("%-42s C'' %.2f (T*=%.1f)" % ((lab,) + M.CL.bound(9, 5.5, wC=2/11, wE=6/11)), flush=True)
