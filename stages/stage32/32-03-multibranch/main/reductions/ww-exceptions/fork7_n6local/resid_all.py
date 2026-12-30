# For ALL k-vectors (k_b in {0,1,2} on the 6 points of P^1(F5), sum 10) and ALL gamma in F25\F5:
# is sum_{b in F5} k_b/(gamma-b) = 0 possible?  (k_inf excluded from the sum)
import itertools
p=5
def add(x,y): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
def sub(x,y): return ((x[0]-y[0])%p,(x[1]-y[1])%p)
def mulf(x,y): return ((x[0]*y[0]+2*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def inv(x):
    n=(x[0]*x[0]-2*x[1]*x[1])%p; ni=pow(n,-1,p)
    return (x[0]*ni%p,(-x[1])*ni%p)
gam=[(a,b) for a in range(p) for b in range(1,p)]
hits=[]
for k in itertools.product(range(3),repeat=6):   # k[0..4] for b=0..4, k[5] for inf
    if sum(k)!=10: continue
    for g in gam:
        S=(0,0)
        for b in range(p):
            if k[b]: S=add(S,mulf((k[b],0),inv(sub(g,(b,0)))))
        if S==(0,0): hits.append((k,g))
print('k-vectors with sum 10:',sum(1 for k in itertools.product(range(3),repeat=6) if sum(k)==10))
print('hits (k,gamma):',len(hits)); print(hits[:20])
