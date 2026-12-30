# n=12: show that each non-L2 type with a small leg also has a leg with Mon >= A_12 ("some"),
# by  #classes(small legs) <= UB  <  Ncon/12!  <= #classes(all legs)   (labelled type, points fixed).
# UB = sum over (d,e), labelled kappa, placements of the r's on the simple points of h of
#      Cl_d(kappa) * Cl_e(r),   Cl_m(.) := Ncon(m,.)/(m-1)!  (>= number of classes, since |Aut| <= m), + 2048 for M12.
import sys, itertools
from math import factorial, comb
from fractions import Fraction
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../../audits/audit2-scripts'))
from hurw_ind import Ncon
from compose import gdata, exists
n=12
def Cl(m,ks):
    ks=tuple(sorted((k for k in ks if k>0),reverse=True))
    return Fraction(Ncon(m,ks),factorial(m-1))
def UB(t):
    tot=Fraction(0)
    for d in (2,3,4,6):
        e=n//d
        for kap in itertools.product(range(d//2+1),repeat=6):
            if sum(kap)!=2*d-2 or not exists(d,kap): continue
            R=[t[b]-e*kap[b] for b in range(6)]
            if min(R)<0: continue
            ch=Cl(d,kap); slots=[d-2*x for x in kap]
            for rs in gdata(e):
                # ways to place the multiset rs on distinct simple points so that per-b sums are R
                # enumerate per-b sub-multisets
                from collections import Counter
                C=Counter(rs); vals=sorted(C)
                ways=Fraction(0)
                def rec(b,rem):
                    if b==6:
                        return 1 if all(v==0 for v in rem.values()) else 0
                    s=0
                    # choose counts c_v at b
                    for cs in itertools.product(*[range(rem[v]+1) for v in vals]):
                        if sum(cs)>slots[b] or sum(c*v for c,v in zip(cs,vals))!=R[b]: continue
                        # choose which simple points get which value: multinomial
                        w=factorial(slots[b])//(factorial(slots[b]-sum(cs))*__import__('math').prod(factorial(c) for c in cs))
                        rem2=dict(rem)
                        for c,v in zip(cs,vals): rem2[v]-=c
                        s+=w*rec(b+1,rem2)
                    return s
                ways=rec(0,dict(C))
                if ways: tot+=ch*ways*Cl(e,rs)
    return tot
for l in open('logs/small_12.tsv'):
    if 'some?' not in l: continue
    k=tuple(int(c) for c in l.split('\t')[0])
    u=UB(k)+(2048 if sorted(k)==sorted((0,4,4,4,4,6)) else 0)
    H=Fraction(Ncon(n,tuple(sorted(k,reverse=True))),factorial(n))
    print(''.join(map(str,k)), 'UB_small=%.1f'%float(u), 'H=%.1f'%float(H), 'SOME (proved)' if u<H else 'undecided')
