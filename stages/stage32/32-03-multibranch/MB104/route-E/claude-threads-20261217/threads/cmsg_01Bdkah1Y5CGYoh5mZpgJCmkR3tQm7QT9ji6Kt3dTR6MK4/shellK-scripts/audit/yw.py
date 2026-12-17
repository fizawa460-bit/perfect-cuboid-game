# own enumeration of labelings at a boundary vertex, own fan extraction, own run tag; candidates from the audited
# catalogue (lpK3.cands) converted to y-units by hand: weight = alpha/2, alpha = (cand - e)/(3/2); singleton 1/4 kept.
import itertools, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/..')
from fractions import Fraction as Fr
import lpK3
p=dict(s=Fr(2,5),x=Fr(2,5),u=Fr(1,5),t=Fr(0),y1=Fr(-2),y2=Fr(8,5),y3=Fr(-1,5),z=Fr(7,10),zc=Fr(12,5))
def fanw(j,pat,bsm):
    e=pat.count('C'); best=None
    for c0,co in lpK3.cands(j,pat,bsm):
        val=c0+sum(v*p[k] for k,v in co.items())
        if j==2 and c0==Fr(1,4) and not co: w=Fr(1,4)
        else: w=(val-e)*Fr(2,3)/2
        best=w if best is None else max(best,w)
    return best
def fans(lab,deg):
    res=[]
    for c in sorted(set(x[0] for x in lab if x)):
        inc=lambda i:(lab[i] is not None and lab[i][0]==c)
        tr=[inc(i) or inc((i+1)%deg) for i in range(deg)]   # triangle i=(b,u_i,u_{i+1})
        if all(tr): res.append(('int',c)); continue
        st=[i for i in range(deg) if tr[i] and not tr[i-1]]
        for s in st:
            k=s; j=0
            while tr[k%deg]: j+=1; k+=1
            pat=''.join(lab[(s+q)%deg][1] if inc((s+q)%deg) else 'N' for q in range(1,j))
            res.append((j,pat))
    return res
def maxrun(lab,deg):
    m=0
    for i in range(deg):
        k=0
        while k<deg and lab[(i+k)%deg] is None: k+=1
        m=max(m,k)
    return m
best={}; allmax={'8':0,'4':0}; fanratio=0
for deg in (8,4):
  for lab in itertools.product([None]+[(c,s) for c in range(4) for s in 'SC'],repeat=deg):
    if all(x is None for x in lab): continue
    if any(lab[i] and lab[(i+1)%deg] and (lab[i][0]!=lab[(i+1)%deg][0] or lab[i][1]==lab[(i+1)%deg][1]=='C') for i in range(deg)): continue
    w=Fr(0)
    for f in fans(lab,deg):
        if f[0]=='int': w+=Fr(6-deg,2)
        else:
            fw=fanw(f[0],f[1],deg==8); w+=fw
            if deg==8 and 'C' not in f[1]: fanratio=max(fanratio,fw/f[0])
    allmax[str(deg)]=max(allmax[str(deg)],w)
    if deg==8 and all(x is None or x[1]=='S' for x in lab):
        m=maxrun(lab,deg)
        for n in range(2,m+1): best[n]=max(best.get(n,0),w)
print("floor max (all confs):",allmax)
print("shell class max:",{n:str(v) for n,v in sorted(best.items())})
print("max S-fan weight per triangle:",fanratio)
