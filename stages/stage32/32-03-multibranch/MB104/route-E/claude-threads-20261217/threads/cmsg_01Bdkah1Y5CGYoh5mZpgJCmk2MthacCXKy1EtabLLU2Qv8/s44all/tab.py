import sys
from symcount import Ncon,typ,s_count
from math import factorial
def cnt(p,mus):
    mus=tuple(sorted(x for x in mus if any(e>1 for e in x)))
    v=Ncon(p,mus);assert v%factorial(p)==0;return v//factorial(p)
def one2(p): m=(p-1)//2; return tuple([2]*m+[1])
if __name__=="__main__":
 for p in map(int,sys.argv[1:]):
     m=(p-1)//2
     for a in range(0,m+1):
         r=m-a
         if a>r: continue
         sadj=cnt(p,(one2(p),one2(p),one2(p),typ(p,r),typ(p,a)))
         sr=s_count(p,a,a,r) if a%2==0 else 0
         sa=s_count(p,r,r,a) if r%2==0 else 0
         print(p,a,r,"adj",sadj,"s_r",sr,"s_a",sa,flush=True)
