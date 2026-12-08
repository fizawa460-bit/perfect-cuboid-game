# E47 §10 data screen: among c=2 near pairs with the (1,3) label pattern, how many have Lattès legs
import sys,collections
sys.argv=['x']
from near13 import *
def unr(an): return tuple(y for y in range(6) if len(an[y][1])==0)
for a in [2,3,4]:
    F1=load(a);F2=load(a+1);reps=orbit_reps(F1)
    C=collections.Counter()
    for i in reps:
        z1,o1=prep(F1[i][2]); u1=unr(F1[i][2])
        for c2 in F2:
            z2,o2=prep(c2[2])
            if len(z1)!=2 or len(z2)!=2: continue
            nchi=lambda o,l:sum(1 for _,x in o if x==l)
            if not (nchi(o1,1)==nchi(o2,1) and nchi(o2,2)==nchi(o1,2)+2): continue
            u2=unr(c2[2])
            L1=len(u1)>=2; L2=len(u2)>=2
            thmL = set(u1)>={4,5} and set(u2)>={4,5}
            C[('both' if L1 and L2 else 'leg1' if L1 else 'leg2' if L2 else 'none', 'ThmL' if thmL else '')]+=1
    print(a,a+1,dict(C))
