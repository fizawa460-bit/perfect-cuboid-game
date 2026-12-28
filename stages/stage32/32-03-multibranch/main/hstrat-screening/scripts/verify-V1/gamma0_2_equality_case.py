# search: transitive x (fpf involution), y, z=(xy)^-1 on m points with y,z single m-cycles (e2=0, e3=0, e_inf=2)
from itertools import permutations
def cyc(p):
    n=len(p); seen=[0]*n; c=0
    for i in range(n):
        if not seen[i]:
            c+=1; j=i
            while not seen[j]: seen[j]=1; j=p[j]
    return c
for m in (4,8):
    x=[i^1 for i in range(m)]  # (01)(23)...
    found=None
    for y in permutations(range(m)):
        if cyc(y)!=1: continue
        xy=[y[x[i]] for i in range(m)]   # apply x then y
        if cyc(xy)==1: found=y; break
    if found:
        g=1+ (3*m)/12 - 0 - 0 - 2/2
        print("m=%d example y=%s: mu=%d g=%s half-B-fiber=mu/12=%s"%(m,found,3*m,g,3*m/12))
