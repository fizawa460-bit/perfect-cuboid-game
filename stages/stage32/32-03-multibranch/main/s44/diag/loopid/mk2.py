import subprocess,itertools,sys
from collections import defaultdict
fn,K,RM,SM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
stat=defaultdict(lambda:[0,0]); ex=[]
for r in itertools.combinations_with_replacement(range(1,RM+1),K):
    o=subprocess.run(['./ccountw',fn,str(K),str(SM)]+list(map(str,r)),capture_output=True,text=True).stdout.split()
    C=defaultdict(int)
    for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
    par=sum(r)%2
    for s in range(SM+1):
        for t in range(SM+1):
            if (s+t)%2!=par or (s%2==0 and t%2==0): continue
            P=sum((-1)**j*C[(s-j,t-j)] for j in range(min(s,t)+1))
            k='odd-odd' if s%2 and t%2 else 'mixed'; stat[k][0]+=1; stat[k][1]+=P<0
            if P<0 and len(ex)<4: ex.append((r,s,t,P))
print(fn,dict(stat),ex)
