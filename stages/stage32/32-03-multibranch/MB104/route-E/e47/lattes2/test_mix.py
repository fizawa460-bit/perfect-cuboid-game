import mpmath as mp, itertools
from mixlib import *
mp.mp.dps=40
for P in [(0,2),(0,4),(2,4),(4,5)]:
    tg=Target(P)
    print("P=",[NM[k] for k in P],"tau=",mp.nstr(tg.tau,12),"Qperm",[NM[k] for k in tg.Qperm])
    # j via Legendre lambda = theta2^4/theta3^4
    lam=(mp.jtheta(2,0,tg.q)/mp.jtheta(3,0,tg.q))**4
    print("   j =",mp.nstr(256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2),15))
    # leg checks: degree 3 & 4, consistency p(x'(z)) = b on fibres
    for n in (3,4):
        for L in hnf_lattices(n)[:2]:
            for Ti in range(4):
                lg=Leg(tg,L,Ti)
                vals=[v for v,_,_ in lg.pts]
                fin=[v for v in vals if v!=INF]
                dmin=min(abs(a-b) for a,b in itertools.combinations(fin,2))
                print("   n=%d L=%s T=%d o=%s  #pts=%d  min sep=%s"%(n,L,Ti,lg.o,len(vals),mp.nstr(dmin,3)))
