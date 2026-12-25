import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polylib import *
F28 = parse_gp(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'quot28.gp')).read())
print('deg', len(F16)-1, len(F21)-1, len(F28)-1)
for name, f, ps in [('Q16',F16,[2,3,5]),('Q21',F21,[2,3,5]),('Q28',F28,[2,3,5,7])]:
    for p in ps:
        pcs = montes1(f, p)
        ex, cl = summarize(pcs)
        tot = sum(x[0] for x in ex) + sum(c[1] for c in cl)
        print(name, 'l=%d'%p, 'exact (deg,e,f):', ex, '| clusters:', [(c[1],c[2],c[3],c[4]) for c in cl], 'total', tot)
