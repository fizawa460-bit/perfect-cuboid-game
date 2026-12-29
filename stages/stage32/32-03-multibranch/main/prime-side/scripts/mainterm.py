import sys; sys.path.insert(0,'/home/user/ps')
from hur import chi, allparts, csize
from math import factorial, log
from fractions import Fraction
for p in [int(a) for a in sys.argv[1:]]:
    m=(p-1)//2; full=tuple([2]*m+[1])
    for c in (m//2+1, m-1):
        x=m-c; y=2*c-m
        X=tuple(sorted([4]*x+[2]*y+[1],reverse=True)); Y=tuple(sorted([2]*c+[1]*(p-2*c),reverse=True))
        cs=[full,full,X,Y]
        sz=1
        for q in cs: sz*=csize(q)
        main=Fraction(sz,factorial(p)**2)   # trivial character only, divided by p!
        S=Fraction(0); top=[]
        for lam in allparts(p):
            d=chi(lam,(1,)*p); pr=1
            for q in cs: pr*=chi(lam,q)
            if pr:
                t=Fraction(pr,d**2); S+=t; top.append((abs(float(t)),lam))
        top.sort(reverse=True)
        print(p,'c',c,'n_tot/main',float(S),'largest terms',[(round(a,3),l[:4]) for a,l in top[:3]],flush=True)
