import sys,itertools,time
from anti import grid,check
sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4])
n=0;nf=0;W=0
for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
    f,w=check(grid(sk,S,c),S); n+=1; W=max(W,w)
    if f: nf+=1; print('FAIL',c,f[:3],flush=True)
print('rests',n,'fails',nf,'worst',round(W,3),flush=True)
