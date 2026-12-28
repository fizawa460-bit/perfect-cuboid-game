# r_i = 2: C_f = loop part (4t*term_i) + digon part. Check P of each part at points with s or t odd.
import subprocess,itertools,sys
from collections import defaultdict
lo,hi,K,RM,SM,T=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
def cnt(fn,rs,q=None):
    if any(v<=0 for v in rs): return defaultdict(int)
    a=['./ccountw',fn,str(len(rs)),str(SM)]+list(map(str,rs))+([str(q)] if q is not None else [])
    o=subprocess.run(a,capture_output=True,text=True).stdout.split()
    C=defaultdict(int)
    for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
    return C
def term(rm,ri):
    C=cnt(lo+'_all.txt',rm); Da=cnt(lo+'_Da.txt',rm); Db=cnt(lo+'_Db.txt',rm); pred=defaultdict(int)
    for s in range(SM+1):
        for t in range(SM+1):
            v=0
            if s-ri>=0: v+=(s-ri)*C[(s-ri,t)]-Da[(s-ri,t)]+2*sum(C[(s-ri-2*y,t)] for y in range(1,SM))
            if t-ri>=0: v+=(t-ri)*C[(s,t-ri)]-Db[(s,t-ri)]+2*sum(C[(s,t-ri-2*y)] for y in range(1,SM))
            pred[(s,t)]+=v
    for j in range(len(rm)):
        rj=list(rm); rj[j]-=ri
        if rj[j]<=0: continue
        Cj=cnt(lo+'_all.txt',rj); Dj=cnt(lo+'_all.txt',rj,q=j)
        for s in range(SM+1):
            for t in range(SM+1): pred[(s,t)]+=rj[j]*Cj[(s,t)]-Dj[(s,t)]
    return pred
stat=defaultdict(lambda:[0,0]); ex=defaultdict(list)
for rest in itertools.combinations_with_replacement(range(2,RM+1),K-1):
    r=[2]+list(rest); Cf=cnt(hi+'_all.txt',r); n2=r.count(2)
    Lp=term(list(rest),2)
    # Cf counts structures where the face with value 2 (index 0) is a loop or a digon; only index 0 removed, so loop part = 4t*term (for index 0)
    Dg={k:Cf[k]-T*Lp[k] for k in set(Cf)|set(Lp)}
    par=sum(r)%2
    for name,F in [('loop',lambda k:T*Lp.get(k,0)),('digon',lambda k:Dg.get(k,0)),('total',lambda k:Cf.get(k,0))]:
        for s in range(SM+1):
            for t in range(SM+1):
                if (s+t)%2!=par or (s%2==0 and t%2==0): continue
                P=sum((-1)**j*F((s-j,t-j)) for j in range(min(s,t)+1))
                kk=(name,'odd-odd' if s%2 and t%2 else 'mixed'); stat[kk][0]+=1; stat[kk][1]+=P<0
                if P<0 and len(ex[kk])<3: ex[kk].append((r,s,t,P))
    mn=min(Dg.values()); 
    if mn<0: print('negative digon count?!',r,mn)
for k in sorted(stat): print(k,stat[k],ex[k])
