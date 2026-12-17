import sys
sys.path.insert(0,'/home/user/scripts')
from np import parse, val, sqrtm1, vq
from fractions import Fraction as F
import math
P=parse(sys.argv[1]); n=max(P); c0=P[0]
a,b=c0
# complex: log|c0| = sum log|roots| (monic)
lc=None
# exact: log of |a+bi|^2 rational
q=a*a+b*b
ln=lambda x: math.log(x.numerator)-math.log(x.denominator)
print(sys.argv[1].split('/')[-1],'deg',n,'sum log|root| =',round(ln(q)/2,3),'per leg',round(ln(q)/2/n,3))
for l in [2,3,5,7]:
    if l%4==1:
        e=sqrtm1(l,4000); e2=((-e[0])%(l**4000),4000)
        print(' l',l,'sum v (two primes)',val(c0,l,e),val(c0,l,e2))
    else: print(' l',l,'sum v',val(c0,l))
