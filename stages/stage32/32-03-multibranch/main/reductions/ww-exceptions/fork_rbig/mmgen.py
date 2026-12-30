# Worst case of the general-r main-main count (Lemma N + (F) + holed B1/B2), see fork_rbig.md.
# For each side option we give (e1,e2,cost1,cost2); cost_j uses leg j as the counting leg.
import sys, itertools
from fractions import Fraction as Fr
def side_options(row, R):
    opts=[]
    for e1 in range(0,R+1):
      for e2 in range(0,R+1):
        if e1==0 and e2==0: continue
        if e1==0 or e2==0:   # unshared side
            if row=='6' or row=='5': continue           # all sides shared
            if row=='2' and e2==0: continue             # only leg-2 unshared in row 2
            e=e1 or e2; leg=1 if e1 else 2
            best=None
            for z in range(1,e+1):
                c=[Fr(0),Fr(0)]
                c[leg-1]+=2*e-1-z+Fr(z,2)               # D-part + Omega-dir m-part
                c[0]+=e; c[1]+=e                         # T <= e
                opts.append((e1,e2,c[0],c[1],'unsh'))
            continue
        for z1 in range(1,e1+1):
          for z2 in range(1,e2+1):
            D1=2*e1-1-z1; D2=2*e2-1-z2
            s=min(2*e1+2+z1,2*e2+2+z2)
            sN=min(2*e1+2+2*z1,2*e2+2+2*z2)
            # good (related), only e1==e2, z1==z2
            if e1==e2 and z1==z2:
                e=e1
                opts.append((e1,e2,D1+Fr(z1,2)+4*e,D2+Fr(z2,2)+4*e,'goodO'))
                opts.append((e1,e2,D1+4*e,D2+4*e,'good'))
            # bad, Omega-free B-bar direction (parity of z equal)
            if (z1-z2)%2==0 and max(e1,e2)>=2:
                L=e1+e2          # H_Y = e1+e2+coinc, coinc+T <= s
                opts.append((e1,e2,D1+s+L,D2+s+L,'badF'))
            # bad in Omega direction
            opts.append((e1,e2,D1+Fr(z1,2)+s,D2+Fr(z2,2)+s,'badO'))
            # bad in non-Bbar direction
            if max(e1,e2)>=2: opts.append((e1,e2,D1+sN,D2+sN,'badN'))
    return opts
def threshold(row,r):
    if row=='2': R1,R2=r-1,r; c=(3,1)
    else: R1,R2=r,r; c=((1,1) if row in '56' else (2,2))
    opts=side_options(row,max(R1,R2))
    # prune dominated options per (e1,e2)
    best={}
    for e1,e2,a,b,t in opts:
        L=best.setdefault((e1,e2),[])
        L.append((a,b,t))
    for k in best:
        L=list({(a,b):(a,b,t) for a,b,t in best[k]}.values()); P=[]
        for x in L:
            if not any((y[0]>=x[0] and y[1]>=x[1]) and (y[0],y[1])!=(x[0],x[1]) for y in L): P.append(x)
        best[k]=P
    # DP over (S1,S2) -> Pareto set of (cost1,cost2)
    from collections import defaultdict
    dp=defaultdict(set); dp[(0,0)].add((Fr(0),Fr(0),()))
    for S1 in range(R1+1):
      for S2 in range(R2+1):
        cur=list(dp[(S1,S2)])
        for (e1,e2),L in best.items():
            if S1+e1>R1 or S2+e2>R2: continue
            for a,b,t in L:
                for x,y,h in cur:
                    dp[(S1+e1,S2+e2)].add((x+a,y+b,h+((e1,e2,t),)))
        # prune
        if (S1,S2)!=(0,0):
            pass
      # prune all
      for k in list(dp):
        L=list(dp[k]); P=[]
        L.sort(key=lambda t:(-t[0],-t[1]))
        mx=None
        for x,y,h in L:
            if mx is None or y>mx: P.append((x,y,h)); mx=y
        dp[k]=set(P)
    worst=None
    for x,y,h in dp[(R1,R2)]:
        v=min(x-2*r+c[0], y-2*r+c[1])
        if worst is None or v>worst[0]: worst=(v,h)
    return worst
if __name__=='__main__':
    for row in sys.argv[1].split(','):
        for r in [int(t) for t in sys.argv[2].split(',')]:
            v,h=threshold(row,r)
            print(row,r,'need p >=',float(v),' worst:',h)
