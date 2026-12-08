"""Re-examine float clusters >= THR of scan2 (a, family) at full precision: for each such cluster take
3 of its matched pairs, build the Mobius map, and list the chordal distances from each leg-1 odd point
to the nearest same-label leg-2 odd point (sorted). A true extra match needs distance ~ 10^-(dps)."""
import sys, numpy as np, mpmath as mp, itertools
from mixlib import *
import scan2
from classify import classify, typ
from lattes_lib import hnf_lattices
a=int(sys.argv[1]); fam=sys.argv[2]; THR=int(sys.argv[3]) if len(sys.argv)>3 else 6
def chord(x,y):
    if x==INF and y==INF: return mp.mpf(0)
    if x==INF: return 1/mp.sqrt(1+abs(y)**2)
    if y==INF: return 1/mp.sqrt(1+abs(x)**2)
    return abs(x-y)/mp.sqrt((1+abs(x)**2)*(1+abs(y)**2))
tg={}; seen=0
for (P1,P2,o1,o2) in classify(a):
    if typ(P1)+'/'+typ(P2)!=fam: continue
    for P in (P1,P2):
        if P not in tg: tg[P]=Target(P)
    L1=[(L,T,Leg(tg[P1],L,T)) for L in hnf_lattices(a) for T in ([0] if a%2 else [0,1,2,3])]
    L2=[(L,T,Leg(tg[P2],L,T)) for L in hnf_lattices(a+1) for T in ([0] if (a+1)%2 else [0,1,2,3])]
    L1=[x for x in L1 if tuple(x[2].o)==o1]; L2=[x for x in L2 if tuple(x[2].o)==o2]
    for (La,Ta,l1) in L1:
        t1=scan2.leg_tables(l1)
        for (Lb,Tb,l2) in L2:
            t2=scan2.leg_tables(l2)
            for (A1,B1) in scan2.anchor_schemes(t1,t2):
                for A2 in np.where(t2['lab']==t1['lab'][A1])[0]:
                    for B2 in np.where(t2['lab']==t1['lab'][B1])[0]:
                        if A2==B2: continue
                        c,info=scan2.best_scale(t1,t2,A1,B1,A2,B2)
                        if c+2<THR: continue
                        (off,key),D=info
                        # find a third matched pair inside the cluster
                        lv1=t1['Lg'][:,A1]-t1['Lg'][:,B1]; lv2=t2['Lg'][:,A2]-t2['Lg'][:,B2]
                        pair=None
                        for i in range(t1['N']):
                            if i in (A1,B1): continue
                            for j in range(t2['N']):
                                if j in (A2,B2) or t1['lab'][i]!=t2['lab'][j]: continue
                                if scan2.keys(np.array([lv2[j]-lv1[i]]),off)[0]==key: pair=(i,j);break
                            if pair: break
                        dps=max(l1.dps,l2.dps)
                        with mp.workdps(dps):
                            z=[l1.pts[k][0] for k in (A1,B1,pair[0])]; w=[l2.pts[k][0] for k in (A2,B2,pair[1])]
                            M=mob_from3(z,w)
                            ds=[]
                            for (v,k,_) in l1.pts:
                                mv=mob_apply(M,v)
                                ds.append(min(chord(mv,v2) for (v2,k2,_) in l2.pts if LAB[k2]==LAB[k]))
                            ds=sorted(ds)
                        seen+=1
                        if seen<=6:
                            print(f"{P1}{P2} L1={La},{Ta} L2={Lb},{Tb} float={c+2} dps={dps} 4th..8th smallest dist:",
                                  [mp.nstr(d,3) for d in ds[3:8]], " #<1e-(dps-15):",sum(1 for d in ds if d<mp.mpf(10)**(-(dps-15))),flush=True)
print("clusters >= THR examined:",seen)
