# P = T/(1+xy): P(s,t) = sum_j (-1)^j C(s-j,t-j). Check sign at odd and even points (4 faces, latc2)
import subprocess,sys
from collections import defaultdict
SK,N,CM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
L=[l.split() for l in open(SK)]; hasab=[('ab' in l[1:]) for l in L]
neg={'odd':0,'even':0}; zero={'odd':0,'even':0}; tot={'odd':0,'even':0}; ex=[]
for c1 in range(1,CM+1):
  for c2 in range(c1,CM+1):
    o=subprocess.run(['./latc2',SK,str(N),str(c1),str(c2)],capture_output=True,text=True).stdout
    C=defaultdict(int)
    for l in o.split('\n'):
        if l: g,a,b,v=map(int,l.split()); C[(a,b)]+=v
    for s in range(N):
        for t in range(N):
            if (s-t)%2: continue
            P=sum((-1)**j*C[(s-j,t-j)] for j in range(min(s,t)+1))
            k='odd' if s%2 else 'even'; tot[k]+=1
            if P<0: neg[k]+=1; ex.append((c1,c2,s,t,P)) if len(ex)<6 else None
            if P==0:
                zero[k]+=1
                if k=='odd': print('ZERO odd',c1,c2,s,t)
print('points',tot,'negative',neg,'zero',zero,'examples',ex)
