import sys; sys.path.insert(0,'/home/user/ps')
from hur import H
from math import factorial
from fractions import Fraction
import collections
def F(x):
    c=collections.Counter(x); a=1
    for _,k in c.items(): a*=factorial(k)
    return Fraction(factorial(len(x)-1),a)
for p in [int(a) for a in sys.argv[1:]]:
    m=(p-1)//2; full=[2]*m+[1]
    for c in range(1,m):
        vY=c; vX=p-1-c   # X=(4^x,2^y,1): sum 4x+2y+1=p, ind = p-(x+y+1) = vX
        for x in range(0,p//4+1):
            y=(p-1-4*x)//2
            if 4*x+2*y+1!=p or y<0: continue
            if p-(x+y+1)!=vX: continue
            X=[4]*x+[2]*y+[1]; Y=[2]*c+[1]*(p-2*c)
            h=H([full,full,X,Y]); r=Fraction(h)/(p*F(X)*F(Y))
            print(p,'x',x,'y',y,'c',c,'n',h,'ratio',float(r),'n/FF',Fraction(h)/(F(X)*F(Y)),flush=True)
