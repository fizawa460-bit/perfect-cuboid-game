# independent check of the rational-angle classification: a_i in (1/420)Z cap [0,1/2], sum cos(2 pi a_i) = -1
import math
N=420; c=[math.cos(2*math.pi*k/N) for k in range(N//2+1)]
sols=[]
for a in range(N//2+1):
    for b in range(a,N//2+1):
        r=-1-c[a]-c[b]
        if r<-1-1e-12 or r>1+1e-12: continue
        # c is decreasing on [0,210]; find k with c[k] close to r
        lo,hi=b,N//2
        if c[lo]<r-1e-12: continue
        while hi-lo>1:
            mid=(lo+hi)//2
            if c[mid]>=r: lo=mid
            else: hi=mid
        for k in (lo,hi):
            if k>=b and abs(c[a]+c[b]+c[k]+1)<1e-11: sols.append((a,b,k))
sols=sorted(set(sols))
deg=[s for s in sols if N//2 in s and (s[0]+s[1]==N//2 or s[0]+s[2]==N//2 or s[1]+s[2]==N//2)]
non=[s for s in sols if s not in deg]
print('solutions',len(sols),'degenerate family',len(deg),'others',[tuple(f'{x}/{N}' for x in s) for s in non])
