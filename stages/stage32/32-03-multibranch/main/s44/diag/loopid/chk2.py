import subprocess,sys
from collections import defaultdict
lo,hi,SM=sys.argv[1],sys.argv[2],int(sys.argv[3]); r=list(map(int,sys.argv[4:])); K=len(r)
def cnt(fn,rs,q=None):
    if any(v<=0 for v in rs): return defaultdict(int)
    a=['./ccountw',fn,str(len(rs)),str(SM)]+list(map(str,rs))+([str(q)] if q is not None else [])
    o=subprocess.run(a,capture_output=True,text=True).stdout.split()
    C=defaultdict(int)
    for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
    return C
Lh=cnt(hi+'_loopw.txt',r)
pred=defaultdict(int)
for i in range(K):
    rm=r[:i]+r[i+1:]; ri=r[i]
    C=cnt(lo+'_all.txt',rm); Da=cnt(lo+'_Da.txt',rm); Db=cnt(lo+'_Db.txt',rm)
    for s in range(SM+1):
        for t in range(SM+1):
            v=0
            if s-ri>=0: v+=(s-ri)*C[(s-ri,t)]-Da[(s-ri,t)]+2*sum(C[(s-ri-2*y,t)] for y in range(1,SM))
            if t-ri>=0: v+=(t-ri)*C[(s,t-ri)]-Db[(s,t-ri)]+2*sum(C[(s,t-ri-2*y)] for y in range(1,SM))
            pred[(s,t)]+=v
    for j in range(K-1):
        rj=rm[:]; rj[j]-=ri
        if rj[j]<=0: continue
        Cj=cnt(lo+'_all.txt',rj); Dj=cnt(lo+'_all.txt',rj,q=j)
        for s in range(SM+1):
            for t in range(SM+1): pred[(s,t)]+=rj[j]*Cj[(s,t)]-Dj[(s,t)]
rat=set()
for s in range(SM+1):
  for t in range(SM+1):
    if pred[(s,t)] or Lh[(s,t)]: rat.add(None if pred[(s,t)]==0 else Lh[(s,t)]/pred[(s,t)])
print(r,'ratios',sorted(rat,key=lambda v:(v is None,v))[:6],len(rat))
