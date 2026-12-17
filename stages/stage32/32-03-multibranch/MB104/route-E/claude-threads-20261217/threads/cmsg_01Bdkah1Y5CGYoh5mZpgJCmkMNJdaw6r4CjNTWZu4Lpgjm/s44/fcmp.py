import sys
from fastN import Ndis,H,typ,ttyp
from mainterm import main_alt,main_adj
from math import factorial as f
def F(p,a):
    m=(p-1)//2;r=m-a
    return p*p*(f(m+a)//(f(r)*f(2*a+1)))*(f(m+r)//(f(a)*f(2*r+1)))
for p in map(int,sys.argv[1:]):
    m=(p-1)//2
    for a in range(1,m):
        r=m-a
        if a>r: continue
        e,od=(a,r) if a%2==0 else (r,a)
        mus=tuple(sorted(x for x in (typ(p,m),typ(p,od),ttyp(p,e),ttyp(p,e)) if any(y>1 for y in x)))
        nd=Ndis(p,mus)/f(p)
        sa=H(p,mus)
        Fv=F(p,a)
        print(p,a,'F/Ndis_alt %.4f'%(Fv/nd),'Ndis_alt/s_alt %.4f'%(nd/sa),'Ndis_alt/main %.4f'%(nd/main_alt(p,a,r)),flush=True)
