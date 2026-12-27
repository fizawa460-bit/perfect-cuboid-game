# generalized claim: other faces' sums r_i arbitrary integers (not only even). P(s,t)=sum_j (-1)^j C(s-j,t-j).
import subprocess,itertools,sys
from collections import defaultdict
SK,K,RM,SM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
stat=defaultdict(lambda:[0,0,0])
for r in itertools.combinations_with_replacement(range(1,RM+1),K):
    o=subprocess.run(['./ccountr',SK,str(K),str(SM)]+list(map(str,r)),capture_output=True,text=True).stdout.split()
    C=defaultdict(int)
    for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
    par=sum(r)%2
    for s in range(SM+1):
        for t in range(SM+1):
            if (s+t)%2!=par: continue
            P=sum((-1)**j*C[(s-j,t-j)] for j in range(min(s,t)+1))
            key=('sum r '+('odd' if par else 'even'), 's odd' if s%2 else 's even', 't odd' if t%2 else 't even')
            st=stat[key]; st[0]+=1; st[1]+=P<0; st[2]+=P==0
for k,v in sorted(stat.items()): print(k,'points',v[0],'negative',v[1],'zero',v[2])
