# group 4-face structures by the structure with faces a,b merged (a,b -> A); check grouped P at odd points
import subprocess,sys
from collections import defaultdict
SK,N,CM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
L=[l.split() for l in open(SK)]
def mkey(es): return tuple(sorted(''.join(sorted(e.replace('a','A').replace('b','A'))) for e in es))
keys=[mkey(l[1:]) for l in L]; print('structures',len(L),'merged groups',len(set(keys)))
bad=defaultdict(int); badex={}
for c1 in range(1,CM+1):
  for c2 in range(c1,CM+1):
    o=subprocess.run(['./latc2',SK,str(N),str(c1),str(c2)],capture_output=True,text=True).stdout
    C=defaultdict(int)
    for l in o.split('\n'):
        if l: g,a,b,v=map(int,l.split()); C[(keys[g],a,b)]+=v
    for k in set(keys):
      for s in range(1,N,2):
        for t in range(1,N,2):
            P=sum((-1)**j*C[(k,s-j,t-j)] for j in range(min(s,t)+1))
            if P<0: bad[k]+=1; badex.setdefault(k,(c1,c2,s,t,P))
print('groups with a negative odd point:',len(bad))
for k in bad: print(k,bad[k],badex[k])
