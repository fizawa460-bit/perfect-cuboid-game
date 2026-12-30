# For (H1,H2)=(V4,V4) in S4 and A5: list every component type (a1,a2,s) that occurs in an
# A-pattern with |A|<=4 in some Gamma-orbit (exact enumeration).  Claim: (1,1,s) never occurs.
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from groups import *
from exact_patterns import exact_patterns
for Gr, st in [S4(), A5()]:
    for H1, H2 in pairs(Gr):
        if len(H1) != 4 or len(H2) != 4: continue
        orbs = [Orbit(Gr, C, H1, H2, 'exc%d(%d)' % (j, len(Gr.G) // len(C))) for j, C in enumerate(st)] + \
               [Orbit(Gr, frozenset([Gr.e]), H1, H2, 'gen(%d)' % len(Gr.G))]
        for o in orbs:
            P = exact_patterns(o)
            comps = sorted(set(c for p in P for c in p))
            print(Gr.name, o.name, 'allowed' if o.allowed else 'not', 'patterns:', sorted(P), 'component types:', comps)
            assert not any(c[0] == 1 and c[1] == 1 for c in comps)
print('OK: no (1,1,s) component for (V4,V4)')
