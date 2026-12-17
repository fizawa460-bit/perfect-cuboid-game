# Independent per-bad-vertex check: own labelling enumeration, own fan extraction, own weight function.
from fractions import Fraction as Fr
import itertools, sys
h=Fr(3,2)
def weight(j,pat,bsm,p,assumeS=False):
    e=pat.count('C'); s,x,u,t,y1,y2,y3,z,zc=[p[k] for k in 's x u t y1 y2 y3 z zc'.split()]
    W=[]
    if j==2: W.append(Fr(1,4))                       # singleton / pair (direct count)
    if j==4 and bsm: W.append(3+e)                   # bigon
    if j==3: W.append(3-h*u+e if e>0 else 3+3*u)     # (3,3,3)
    if j==2 and pat=='S': W+= [3-h*s, h*x, h*y3, h*y2, h*z]
    if j==3 and pat=='SS': W.append(3+h*s)
    if j==6 and bsm and pat[0]==pat[-1]=='S': W.append(9-Fr(9,2)*x+e)
    if j==4 and bsm and pat[0]==pat[2]=='S': W.append(Fr(9,2)-h*y3+e)
    if j==2 and pat=='C': W.append(1+h*y1)
    if j==4 and bsm and {pat[0],pat[2]}=={'C','S'} and pat[1]=='S': W.append(Fr(9,2)-Fr(3,4)*(y1+y2)+e)
    if j==3 and e==0: W+=[5-2*z, 15-6*z-3*zc]
    if j==3 and e>0: W.append(e+h*zc)
    if j==2 and pat=='C': W.append(h*Fr(9,7)+1-2*t)
    else: W.append(h*Fr(4,3)+e+(t*((pat[0]=='C')+(pat[-1]=='C')) if j>=3 else 0))
    return max(W)
def labellings(deg,S=False):
    # labels: None or (comp,type); comps in order of first appearance
    out=[]
    def rec(i,lab,ncomp):
        if i==deg:
            # cyclic check last-first
            a,b=lab[-1],lab[0]
            if a and b and (a[0]!=b[0] or a[1]==b[1]=='C'): return
            if all(l is None for l in lab): return
            if S:
                cs=[(k,l[0]) for k,l in enumerate(lab) if l and l[1]=='C']
                for (k1,c1),(k2,c2) in itertools.combinations(cs,2):
                    d=min((k1-k2)%deg,(k2-k1)%deg)
                    if c1==c2 and d in (2,4): return
            out.append(tuple(lab)); return
        opts=[None]
        prev=lab[-1] if lab else None
        for c in range(ncomp+1):
            if c>3: break
            for ty in 'SC':
                if prev and (prev[0]!=c or (prev[1]=='C' and ty=='C')): continue
                opts.append((c,ty))
        for o in opts:
            rec(i+1,lab+[o],ncomp+(1 if o and o[0]==ncomp else 0))
    rec(0,[],0); return out
def fans(lab):
    deg=len(lab); res=[]
    for c in set(l[0] for l in lab if l):
        inC=[bool(l and l[0]==c) for l in lab]
        tri=[inC[i] or inC[(i+1)%deg] for i in range(deg)]   # triangle i between positions i,i+1
        if all(tri): res.append(('int',sum(1 for l in lab if l and l[1]=='C'))); continue
        for i in range(deg):
            if tri[i] and not tri[i-1]:
                k=i; n=0
                while tri[k%deg]: n+=1; k+=1
                inner=[lab[(i+s)%deg] for s in range(1,n)]
                res.append((n,''.join(l[1] if (l and l[0]==c) else 'N' for l in inner)))
    return res
def run(p,S):
    out={}
    for deg in (8,4):
        best=(Fr(-99),None); n=0
        for lab in labellings(deg,S):
            n+=1
            tot=Fr(0)
            for f in fans(lab):
                if f[0]=='int': tot+=h*(6-deg)+f[1]
                else: tot+=weight(f[0],f[1],deg==8,p)
            if tot>best[0]: best=(tot,lab,fans(lab))
        out[deg]=(n,best)
    return out
p0=dict(s=Fr(1,2),x=Fr(7,9),u=Fr(1,4),t=Fr(3,14),y1=Fr(-1),y2=Fr(5,3),y3=Fr(1,3),z=Fr(23,24),zc=Fr(11,6))
pS=dict(s=Fr(4,9),x=Fr(16,27),u=Fr(2,9),t=Fr(2,3),y1=Fr(-2,3),y2=Fr(14,9),y3=Fr(4,9),z=Fr(1),zc=Fr(16,9))
for name,p,S in (('noS',p0,False),('S',pS,True)):
    r=run(p,S)
    for deg in (8,4): print(name,deg,"#labellings",r[deg][0],"max",r[deg][1][0],r[deg][1][2])
