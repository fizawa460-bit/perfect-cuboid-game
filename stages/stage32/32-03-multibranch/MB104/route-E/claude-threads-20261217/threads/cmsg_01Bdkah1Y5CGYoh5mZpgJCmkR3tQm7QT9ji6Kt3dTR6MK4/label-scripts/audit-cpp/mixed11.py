# per-bad-vertex max for seedless2 (factor 11) when some components are 3-cycle components (charge 7/6 per fan,
# interior (1/2)(6-deg), no cone terms, no seed restrictions on cone positions)
import sys, itertools
from fractions import Fraction as Fr
D='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/seedless-scripts/sd2'
sys.path.insert(0,D)
import lpK3
from perbad2 import fans_of
p0=dict(s=Fr(1,2),x=Fr(7,9),u=Fr(1,4),t=Fr(3,14),y1=Fr(-1),y2=Fr(5,3),y3=Fr(1,3),z=Fr(23,24),zc=Fr(11,6))
def Wseed(j,pat,bsm):
    return max(c0+sum(v*p0[k] for k,v in co.items()) for c0,co in lpK3.cands(j,pat,bsm))
def run(deg):
    best=(Fr(-99),None)
    for lab in itertools.product([None]+[(c,s) for c in range(4) for s in 'SC'],repeat=deg):
        seen=[]
        for x in lab:
            if x is not None and x[0] not in seen: seen.append(x[0])
        if seen!=list(range(len(seen))) or not seen: continue
        for kinds in itertools.product('NT',repeat=len(seen)):   # N=seedless, T=3-cycle
            ok=True
            for i in range(deg):
                x,y=lab[i],lab[(i+1)%deg]
                if x is not None and y is not None:
                    if x[0]!=y[0]: ok=False;break
                    if x[1]=='C' and y[1]=='C' and kinds[x[0]]=='N': ok=False;break
            if not ok: continue
            # 3-cycle comps: at most 2 cones total (h<=2) -- don't impose, safe side
            tot=Fr(0)
            for c,j,pat in fans_of(lab,deg):
                if kinds[c]=='T':
                    tot+= Fr(1,2)*(6-deg) if j=='int' else Fr(7,6)
                else:
                    if j=='int': tot+=Fr(3,2)*(6-deg)+sum(1 for x in lab if x is not None and x[1]=='C')
                    else: tot+=Wseed(j,pat,deg==8)
            if tot>best[0]: best=(tot,lab,kinds)
    return best
print("smooth",run(8)); print("cone",run(4))
