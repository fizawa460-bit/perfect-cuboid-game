import sys
from tab import cnt
from symcount import typ
def T_(d,parts): return tuple(sorted(list(parts)+[1]*(d-sum(parts)),reverse=True))
for d in map(int,sys.argv[1:]):
    m=(d-1)//2; o=typ(d,m); R2=typ(d,m-2)
    res={}
    res['44']=cnt(d,(o,o,R2,T_(d,[4,4]+[2]*(m-4)))) if m>=4 else 0
    res['43']=cnt(d,(o,o,R2,T_(d,[4,3]+[2]*(m-3)))) if m>=3 else 0
    res['6']=cnt(d,(o,o,R2,T_(d,[6]+[2]*(m-3)))) if m>=3 else 0
    res['5']=cnt(d,(o,o,R2,T_(d,[5]+[2]*(m-2))))
    print(d,res,flush=True)
