import sys, os, time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from conn import Nc, Ntot
from fractions import Fraction as Fr
from math import factorial
for n in range(int(sys.argv[1]),int(sys.argv[2]),2):
    t=time.time(); q=(n-3)//2
    C=lambda k:(0,k,n-2*k); A=(0,(n-1)//2,1); A4=(1,(n-5)//2,1)
    D5=(C(2),C(q),C(q),A,A); D4=(C(q),C(q),A4,A4)
    f=factorial(n)
    r=[Fr(Nc(n,D5),f),Fr(Ntot(n,D5),f),Fr(Nc(n,D4),f),Fr(Ntot(n,D4),f)]
    print(n,*r,'%.1fs'%(time.time()-t),flush=True)
