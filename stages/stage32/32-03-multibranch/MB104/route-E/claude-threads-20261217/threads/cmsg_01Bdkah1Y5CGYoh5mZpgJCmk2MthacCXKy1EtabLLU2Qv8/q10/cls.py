import sys,itertools; sys.path.insert(0,'/home/user/q10')
from t2 import *
from collections import Counter
# class data for 0211 (from deduction): per prime, list of (size, {ref: value})
CL={3:[(9,{'a0':Fr(3)}),(10,{'a0':Fr(0)}),(12,{'a0':Fr(-9,4)}),(9,{'a0':Fr(-3)})],
    2:[(8,{'a0':Fr(2),'a1':Fr(3)}),(8,{'a0':Fr(-2),'a1':Fr(1)}),(16,{'a0':Fr(0),'a1':Fr(1)}),(8,{'a0':Fr(0),'a1':Fr(2)})],
    '2+i':[(25,{'a0':Fr(-3)}),(15,{'a0':Fr(0)})],'2-i':[(25,{'a0':Fr(-3)}),(15,{'a0':Fr(0)})]}
def slopes(co,l,n):
    if l==3: return newton(co,3,n)
    if l==2: return newton(co,2,n)
    return newtonpi(co,(2,1) if l=='2+i' else (2,-1),n)
def multisets(hvals,refs,l):
    n=len(hvals); out={}
    tests=[(None,0)]+[(r,s) for r in CL[l][0][1] for s in (1,-1)]
    for r,s in tests:
        vals=hvals if r is None else [mul(h,pw(refs[r][k],s)) for k,h in enumerate(hvals)]
        co=analyze(vals)
        if co is None: return None
        out[(r,s)]=Counter(slopes(co,l,n))
    return out
def deduce(ms,l):
    base=ms[(None,0)]; cands=list(base)
    cl=CL[l]; sols=[]
    for asg in itertools.product(cands,repeat=len(cl)):
        ok=True
        for (r,s),M in ms.items():
            C=Counter()
            for (sz,rv),x in zip(cl,asg): C[x+(s*rv[r] if r else 0)]+=sz
            if C!=M: ok=False;break
        if ok: sols.append(asg)
    return sols
