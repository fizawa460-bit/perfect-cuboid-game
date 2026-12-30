import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hur import H
from lemk_ref import F
from h1cyc import UB
import time
def C(p,k): return tuple(sorted([2]*k+[1]*(p-2*k),reverse=True))
def A(p,k): return tuple(sorted([4]*(k//2)+[2]*((p-1-2*k)//2)+[1],reverse=True))
for p in [11,13,17,19,23]:
    m=(p-1)//2
    for c in range(m//2+1,m):
        a=p-1-2*c
        out=[]
        for name,d in [('ctr',(A(p,a),A(p,a),C(p,c),C(p,c))) if a%2==0 else ('ctr',None),
                       ('nc',(A(p,c),A(p,c),C(p,a),C(p,c))) if c%2==0 else ('nc',None),
                       ('e',(C(p,m),C(p,m),C(p,a),C(p,c),C(p,c)))]:
            if d is None: continue
            t=time.time(); n=H(list(d)); u,_=UB(p,d)
            out.append('%s n/UB=%.3f'%(name,n/u))
        print(p,(a,a,c,c,c,c),' '.join(out),flush=True)
