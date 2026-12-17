import sys
from tab import cnt,one2
from math import comb
def T(p,parts): return tuple(sorted(list(parts)+[1]*(p-sum(parts)),reverse=True))
for p in map(int,sys.argv[1:]):
    m=(p-1)//2;j=(m-1)//2
    Tr=T(p,[4]*j+[2])
    a3=cnt(p,(T(p,[3]+[2]*(m-1)),Tr,Tr))
    a4=cnt(p,(T(p,[4]+[2]*(m-2)),Tr,Tr))
    print(p,"H(3,T,T)",a3,"H(4,T,T)",a4,"target",comb(p+1,3),flush=True)
