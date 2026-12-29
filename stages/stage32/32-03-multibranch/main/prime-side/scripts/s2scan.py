import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from s2exact import run
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for p in range(lo,hi+1):
    if not isprime(p): continue
    r=[x for x in run(p) if x[1] not in ((0,0,(p-1)//2,(p-1)//2,(p-1)//2,(p-1)//2),)]
    neg=[x for x in r if x[4]<=0]
    mn=min(r,key=lambda x:x[0]) if r else None
    print(p,'S2 layers',len(r),'nonpositive',len(neg),'min',(round(float(mn[0]),2),mn[1],mn[2],mn[3]) if mn else None,flush=True)
