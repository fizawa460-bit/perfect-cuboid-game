# faster exact M(x,y,lam) = #{(s,t) in C_x x C_y : st = g} for g in C_lam, integer arithmetic, vector per (x,y)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
from math import factorial
from hur import chi, allparts, csize
import swz
@lru_cache(None)
def _dims(p):
    return {mu:chi(mu,(1,)*p) for mu in allparts(p)}
@lru_cache(None)
def _vec(x,y):
    p=sum(x); F=factorial(p); D=_dims(p); out=[]
    for mu in allparts(p):
        a=chi(mu,x)
        if a==0: continue
        b=chi(mu,y)
        if b==0: continue
        out.append((mu,a*b*(F//D[mu])))
    return tuple(out)
@lru_cache(None)
def M(x,y,lam):
    p=sum(x); F=factorial(p)
    s=sum(c*chi(mu,lam) for mu,c in _vec(x,y))
    num=s*csize(x)*csize(y)
    assert num%(F*F)==0
    return num//(F*F)
swz.M=M
