"""Generalised overlap test (diagnostic): all pairs of legs of degrees n1<=n2<=N (any degrees, not only a,a+1),
all 96 identifications of 3 branch points (labels ignored); count common chi'' points (true count, mpmath).
Also legs with Lambda in (1+i)Z[i] (label-invalid) are included here."""
import sys, itertools
import mpmath as mp
from lattes_lib import *
N=int(sys.argv[1])
def legall(L):
    lg=Leg(L)
    if lg.S is None:
        with mp.workdps(lg.dps): lg.S=lg.chi2_points()
    return lg
legs={}
for n in range(1,N+1):
    legs[n]=[legall(L) for L in hnf_lattices(n)]
def normsets(lg, orders):
    out=[]
    with mp.workdps(lg.dps):
        for (Ai,Bi,Ci) in orders:
            f=mobius_to_0inf1(lg.tors[Ai][0],lg.tors[Bi][0],lg.tors[Ci][0])
            out.append(((Ai,Bi,Ci),[f(w) for w in lg.S]))
    return out
ord24=list(itertools.permutations(range(4),3))
ord4=[tuple(c) for c in itertools.combinations(range(4),3)]
pos=[]
for n1 in range(1,N+1):
  for n2 in range(n1,N+1):
    best=0
    for i1,l1 in enumerate(legs[n1]):
      s1=normsets(l1,ord24)
      for i2,l2 in enumerate(legs[n2]):
        if n1==n2 and i2<i1: continue
        s2=normsets(l2,ord4)
        dps=min(l1.dps,l2.dps); tol=mp.mpf(10)**(-(dps-20))
        with mp.workdps(max(l1.dps,l2.dps)):
          for o1,W1 in s1:
            for o2,W2 in s2:
              c=sum(1 for w in W1 if min(abs(w-v) for v in W2)<tol*(1+abs(w)))
              if c>0:
                  pos.append((n1,n2,l1.L,l2.L,o1,o2,c,len(W1),len(W2)))
              best=max(best,c)
    print(n1,n2,"max common chi'' points:",best,flush=True)
import pickle; pickle.dump(pos,open(f'general_{N}.pkl','wb'))
print("positive examples (first 40):")
for p in pos[:40]: print(p)
