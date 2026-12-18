import sys,itertools
from anti import grid
def dcheck(M,S):
    g=lambda s,t:M.get((s,t),0)
    worst=0.0; fails=[]
    for w in range(-(S-2),S-1,2):
        s,t=(max(0,w),max(0,-w)); P=0; neg=0; pos=0
        while s<=S-3 and t<=S-3:
            d=g(s+1,t+1)-g(s,t); P+=d
            if d<0: neg+=-d
            else: pos+=d
            if P<0: fails.append((s,t,P))
            s+=2;t+=2
        if neg: worst=max(worst,neg/pos)
    return fails,worst
if __name__=='__main__':
    sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4])
    n=0;nf=0;W=0
    for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
        f,w=dcheck(grid(sk,S,c),S); n+=1; W=max(W,w)
        if f: nf+=1; print('FAIL',c,f[:3],flush=True)
    print('rests',n,'fails',nf,'worst neg/pos',round(W,3),flush=True)
