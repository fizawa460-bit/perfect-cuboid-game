from cypari2 import Pari
from math import gcd
import json
p = Pari(); p("allocatemem(1<<31)")
def scout(name, model, umax):
    rows = []
    for u in range(2, umax+1):
        for v in range(1, u):
            if gcd(u,v)!=1: continue
            a2, a4 = model(u,v)
            E = p(f"ellinit([0,{a2},0,{a4},0])")
            r = p(f"ellrank({E})")
            rows.append((u, v, int(r[0]), int(r[1])))
    n0 = sum(1 for r in rows if r[3]==0); n1 = sum(1 for r in rows if r[2]>=1); nu = len(rows)-n0-n1
    print(f"{name}: fibers={len(rows)} certified rank0={n0} rank>=1={n1} uncertain={nu}")
    print(f"   rank0 examples: {[r[:2] for r in rows if r[3]==0][:12]}")
    return rows
# E4: Y^2 = X^3 + (-u^4+6u^2v^2-v^4) X^2 - 4u^2v^2(u^2-v^2)^2 X
rowsI = scout("class I (E4)", lambda u,v: (-u**4+6*u*u*v*v-v**4, -4*u*u*v*v*(u*u-v*v)**2), 40)
# E0: roots 0, 8u^2v^2(u^4+v^4), (u^2+v^2)^4 -> a2 = -(r1+r2), a4 = r1*r2
rowsIII = scout("class III (E0)", lambda u,v: (-(8*u*u*v*v*(u**4+v**4) + (u*u+v*v)**4), 8*u*u*v*v*(u**4+v**4)*(u*u+v*v)**4), 30)
json.dump({'I': rowsI, 'III': rowsIII}, open('/tmp/step1b_scout2.json','w'))
