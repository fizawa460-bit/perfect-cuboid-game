"""sub-label4: chain values for the S24 count with the bulk formula (argument principle on bad nets).
Loss of a non-good vertex v in a bad net U whose boundary cycles lie in good components of n(U) distinct S4-types:
   n = 1: 1 (only the exact function)            -> a <= 0 + M/2      (cst 1 used, log needs > 0)
   n = 2: 1 + m_v (exact + n_Fix(s^-1 t))        -> a <= 1 + (1/2) sum (1 + m_v)  = 1 + 1.5 M, cone 2/3
   n >= 3: trivial 1 + 23 m/3 (= C')             -> a <= 23 + (49/6) M      (unconditional S24; C'' 13.88 stays better)
Same chains as label3-scripts/chain3.py (sub-leaf 14.44 basis; collar2 (a)+(b)+(c) 13.88 basis).
Rows: (label, cst, tc, wE = cone/smooth loss, wC = matched-anchor/smooth loss)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'collar2-scripts'))
import chain_collar2 as CC
CL = CC.CL
CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
rows = [("check C'' (7+2, 5.5, 6/11, 2/11)", 9, 5.5, 6/11, 2/11),
        ("S24 unconditional (C', cst 23)", 23, 49/6, 26/49, 26/49),
        ("H2: n(U)<=2, a<=1+1.5M", 1, 1.5, 2/3, 2/3),
        ("H2 with cst 23", 23, 1.5, 2/3, 2/3),
        ("H1: n(U)=1, a<=M/2", 1, 0.5, 1.0, 1.0),
        ("H1 with cst 23", 23, 0.5, 1.0, 1.0)]
for basis, setup in [("sub-leaf chain (14.44 basis)", lambda: CC.run(None, None)),
                     ("collar2 chain (a)+(b)+(c) (13.88 basis)", lambda: CC.run('new', 'max', cmax=2))]:
    setup()
    print(basis, flush=True)
    for lab, cst, tc, wE, wC in rows:
        b, T = CL.bound(cst, tc, wC=wC, wE=wE)
        print("  %-36s a <= %d + %.3f M : %.2f (T*=%.1f)" % (lab, cst, tc, b, T), flush=True)
