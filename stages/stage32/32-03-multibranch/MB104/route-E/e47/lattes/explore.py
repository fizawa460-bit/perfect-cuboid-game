import mpmath as mp
from lattes_lib import *
from scan import leg_data
mp.mp.dps=60
for n in [1,2,3,4,5]:
    for L in sorted(set(canon_unit(L) for L in hnf_lattices(n))):
        d=leg_data(L,2)
        if not d: continue
        for c in d['cf'][:2]:
            t=c['u']
            pt=mp.findpoly(t.real,8,maxcoeff=10**6) if abs(t.imag)<1e-40 else None
            print(n,L,c['cfg'],'t=',mp.nstr(t,15),pt)
            print('    S:',[mp.nstr(w,10) for w in c['W']])
            print('    S^2/t:',[mp.nstr(w**2/t,10) for w in c['W']])
