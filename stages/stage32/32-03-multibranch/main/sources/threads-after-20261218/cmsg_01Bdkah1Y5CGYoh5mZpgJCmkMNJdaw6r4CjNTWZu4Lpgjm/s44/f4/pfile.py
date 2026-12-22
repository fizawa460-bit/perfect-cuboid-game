import sys
from diag import dcheck
fn=sys.argv[1];S=int(sys.argv[2])
M={}
for l in open(fn):
    if l.strip(): s,t,v=map(int,l.split()); M[(s,t)]=v
f,w=dcheck(M,S); g=lambda s,t:M.get((s,t),0)
best=9;arg=None;nneg=0
for ww in range(-(S-2),S-1,2):
    s,t=(max(0,ww),max(0,-ww));P=0;pos=0
    while s<=S-3 and t<=S-3:
        d=g(s+1,t+1)-g(s,t);P+=d;pos+=max(d,0);nneg+=d<0
        if pos and P/pos<best: best=P/pos;arg=(ww,s,t)
        s+=2;t+=2
print(fn,'fails',len(f),f[:3],'negH',nneg,'min prefix/pos',round(best,3),arg)
