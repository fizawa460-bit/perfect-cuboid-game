import sys
from diag import dcheck
from anti import grid
c=tuple(map(int,sys.argv[2:]));S=int(sys.argv[1])
M=grid('sk4.txt',S,c)
f,w=dcheck(M,S); print(c,S,'fails',len(f),f[:3],'worst',round(w,3),flush=True)
g=lambda s,t:M.get((s,t),0)
# per line min prefix ratio
best=9;arg=None
for ww in range(-(S-2),S-1,2):
    s,t=(max(0,ww),max(0,-ww));P=0;pos=0
    while s<=S-3 and t<=S-3:
        d=g(s+1,t+1)-g(s,t);P+=d;pos+=max(d,0)
        if pos and P/pos<best: best=P/pos;arg=(ww,s,t)
        s+=2;t+=2
print('min prefix/pos',round(best,3),arg,flush=True)
