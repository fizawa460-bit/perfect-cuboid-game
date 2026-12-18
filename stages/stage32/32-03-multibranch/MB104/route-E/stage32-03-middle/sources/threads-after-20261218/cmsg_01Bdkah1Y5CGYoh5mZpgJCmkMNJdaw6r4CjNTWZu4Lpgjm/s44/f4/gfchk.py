from anti import grid
S=24
M=grid('sk3.txt',S,(2,5)); g=lambda s,t:M.get((s,t),0)
# series ops on dict up to S
def mul_geo(F,sign):  # F/(1-sign*xy)
    R={}
    for s in range(S+1):
        for t in range(S+1):
            v=F.get((s,t),0)+(sign*R.get((s-1,t-1),0) if s>0 and t>0 else 0)
            if v: R[(s,t)]=v
    return R
Cneg={k:(v if k[0]%2==0 else -v) for k,v in M.items()}
A1=mul_geo(M,-1); A2=mul_geo(Cneg,1)
G={k:(A1.get(k,0)-A2.get(k,0))/2 for k in set(A1)|set(A2)}
bad=0
for w in range(-(S-2),S-1,2):
    s,t=max(0,w),max(0,-w);P=0
    while s<=S-1 and t<=S-1:
        P+=g(s+1,t+1)-g(s,t)
        if abs(G.get((s+1,t+1),0)-P)>1e-9: bad+=1
        s+=2;t+=2
print('mismatch',bad, 'even-point G nonzero', sum(1 for k,v in G.items() if k[0]%2==0 and abs(v)>1e-9))
