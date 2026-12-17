# Per-bad-vertex charge with circle classes (A2: alpha<=2, B: alpha<=1.5) and transfer t from 2C fans.
import itertools, sys
from fractions import Fraction as Fr
def fans_of(lab,deg):
    """lab[i] = None or (comp,'S'/'C'); triangle i=(b,u_i,u_{i+1}). returns list of (comp, interior list) or 'interior'."""
    out=[]
    comps=set(x[0] for x in lab if x is not None)
    for c in comps:
        touch=[(lab[i] is not None and lab[i][0]==c) or (lab[(i+1)%deg] is not None and lab[(i+1)%deg][0]==c) for i in range(deg)]
        if all(touch): out.append((c,'int',None)); continue
        for i in range(deg):
            if touch[i] and not touch[i-1]:
                k=i; tri=[]
                while touch[k%deg]: tri.append(k%deg); k+=1
                j=len(tri)
                interior=[lab[(tri[0]+s)%deg] for s in range(1,j)]
                pat=''.join('N' if x is None or x[0]!=c else x[1] for x in interior)
                out.append((c,j,pat))
    return out
def W(j,pat,bsmooth,t):
    e=pat.count('C')
    best=Fr(1,4) if (j==2) else -10**9   # singleton fan (no e)
    A2=(j==4 and bsmooth) or j==3 or (j in (2,3) and set(pat)<={'S'})
    if A2: best=max(best,3+e)
    # class B
    w=Fr(9,4)+e
    if j==2 and pat=='C': w-=2*t
    elif j>=3: w+=t*((pat[0]=='C')+(pat[-1]=='C'))
    return max(best,w)
def run(deg,t,show=False):
    best=(-1,None)
    for lab in itertools.product([None]+[(c,s) for c in range(4) for s in 'SC'],repeat=deg):
        ok=True
        for i in range(deg):
            x,y=lab[i],lab[(i+1)%deg]
            if x is not None and y is not None and (x[0]!=y[0] or (x[1]=='C' and y[1]=='C')): ok=False;break
        if not ok: continue
        if all(x is None for x in lab): continue
        # canonical comp numbering to prune
        seen=[];
        for x in lab:
            if x is not None and x[0] not in seen: seen.append(x[0])
        if seen!=sorted(seen) or (seen and seen[0]!=0): continue
        tot=0
        for c,j,pat in fans_of(lab,deg):
            if j=='int': tot+=Fr(3,2)*(6-deg)+sum(1 for x in lab if x is not None and x[1]=='C')
            else: tot+=W(j,pat,deg==8,t)
        if tot>best[0]: best=(tot,lab)
    return best
if __name__=="__main__":
    for t in [Fr(0),Fr(1,8),Fr(1,4),Fr(3,8),Fr(1,2)]:
        s=run(8,t); c=run(4,t)
        print("t=",t,"smooth",float(s[0]),s[1],"cone",float(c[0]),c[1])
