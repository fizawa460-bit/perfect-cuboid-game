import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hur import H
from lemk_ref import F
from h1cyc import UB
def C(p,k): return tuple(sorted([2]*k+[1]*(p-2*k),reverse=True))
def A(p,k): return tuple(sorted([4]*(k//2)+[2]*((p-1-2*k)//2)+[1],reverse=True))
for p in [11,13,17,19,23,29]:
    m=(p-1)//2; c=m-1
    rows=[('e',(C(p,m),C(p,m),C(p,2),C(p,c),C(p,c))),('ctr',(A(p,2),A(p,2),C(p,c),C(p,c)))]
    if c%2==0: rows.append(('nc',(A(p,c),A(p,c),C(p,2),C(p,c))))
    out=[]
    for nm,d in rows:
        n=H(list(d)); u,_=UB(p,d); out.append('%s n=%d UB=%d r=%.4f'%(nm,n,u,n/u))
    print(p,' | '.join(out),flush=True)
