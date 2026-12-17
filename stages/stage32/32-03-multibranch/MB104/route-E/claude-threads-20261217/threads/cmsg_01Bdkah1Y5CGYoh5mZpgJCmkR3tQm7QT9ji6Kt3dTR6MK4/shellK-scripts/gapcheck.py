# Independent check of the gap lemma in the hyperboloid model: b at the origin, its 8 neighbours at distance l in
# directions k*pi/4 ({3,8} star), anchor p at distance R >= 5 in direction theta, r = R + t.  Positions v with
# d(v,p) < r are outside Omega_r.  Check: they always contain >= n(t) cyclically consecutive positions, where
# n(t) = max{n : t > tau_n} (tau_n from lpshell.taus(5)), and n(t) >= 2.
import math, random
from lpshell import taus, L
tau=taus(5.0)
def pt(d,a): return (math.cosh(d), math.sinh(d)*math.cos(a), math.sinh(d)*math.sin(a))
def dist(x,y): return math.acosh(max(1.0, x[0]*y[0]-x[1]*y[1]-x[2]*y[2]))
nb=[pt(L,k*math.pi/4) for k in range(8)]
random.seed(1); bad=0; worst={}
for it in range(400000):
    R=5+random.random()*40 if it%2 else 5+random.random()*2; th=random.random()*2*math.pi; t=random.random()*L
    p=pt(R,th); r=R+t
    out=[dist(v,p)<r for v in nb]
    run=max(sum(1 for s in range(k) if all(out[(i+u)%8] for u in range(k))) and k for i in range(8) for k in range(1,9) if all(out[(i+u)%8] for u in range(k)))
    n=max(m for m in range(2,8) if t>tau[m]) if t>0 else 2
    if run<n: bad+=1
    worst[n]=min(worst.get(n,9),run)
print("violations:",bad," min observed run per class n:",dict(sorted(worst.items())))
