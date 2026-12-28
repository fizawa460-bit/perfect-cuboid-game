# corner-marked counts M_x = r_x*C - D_x (sum over configs of sum over edge sides on face x of (L-1)); P at points with s or t odd
import subprocess,itertools,sys
from collections import defaultdict
pre,K,RM,SM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
def cnt(fn,rs,q=None):
    a=['./ccountw',fn,str(len(rs)),str(SM)]+list(map(str,rs))+([str(q)] if q is not None else [])
    o=subprocess.run(a,capture_output=True,text=True).stdout.split()
    C=defaultdict(int)
    for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
    return C
stat=defaultdict(lambda:[0,0]); ex=defaultdict(list)
for r in itertools.combinations_with_replacement(range(1,RM+1),K):
    C=cnt(pre+'_all.txt',r); Da=cnt(pre+'_Da.txt',r); D0=cnt(pre+'_all.txt',r,q=0); DL=cnt(pre+'_all.txt',r,q=K-1)
    M={'a':lambda s,t: s*C[(s,t)]-Da[(s,t)], 'j(smallest r)':lambda s,t: r[0]*C[(s,t)]-D0[(s,t)], 'j(largest r)':lambda s,t: r[-1]*C[(s,t)]-DL[(s,t)]}
    par=sum(r)%2
    for name,f in M.items():
        for s in range(SM+1):
            for t in range(SM+1):
                if (s+t)%2!=par or (s%2==0 and t%2==0): continue
                P=sum((-1)**j*f(s-j,t-j) for j in range(min(s,t)+1))
                k=(name,'odd-odd' if s%2 and t%2 else 'mixed'); stat[k][0]+=1; stat[k][1]+=P<0
                if P<0 and len(ex[k])<3: ex[k].append((r,s,t,P))
for k in sorted(stat): print(k,stat[k],ex[k])
