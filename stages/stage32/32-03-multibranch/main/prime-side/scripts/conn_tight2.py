import sys, os, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from conn import Nc
from math import factorial
from collections import Counter
def F(c):
    c4,c2,c1=c; l=c4+c2+c1
    return factorial(l-1)/(factorial(c4)*factorial(c2)*factorial(c1))
for n in range(int(sys.argv[1]),int(sys.argv[2]),4):  # n = 3 mod 4
    t=time.time(); q=(n-3)//2
    C=lambda k:(0,k,n-2*k); Aq=(q//2,(n-1-2*q)//2,1)
    D=(C(2),C(q),Aq,Aq)
    v=Nc(n,D)/factorial(n); m=n
    for c in D: m*=F(c)
    print(n,v,'%.4f'%(v/m),'%.1fs'%(time.time()-t),flush=True)
