# independent re-check of captured certificates (own polynomial arithmetic), and P at integer points of each leaf vs fev2
import sys, pickle, itertools, random, subprocess
sys.path.insert(0,'/home/user/s44/audit')
from fractions import Fraction as Fr
_src=open('/home/user/s44/audit/aud1.py').read(); exec(_src[:_src.index('random.seed(')])
fn=sys.argv[1]; inst=sys.argv[2]; n=4
samp=pickle.load(open(fn,'rb'))
def mul(a,b):   # affine forms (len n+1) -> dict monomial(tuple of var idx sorted)->coef
    R={}
    for i in range(n+1):
        for j in range(n+1):
            if a[i]==0 or b[j]==0: continue
            k=tuple(sorted(x for x in (i,j) if x<n)); R[k]=R.get(k,0)+Fr(a[i])*Fr(b[j])
    return R
def lin(a):
    d={():Fr(a[n])}
    for i in range(n):
        if a[i]!=0: d[(i,)]=Fr(a[i])
    return d
def Pdict(P):
    R={}
    for (i,j),v in P.items():
        k=tuple(sorted(x for x in (i,j) if x>=0)); R[k]=R.get(k,0)+Fr(v)
    return R
okc=0; bad=0; ptbad=0; pts=0
random.seed(3)
for P,cs,sol in samp:
    R={}
    for k,x in sol.items():
        assert x>=0
        if k[0]=='1': t={():Fr(1)}
        elif k[0]=='s': t=lin(cs[k[1]])
        else: t=mul(cs[k[1]],cs[k[2]])
        for m,v in t.items(): R[m]=R.get(m,0)+x*v
    Q=Pdict(P)
    if all(R.get(m,0)==Q.get(m,0) for m in set(R)|set(Q)): okc+=1
    else: bad+=1
    # integer points in the leaf: small search around a random interior-ish point
    import re
    found=None
    for t in range(6):
        d=[random.randint(-3,3) for _ in range(n)]
        lp=["min: "+" + ".join(f"{d[i]} q{i}" for i in range(n))+";"]
        lp+=[" + ".join(f"{float(-Fr(g[i])):.12g} q{i}" for i in range(n))+f" <= {float(Fr(g[n])):.12g};" for g in cs]
        lp+=[f"q{i} >= 0; q{i} <= 200;" for i in range(n)]
        o=subprocess.run(['lp_solve','-S4'],input="\n".join(lp)+"\n",capture_output=True,text=True).stdout
        xs=dict((int(a),float(b)) for a,b in re.findall(r'^q(\d)\s+(\S+)',o,re.M))
        if len(xs)<n: continue
        for dd in itertools.product((-1,0,1,2),repeat=n):
            q=[int(xs[i]//1)+dd[i] for i in range(n)]
            if min(q)>=0 and all(sum(Fr(g[i])*q[i] for i in range(n))+Fr(g[n])>=0 for g in cs): found=q; break
        if found: break
    if found:
        q=found
        v=sum(Fr(c)*(1 if i<0 else q[i])*(1 if j<0 else q[j]) for (i,j),c in P.items())
        ind,_=points(inst,q); pts+=1
        if v>ind: ptbad+=1; print('POINT BAD',q,v,ind)
print(fn,'certificates ok',okc,'bad',bad,'| leaf points checked',pts,'P>true',ptbad)
