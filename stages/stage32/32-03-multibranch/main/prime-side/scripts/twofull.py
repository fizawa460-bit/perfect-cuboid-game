import sys; sys.path.insert(0,'/home/user/ps')
from hur import H, allparts
from math import factorial
from fractions import Fraction
import collections
def F(x):
    c=collections.Counter(x); a=1
    for _,k in c.items(): a*=factorial(k)
    return Fraction(factorial(len(x)-1),a)
p=int(sys.argv[1]); m=(p-1)//2
full=[2]*m+[1]
rows=[]
for X in allparts(p):
    if len(X)==p or p in X: continue
    for Y in allparts(p):
        if len(Y)==p or p in Y or Y>X: continue
        if (p-len(X))+(p-len(Y))!=p-1: continue
        h=H([full,full,list(X),list(Y)])
        rows.append((X,Y,h,Fraction(h)/(p*F(X)*F(Y))))
for X,Y,h,r in rows:
    print(dict(collections.Counter(X)),dict(collections.Counter(Y)),h,'ratio',r)
