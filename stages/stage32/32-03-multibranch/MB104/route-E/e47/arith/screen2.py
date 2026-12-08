import sys,collections
sys.path.insert(0,'/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/e47/near13')
sys.argv=['x']
import os; os.chdir(sys.path[0])
from near13 import *
def unr(an): return tuple(y for y in range(6) if len(an[y][1])==0)
def odd(an): return tuple(len(an[y][0]) for y in range(6))
for a in [2,3,4]:
    F1=load(a);F2=load(a+1);reps=orbit_reps(F1)
    C=collections.Counter(); OV=collections.Counter()
    for i in reps:
        z1,o1=prep(F1[i][2]); u1=unr(F1[i][2])
        for c2 in F2:
            z2,o2=prep(c2[2])
            if len(z1)!=2 or len(z2)!=2: continue
            nchi=lambda o,l:sum(1 for _,x in o if x==l)
            if not (nchi(o1,1)==nchi(o2,1) and nchi(o2,2)==nchi(o1,2)+2): continue
            u2=unr(c2[2])
            C[(u1,u2)]+=1
            OV[(odd(F1[i][2]),odd(c2[2]))]+=1
    print('a=',a,sum(C.values()))
    for k,v in sorted(C.items(),key=lambda t:-t[1]): print('  unr1',k[0],'unr2',k[1],v)
    print('  odd-vector classes (top 12):')
    for k,v in sorted(OV.items(),key=lambda t:-t[1])[:12]: print('   ',k,v)
