import sys,itertools
from anti import grid
sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4])
worst=0;fails=0;n=0
for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
    M=grid(sk,S,c);g=lambda s,t:M.get((s,t),0);n+=1
    for w in range(-(S-2),S-1,2):
        s,t=max(0,w),max(0,-w)
        first=g(s+1,t+1)-g(s,t); neg=0
        while s<=S-3 and t<=S-3:
            d=g(s+1,t+1)-g(s,t)
            if d<0: neg-=d
            s+=2;t+=2
        if neg:
            r=neg/first if first>0 else 99
            worst=max(worst,r)
            if r>1: fails+=1; print('FAIL',c,w,neg,first,flush=True)
print('rests',n,'lines with neg>first',fails,'worst neg/first',round(worst,3))
