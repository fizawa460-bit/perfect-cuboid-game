import subprocess,itertools,sys
from collections import defaultdict
SK,K,RM,SM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
for r in itertools.combinations_with_replacement(range(1,RM+1),K):
    o=subprocess.run(['./ccountr',SK,str(K),str(SM)]+list(map(str,r)),capture_output=True,text=True).stdout.split()
    C=defaultdict(int)
    for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
    par=sum(r)%2
    for s in range(SM+1):
        for t in range(SM+1):
            if (s+t)%2!=par or (s%2==1 and t%2==1): continue
            P=sum((-1)**j*C[(s-j,t-j)] for j in range(min(s,t)+1))
            if P<0: print(r,(s,t),P)
