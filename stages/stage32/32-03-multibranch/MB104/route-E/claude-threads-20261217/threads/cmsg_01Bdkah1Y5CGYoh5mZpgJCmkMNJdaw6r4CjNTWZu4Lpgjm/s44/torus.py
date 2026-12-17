import sys
from fastN import P,chi,csize,splits_by_size,typ,ttyp,H
from functools import lru_cache
from fractions import Fraction as Fr
from math import factorial,comb
from itertools import product
@lru_cache(None)
def Ndis1(n,mus):  # torus: #{(al,be,g_i)}
    if n==0: return 1
    s=Fr(0)
    for lam in P(n):
        d=chi(lam,(1,)*n);pr=Fr(1)
        for mu in mus: pr*=Fr(csize(n,mu)*chi(lam,mu),d)
        s+=pr
    r=s*factorial(n);assert r.denominator==1;return int(r)
@lru_cache(None)
def Ncon1(n,mus):
    t=Ndis1(n,mus);sb=[splits_by_size(mu) for mu in mus]
    for a in range(1,n):
        lists=[s.get(a,[]) for s in sb]
        if any(not l for l in lists): continue
        for combo in product(*lists):
            A=tuple(x[0] for x in combo);B=tuple(x[1] for x in combo)
            t-=comb(n-1,a-1)*Ncon1(a,A)*Ndis1(n-a,B)
    return t
def H1(n,mus):
    mus=tuple(sorted(mus));v=Ncon1(n,mus);assert v%factorial(n)==0;return v//factorial(n)
def Tf(p,f): return typ(p,(p-f)//2)
def roots(p,e):
    # cycle types Y with Y^2 of type T_e: cycles of length 4 -> two 2-cycles; length 2 -> two fixed; length1 -> fixed; length 4k? only 1,2,4
    out=[]
    for n4 in range(0,e//2+1):
        if 2*n4!=e: continue
        for n2 in range(0,(p-4*n4)//2+1):
            n1=p-4*n4-2*n2
            out.append(tuple([4]*n4+[2]*n2+[1]*n1))
    return out
p=int(sys.argv[1]);e=int(sys.argv[2]);m=(p-1)//2;od=m-e
Te=typ(p,e)
D=H1(p,(Te,Te)); Ftc=H1(p,(Te,))
# iota_c fixed: quotient (T(f0..f3), Te), sum f = 2e+4
Fic=0;sadj=None
fs=range(1,p+1,2)
for f in product(fs,repeat=4):
    if sum(f)!=2*e+4: continue
    v=H(p,tuple(Tf(p,x) for x in f)+(Te,));Fic+=v
# iota fixed: quotient (T(f0),T(f3),Y1,Y2)
Fi=0
for f0 in fs:
    for f3 in fs:
        for Y1 in roots(p,e):
            for Y2 in roots(p,e):
                v=H(p,(Tf(p,f0),Tf(p,f3),Y1,Y2));Fi+=v
o=typ(p,m)
print('p',p,'e',e,'D',D,'Ftc',Ftc,'Fix(iota_c)',Fic,'Fix(iota)',Fi,'sum mod4',(D+Fic+Fi+Ftc)%4)
print(' s_adj',H(p,(o,o,o,typ(p,od),Te)),' s_alt',H(p,(o,typ(p,od),ttyp(p,e),ttyp(p,e))))
