import sys
from anti import grid
S=int(sys.argv[1]);c=list(map(int,sys.argv[2:]))
M=grid('sk4.txt',S,c); g=lambda s,t:M.get((s,t),0)
for w in range(-12,1,1):
    s,t=(max(0,w),max(0,-w))
    if (s+t)%2: continue
    P=0;mx=0;minr=9
    while s<=S-3 and t<=S-3:
        d=g(s+1,t+1)-g(s,t);P+=d;mx=max(mx,P)
        if mx: minr=min(minr,P/mx)
        s+=2;t+=2
    print(w,'min prefix / max earlier prefix',round(minr,3))
