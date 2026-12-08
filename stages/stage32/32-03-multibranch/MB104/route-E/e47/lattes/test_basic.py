import mpmath as mp
from lattes_lib import *
mp.mp.dps=40
E=Leg((1,0,1))
print("tors", [(mp.nstr(v,8) if v!=mp.inf else 'inf',c,e) for v,c,e in E.tors])
# x_E: O->inf, T0->0, (1,0)=1/2 -> 1 : tors index with e=(1,1) is (1+i)/2=T0
vals={e:v for v,c,e in E.tors}
f=mobius_to_0inf1(vals[(1,1)],vals[(0,0)],vals[(1,0)])
print("x_E(i/2) =", mp.nstr(f(vals[(0,1)]),20), " S ->", [mp.nstr(f(w),20) for w in E.S])
for n in range(1,7):
    Ls=hnf_lattices(n); print(n,len(Ls), sorted(set(canon_unit(L) for L in Ls)), [Leg(L).valid for L in Ls])
