import sys; sys.path.insert(0,'/home/user/w11/s44')
from symcount import Ndis,Ncon,typ
from math import factorial
from fractions import Fraction
import hk_lib as h
for d in [3,7,11]:
    m=(d-1)//2;j=(m-1)//2
    T=tuple(sorted([4]*j+[2,1],reverse=True)); o=typ(d,m); t=typ(d,1)
    mus=tuple(sorted(x for x in (o,t,T,T) if any(e>1 for e in x)))
    print(d,"Ndis/d!",Fraction(Ndis(d,mus),factorial(d)),"mine",h.Hsum(d,[(3,),(1,1,1)])/4,"Ncon/d!",Fraction(Ncon(d,mus),factorial(d)))
