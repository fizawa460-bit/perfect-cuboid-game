import subprocess,sys,pickle
from collections import defaultdict
SK,N,CM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
L=[l.split() for l in open(SK)]; hasab=[('ab' in l[1:]) for l in L]
rows=[]  # (point, {g: running sum})
for c1 in range(1,CM+1):
  for c2 in range(c1,CM+1):
    o=subprocess.run(['./latc2',SK,str(N),str(c1),str(c2)],capture_output=True,text=True).stdout
    C=defaultdict(int)
    for l in o.split('\n'):
        if l: g,a,b,v=map(int,l.split()); C[(g,a,b)]+=v
    for d in range(-N+2,N-1,2):
        s0,t0=max(d,0),max(-d,0); acc=defaultdict(int); j=0
        while s0+2*j+1<=N and t0+2*j+1<=N:
            p=(s0+2*j,t0+2*j)
            for g in range(len(L)): acc[g]+=C[(g,p[0]+1,p[1]+1)]-C[(g,p[0],p[1])]
            if any(acc[g]<0 for g in range(len(L)) if not hasab[g]): rows.append(((c1,c2,p),dict(acc)))
            j+=1
X=[g for g in range(len(L)) if not hasab[g] and any(r[1][g]<0 for r in rows)]; Y=[g for g in range(len(L)) if g not in X]
print('negative no-ab structures',X,'rows',len(rows)); print('rows nobody can pay', sum(1 for pt,r in rows for x in X if r[x]<0 and not any(r[y]>0 for y in Y)))
lp=['min: '+' + '.join(f'w_{x}_{y}' for x in X for y in Y)+';']
for k,(pt,r) in enumerate(rows):
    for x in X:
        if r[x]<0 and any(r[y]!=0 for y in Y): lp.append(f'c{k}_{x}: '+' + '.join(f'{r[y]} w_{x}_{y}' for y in Y if r[y]!=0)+f' >= {-r[x]};')
for y in Y: lp.append(f'cap_{y}: '+' + '.join(f'w_{x}_{y}' for x in X)+' <= 1;')
open('pair.lp','w').write('\n'.join(lp)+'\n')
o=subprocess.run(['lp_solve','-S3','pair.lp'],capture_output=True,text=True).stdout
print(o[:200])
import re
for a,b in re.findall(r'^(w_\d+_\d+)\s+(\S+)',o,re.M):
    if float(b)>1e-9: x,y=a.split('_')[1:]; print(a,b,'| X:',' '.join(L[int(x)][1:]),'| Y:',' '.join(L[int(y)][1:]))
