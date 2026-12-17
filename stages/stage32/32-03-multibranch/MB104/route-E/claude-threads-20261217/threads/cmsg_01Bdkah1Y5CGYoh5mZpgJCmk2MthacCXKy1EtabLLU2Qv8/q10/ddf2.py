import pickle
from math import lcm
from collections import Counter
exec(open('ddf.py').read().split('for L in (32,8):')[0].replace("res=pickle.load(open('layerpoly_a0.pkl','rb'))",""))
res=pickle.load(open('poly1111_q2.pkl','rb'))
for L in (21,4):
    co=res[L][::-1]
    den=lcm(*[c.denominator for c in co]); ints=[int(c*den) for c in co]
    pats=Counter(); big=[]; sqf=0
    for p in primes(4000)[3:]:
        if den%p==0: continue
        f=[x%p for x in ints]; trim(f)
        if len(f)-1!=L: continue
        if len(pgcd(f,deriv(f,p),p))>1: continue
        sqf+=1
        pt=tuple(ddf(f,p)); pats[pt]+=1
        if any(d>L//2 and all(d%q for q in range(2,d)) for d in pt): big.append((p,pt))
    print('layer',L,'squarefree primes',sqf,'patterns',len(pats)); print(' top',pats.most_common(10)); print(' big prime cycles',big[:4])
    pickle.dump(pats,open('pats1111_%d.pkl'%L,'wb'))
