"""sub-label3: chain values for the counts of single.py, on the sub-leaf chain (chain_leaf, audited 14.44)
and on the sub-collar2 chain ((a)+(b)+(c), unaudited 13.88).  Rows: (label, cst, tc, wa=cone/smooth, wn=matched/smooth, c2)
c2 = unmatched-anchor constant as in chain_H.py (C'' 2, two-coset counts 3)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'collar2-scripts'))
import chain_collar2 as CC
CL = CC.CL
CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
rows = [("C'' n=3 (unconditional)", 7, 5.5, 6/11, 2/11, 2),
        ("n=2 (two tau types only)", 5, 4.5, 5/9, 2/9, 3),
        ("H={id,tau_k} n=1 (one tau type)", 3, 3.5, 4/7, 1/7, 3),
        ("localized, <=1 tau per bad, cst 7", 7, 3.5, 4/7, 1/7, 3),
        ("K_near n=0", 1, 1.5, 2/3, 0.0, 2)]
for basis, setup in [("sub-leaf chain (14.44 basis)", lambda: CC.run(None, None)),
                     ("collar2 chain (a)+(b)+(c) (13.88 basis)", lambda: CC.run('new', 'max', cmax=2))]:
    setup()           # sets CC.FZ / CMAX exactly as in chain_collar2.run
    print(basis, flush=True)
    for lab, cst, tc, wa, wn, c2 in rows:
        b1, T1 = CL.bound(cst + c2, tc, wC=wn, wE=wa)
        b2, T2 = CL.bound(cst, tc, wC=wa, wE=wa)
        print("  %-36s a <= %d + %.2f M : %.2f (T*=%.1f) | all cones full loss: %.2f" % (lab, cst, tc, b1, T1, b2), flush=True)
