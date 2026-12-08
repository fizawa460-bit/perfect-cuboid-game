import sys,pickle,numpy as np
sys.path.insert(0,'/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/e47/near13')
import build2
n=int(sys.argv[1]); m=(n-1)//2
K=build2.full(n)
out=[]
for p,q,fib in K:
    if len(fib[0][0])!=1 or len(fib[1][0])!=1: continue
    al=fib[0][0][0]; be=fib[1][0][0]
    if al is None or be is None: continue  # skip infinity cases (covered by other images)
    P=np.polynomial.Polynomial(p); Q=np.polynomial.Polynomial(q)
    M=lambda t:(be*t+al)/(t+1)
    f=lambda t:P(M(t))/Q(M(t))
    Minv=lambda x:(x-al)/(be-x)
    zN=[Minv(z) for z in fib[0][1]]; zD=[Minv(z) for z in fib[1][1]]
    if any(z is None for z in fib[0][1]+fib[1][1]): continue
    t0=0.37+0.21j
    kap=f(t0)/(t0*np.prod([(t0-z)**2 for z in zN])/np.prod([(t0-z)**2 for z in zD]))
    N=np.poly([z*kap for z in zN]); D=np.poly([z*kap for z in zD])   # monic, descending
    # pattern: double roots over mu4 (y=2..5)
    dbl={y:[ (Minv(z)*kap) for z in fib[y][1]] for y in range(2,6)}
    if any(None in fib[y][1] for y in range(2,6)): continue
    out.append((N[1:][::-1],D[1:][::-1],dbl))
print(len(out))
pickle.dump(out,open(f'canon{n}.pkl','wb'))
from collections import Counter
print(Counter(tuple(len(o[2][y]) for y in range(2,6)) for o in out))
