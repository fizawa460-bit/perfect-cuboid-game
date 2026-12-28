# G1-41: genus / cusp data of X(Gamma) = H_sym/iota (Gamma in Gamma0(2)) from the recorded
# permutation data (①' working-notes 12-13 06:10 and 08:xx):
#  H_sym -> P^1_{W_b} (deg n): cycle type over W_b=+-2i and over W_b=inf ; v = W_b^2.
#  X(Gamma) -> P^1_v = X0(2) (deg n): x (v=0, elliptic pt, over B) is fixed-point-free 2^(n/2)  => e2 = 0.
#  over v=-4: same cycle type as W_b=2i ; over v=inf: blocks of C (C = cycles of W_b-inf doubled),
#  a = number of C-cycles preserved by iota (unknown), e2 + a = #fixed points of iota = 2g(H)+2 (RH, g(X)=? ).
from fractions import Fraction as F
data={7:dict(n=56, c2i={1:2,3:5,5:3,6:4}, cinf={1:6,2:16,3:6}, gX_rec=0, gH_rec=1),
      11:dict(n=220,c2i={1:3,3:12,4:16,5:9,6:12}, cinf={1:15,2:80,3:15}, gX_rec=1, gH_rec=4)}
for p,d in data.items():
    n=d['n']; c2i=d['c2i']; cinf=d['cinf']
    assert sum(k*m for k,m in c2i.items())==n and sum(k*m for k,m in cinf.items())==n
    k2i=sum(c2i.values()); kinf=sum(cinf.values())
    gH = (-2*n + 2*(n-k2i) + (n-kinf))//2 + 1
    print("p=%d  n=%d  g(H_sym) from RH over W_b-line = %d (recorded %d)"%(p,n,gH,d['gH_rec']))
    mu=3*n   # index in PSL2(Z)
    e2=0; e3=0
    for a in range(0, kinf+1, 2):
        cusps = k2i + (kinf + a)//2       # C has kinf cycles (lengths 2m); a preserved -> block m, rest paired
        g = 1 + F(mu,12) - F(e2,4) - F(e3,3) - F(cusps,2)
        fixed = e2 + a
        rh_ok = (2*gH-2) == 2*(2*g-2) + fixed
        if g==int(g) and g>=0 and rh_ok:
            print("   a=%d: cusps=%d, mu=%d, e2=%d, e3=%d -> g(X(Gamma))=%s  (recorded %d), iota fixed pts=%d"%(a,cusps,mu,e2,e3,g,d['gX_rec'],fixed))
    # sizes: B-fiber on X(Gamma) over v=0 (elliptic point, x free): n/2 points ; on H_sym: n legs
    fib = n//2
    print("   B-fiber: %d legs on H_sym, %d points on X(Gamma); must exclude orbits up to %d (H_sym) / %d (X)"%(n,fib,n//2,fib//2))
    print("   G1-41 had: index %d, g<=%s vs ~%s"%(mu, {7:15,11:56}[p], {7:42,11:165}[p]))
# general inequality: Gamma in Gamma0(2), mu=[PSL2:Gamma]=3m, B over elliptic pt of X0(2):
# fiber over that point = (m+e2)/2, half = (m+e2)/4 = mu/12 + e2/4 ;  g = 1+mu/12-e2/4-e3/3-einf/2 <= mu/12 - e2/4 (einf>=2)
print("general: g <= mu/12 - e2/4 < mu/12 + e2/4 = half B-fiber on X(Gamma), for every finite-index Gamma in Gamma0(2)")
