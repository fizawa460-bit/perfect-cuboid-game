# Shows that, for X(Gamma)=H_sym/iota over P^1_v (v=W_b^2), Riemann-Hurwitz for H_sym->X(Gamma)
# is the SAME equation as the genus formula, so it cannot determine a (= iota-fixed points over W_b=inf).
# Extra constraint: an iota-fixed point over W_b=inf must have odd ramification e (t^e -> -t^e with t -> -t).
from fractions import Fraction as F
data={7:dict(n=56,c2i={1:2,3:5,5:3,6:4},cinf={1:6,2:16,3:6}),
      11:dict(n=220,c2i={1:3,3:12,4:16,5:9,6:12},cinf={1:15,2:80,3:15})}
for p,d in data.items():
    n=d['n']; cy=sum(d['c2i'].values()); kinf=sum(d['cinf'].values())
    gH=1+F(n,2)-cy-F(kinf,2)
    odd={e:m for e,m in d['cinf'].items() if e%2}
    sols=[]
    # a = sum over odd e of a_e, a_e <= m_e, a_e = m_e mod 2
    def rec(items,acc):
        if not items: sols.append(acc); return
        (e,m),rest=items[0],items[1:]
        for ae in range(m%2,m+1,2): rec(rest,acc+ae)
    rec(sorted(odd.items()),0)
    out=set()
    for a in sorted(set(sols)):
        e2=0
        g_formula=1+F(3*n,12)-F(e2,4)-F(cy+F(kinf+a,2),2)
        g_rh=(2*gH-2-e2-a)/4+2-1   # from 2gH-2 = 2(2gX-2)+e2+a
        g_rh=F(2*gH-2-e2-a,4)+1
        assert g_formula==g_rh
        if g_formula>=0 and g_formula.denominator==1: out.add((a,int(g_formula),cy+(kinf+a)//2))
    print("p=%d g(H_sym)=%s ; admissible (a, g(X), cusps):"%(p,gH),sorted(out))
