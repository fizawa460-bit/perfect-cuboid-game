import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hur import chi, allparts, csize
from math import factorial
from fractions import Fraction
import collections, random
def F(x):
    c=collections.Counter(x); a=1
    for _,k in c.items(): a*=factorial(k)
    return Fraction(factorial(len(x)-1),a)
def M(p,al,be,mu):
    s=Fraction(0)
    for lam in allparts(p):
        d=chi(lam,(1,)*p)
        t=chi(lam,al)*chi(lam,be)*chi(lam,mu)
        if t: s+=Fraction(t,d)
    return Fraction(csize(al)*csize(be),factorial(p))*s
def v(x): return sum(x)-len(x)
p=int(sys.argv[1]); random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
P=[x for x in allparts(p)]
bad=0; tests=0
for al in P:
    for be in P:
        if be>al: continue
        if v(al)+v(be)>p-2 or v(al)==0 or v(be)==0: continue
        S=sum(M(p,al,be,mu)*F(mu) for mu in P if v(mu)==v(al)+v(be))
        tests+=1
        if S!=p*F(al)*F(be):
            bad+=1
            if bad<6: print('fail',al,be,S,p*F(al)*F(be))
print('p',p,'tests',tests,'fails',bad)
