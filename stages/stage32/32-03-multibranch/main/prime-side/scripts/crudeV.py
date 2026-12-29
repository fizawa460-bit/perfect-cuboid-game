import sys; sys.path.insert(0,'/home/user/ps')
from hur import chi, allparts, csize
from math import factorial, comb, log
from fractions import Fraction
import collections
def F(x):
    c=collections.Counter(x); a=1
    for _,k in c.items(): a*=factorial(k)
    return Fraction(factorial(len(x)-1),a)
def tot(p,classes):
    cs=[tuple(sorted(x,reverse=True)) for x in classes]
    S=Fraction(0)
    for lam in allparts(p):
        d=chi(lam,(1,)*p)
        pr=1
        for c in cs: pr*=chi(lam,c)
        if pr: S+=Fraction(pr,d**(len(cs)-2))
    sz=1
    for c in cs: sz*=csize(c)
    return sz*S/factorial(p)**2   # = #tuples/p!
for p in [int(a) for a in sys.argv[1:]]:
    m=(p-1)//2; full=[2]*m+[1]
    for c in range(1,m):
        x=m-c; y=2*c-m
        if y<0: continue
        X=[4]*x+[2]*y+[1]; Y=[2]*c+[1]*(p-2*c)
        A0=X  # C2v-quotient fibre of a: (4^{a/2},2^{(p-1-2a)/2},1) with a = p-1-2c
        a=p-1-2*c
        A0=[4]*(a//2)+[2]*((p-1-2*a)//2)+[1]
        if A0!=X: print('mismatch',A0,X)
        T=tot(p,[full,full,X,Y])
        L=p*F(Y)**2*F(A0)**2
        print(p,'c',c,'crude n_tot',float(T),'LHS pF_c^2F(A0)^2',float(L),'log(L/T)',round(log(L/T),2),flush=True)
