import sys
from tab import cnt,one2
from math import comb
def T(p,parts): return tuple(sorted(list(parts)+[1]*(p-sum(parts)),reverse=True))
for p in map(int,sys.argv[1:]):
    m=(p-1)//2;o=one2(p)
    h1=cnt(p,(o,o,o,o))
    h3=cnt(p,(o,o,o,T(p,[3]+[2]*(m-2))))
    h4=cnt(p,(o,o,o,T(p,[4]+[2]*(m-3)))) if m>=3 else 0
    adj=m*comb(p+1,3)
    rest=adj-(m*h1+3*h3+2*h4)
    print(p,"H(o^4)",h1,"H(o^3,3)",h3,"H(o^3,4)",h4,"adj",adj,"case ii",rest,flush=True)
