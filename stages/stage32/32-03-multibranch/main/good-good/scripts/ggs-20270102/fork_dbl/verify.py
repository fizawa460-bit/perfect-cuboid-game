# rigorous version: mod-p gcd degree + exact integer check that the found cyclotomic product divides every condition
import sys, itertools, numpy as np
from polymod import PF, primes_below, cyclo_int, strip_cyclo, phi
from exactZ import ZR, exact_div
import cover
from run_m3_lib import conds_m3, conds_m2
m=int(sys.argv[1]); lo=int(sys.argv[2]) if len(sys.argv)>2 else 0; hi=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
p=primes_below(1<<26,1)[0]
Fp=PF(p); Zr=ZR()
from run_m3_lib import conds_m1
gen={1:conds_m1,2:conds_m2,3:conds_m3}[m]
bad=[];ok=0;maxdeg=0
cases_p=list(gen(Fp,m)); cases_z=gen(Zr,m)
for idx,((lab,cp),(lab2,cz)) in enumerate(zip(cases_p,cases_z)):
    if idx<lo: continue
    if idx>=hi: break
    assert lab==lab2
    g=cover.gcdall(Fp,sorted(cp,key=len))
    r,cy=strip_cyclo(Fp,g)
    if len(r)>1: bad.append((lab,'noncyclo mod p',len(r)-1)); continue
    # leading coeff of some exact condition not divisible by p
    if not any(len(c) and int(c[-1])%p!=0 and len(c)==len(cp[i]) for i,c in enumerate(cz)):
        bad.append((lab,'lc issue')); continue
    maxdeg=max(maxdeg,len(g)-1)
    # exact divisibility of each condition by prod of found factors (with multiplicity)
    good=True
    for c in cz:
        cur=list(c)
        for n in cy:
            b=[0,1] if n==0 else cyclo_int(n)
            q,z=exact_div(cur,b)
            if not z: good=False;break
            cur=q
        if not good: break
    if good: ok+=1
    else: bad.append((lab,'exact division failed',cy))
print('m',m,'range',lo,hi,'verified',ok,'bad',len(bad),'max gcd degree mod p',maxdeg)
for b in bad[:20]: print(' ',b)
