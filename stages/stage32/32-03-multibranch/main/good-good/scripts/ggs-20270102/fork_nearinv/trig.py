# Compact case: axis of b through P, direction cosines cos(a_i) w.r.t. the three V4 axes,
# a_i = pi*f_i with f_i rational in (0,1/2) (so sigma_i b has finite order; f=1/2 means b's axis is perpendicular
# to L_i -> elementary; f=0 means b = sigma_i). Find all solutions of sum cos^2(pi f_i) = 1.
import math, sys
from fractions import Fraction
from bisect import bisect_left
K=int(sys.argv[1])
vals={}
for k in range(2,K+1):
    for j in range(1,k):
        f=Fraction(j,k)
        if 0<f<Fraction(1,2): vals[f]=math.cos(math.pi*f)**2
fr=sorted(vals,key=lambda x:vals[x]); vv=[vals[x] for x in fr]
sols=set()
for ia,a in enumerate(fr):
    for ib in range(ia,len(fr)):
        b=fr[ib]; r=1-vv[ia]-vv[ib]
        if r<=0: break
        i=bisect_left(vv,r-1e-11)
        while i<len(vv) and vv[i]<r+1e-11:
            sols.add(tuple(sorted((a,b,fr[i])))); i+=1
print("K",K,"solutions",len(sols))
for s in sorted(sols): print([str(x) for x in s],[round(vals[x],6) for x in s])
