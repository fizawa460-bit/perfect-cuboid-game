import sys,subprocess
sk=sys.argv[1];S=int(sys.argv[2]);r=sys.argv[3:]
out=subprocess.run(['./latc',sk,str(S)]+r,capture_output=True,text=True).stdout
M={}
for l in out.split('\n'):
    if l: s,t,v=map(int,l.split()); M[(s,t)]=v
g=lambda s,t:M.get((s,t),0)
# prefix sums
import itertools
viol=0;worst=0;neg=[]
for s in range(0,S-1,2):
    for t in range(0,S-1,2):
        d=g(s+1,t+1)-g(s,t)
        if d<0: neg.append((s,t,d))
for La in range(1,S//2+1):
    for Lb in range(1,S//2+1):
        A=sum(g(s,t) for s in range(0,2*La-1,2) for t in range(0,2*Lb-1,2))
        D=sum(g(s,t) for s in range(1,2*La,2) for t in range(1,2*Lb,2))
        if D<A: viol+=1; print('VIOL',La,Lb,A,D)
        if D: worst=max(worst,A/D)
print(r,'neg',len(neg),neg[:8],'viol',viol,'worst',round(worst,3))
