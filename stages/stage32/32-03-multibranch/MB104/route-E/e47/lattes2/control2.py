"""positive control for scan2: a leg against a Mobius-moved copy of itself must match all 2n+4 odd points."""
import copy, numpy as np, mpmath as mp
from mixlib import *
import scan2
for P,n,L,Ti in [((0,2),5,(1,0,5),0),((0,4),6,(2,1,3),1),((2,4),7,(7,3,1),0),((4,5),4,(2,0,2),2),((0,2),9,(1,0,9),0)]:
    tg=Target(P); lg=Leg(tg,L,Ti); lg2=copy.copy(lg)
    M=(mp.mpc(2,1),mp.mpc(-1,3),mp.mpc(0.5,-0.2),mp.mpc(1,1))
    with mp.workdps(lg.dps): lg2.pts=[(mob_apply(M,v),k,b) for v,k,b in lg.pts]
    t1=scan2.leg_tables(lg); t2=scan2.leg_tables(lg2)
    br=[i for i in range(t1['N']) if t1['br'][i]][:2]
    c,info=scan2.best_scale(t1,t2,br[0],br[1],br[0],br[1]); (off,key),D=info
    tc=scan2.true_count(t1,t2,br[0],br[1],br[0],br[1],key,off)
    print(P,n,L,Ti,"float matched",c+2,"true",tc,"of",2*n+4)
