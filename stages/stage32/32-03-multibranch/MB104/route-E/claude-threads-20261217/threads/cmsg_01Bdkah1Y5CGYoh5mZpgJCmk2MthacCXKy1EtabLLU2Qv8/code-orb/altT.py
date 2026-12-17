import sys
from tab import cnt
from symcount import typ
def T_(d,parts): return tuple(sorted(list(parts)+[1]*(d-sum(parts)),reverse=True))
for d in map(int,sys.argv[1:]):
    m=(d-1)//2; j=(m-1)//2; Tt=T_(d,[4]*j+[2]); o=typ(d,m)
    res={}
    res['8']=cnt(d,(o,T_(d,[8]+[4]*(j-2)+[2]),Tt)) if j>=2 else 0
    res['6']=cnt(d,(o,T_(d,[6]+[4]*(j-1)),Tt)) if j>=1 else 0
    res['5']=cnt(d,(o,T_(d,[5]+[4]*(j-1)+[2]),Tt)) if j>=1 else 0
    res['43']=cnt(d,(o,T_(d,[4]*j+[3]),Tt))
    print(d,res,flush=True)
