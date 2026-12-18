"""Chain value (sub-leaf chain_leaf.py, all switches) for the count over S8 = K4 u tau_k K4 (H = {id, tau_k}).
credits (credits8.py): label l_k vertex 1+3m, other labels 1+2m (type-independent) -> sum 18a+2, budget 8(a+b) <= 16a+8,
a <= 3 + 3.5 M.  smooth loss 7, cone loss 4 (wa = 4/7); matched anchor loss <= 1 (wn = 1/7);
unmatched anchor (h <= 2) loss <= 4, excess over wn*7 = 3 -> constant +3."""
import sys, os
LS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'leaf-scripts')
sys.path.insert(0, LS)
import chain_leaf as CL
CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
rows = [("C'' unconditional (check 14.44)", 7, 5.5, 6/11, 2/11, 2),
        ("H={id,tau_k} (S8)", 3, 3.5, 4/7, 1/7, 3),
        ("K_near (check 12.10)", 1, 1.5, 2/3, 0.0, 2)]
for lab, cst, tc, wa, wn, c2 in rows:
    b1, T1 = CL.bound(cst + c2, tc, wC=wn, wE=wa)
    b2, T2 = CL.bound(cst, tc, wC=wa, wE=wa)
    print("%-32s cone loss as proved: %.2f (T*=%.1f) | all cones at full loss, no h-term: %.2f" % (lab, b1, T1, b2), flush=True)
