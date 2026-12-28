import subprocess,sys
from collections import defaultdict
SK,N,CM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
L=[l.split() for l in open(SK)]; hasab=[('ab' in l[1:]) for l in L]
worst=(0,None); nneg=0; nlines=0; npt=0
for c1 in range(1,CM+1):
  for c2 in range(c1,CM+1):
    o=subprocess.run(['./latc2',SK,str(N),str(c1),str(c2)],capture_output=True,text=True).stdout
    C=defaultdict(int); Cab=defaultdict(int)
    for l in o.split('\n'):
        if l:
            g,a,b,v=map(int,l.split())
            if hasab[g]: Cab[(a,b)]+=v
            else: C[(a,b)]+=v
    for d in range(-N+2,N-1,2):
        s0,t0=max(d,0),max(-d,0); acc=0; accab=0; j=0
        while s0+2*j+1<=N and t0+2*j+1<=N:
            p=(s0+2*j,t0+2*j); q=(p[0]+1,p[1]+1)
            acc+=C[q]-C[p]; accab+=Cab[q]-Cab[p]; npt+=1
            if acc+accab<0: nneg+=1; print('TOTNEG',c1,c2,p,acc+accab)
            if acc<0 and accab>0 and -acc/accab>worst[0]: worst=(-acc/accab,(c1,c2,p))
            j+=1
        nlines+=1
print('c pairs up to',CM,'diagonals',nlines,'points',npt,'negative TOTAL running sums',nneg,'max (-R_noab)/R_ab',worst)
