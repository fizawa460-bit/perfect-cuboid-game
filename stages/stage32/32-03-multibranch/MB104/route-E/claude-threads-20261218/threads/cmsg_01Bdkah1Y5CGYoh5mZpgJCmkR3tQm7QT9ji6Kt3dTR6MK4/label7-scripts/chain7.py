"""sub-label7: chain values (copy rn7.py of renewal-scripts/rn.py, 'free' mode = audited Lemma Y chain).
start 'plain' = Lemma Y as audited; 'disk' = sec.4 start (cone-pi discs of radius l/2 around P-anchors removed).
Area-fraction rows (sec.3): single coset psi, a <= (2 + 2M)/(1 - F) when the good components of type != psi
meet at most a fraction F of the 8a triangles (boundary charge +1 per adjacent bad vertex: numerical, mix.py)."""
import rn7 as rn
rn.MODE = 'free'
rows = [("C'' (uncond.)", dict()), ("K_near (all id)", dict(tc=1.5, cst=3, wC=0.0, wE=2/3))]
for F in (0.5, 0.25, 0.1, 0.0):
    rows.append(("F<=%.2f single coset" % F, dict(tc=2 / (1 - F), cst=2 / (1 - F), wC=0.25, wE=0.75)))
for st in ('plain', 'disk'):
    rn.START = st
    for lab, kw in rows:
        b, Tb = rn.bd.bound(cfl=1.0, **kw)
        print("%-6s %-24s %.3f (T*=%.1f)" % (st, lab, b, Tb), flush=True)
