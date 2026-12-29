# thresholds of the conservative principle check, worst case over side-degree splits, general r (rows 2,6: mu=2,c=2; rows 3/4: mu=1,c=1)
import itertools
def parts(r,d):  # ways to split r into d nonnegative parts (dirty dirs may hold 0 of a leg)
    return [c for c in itertools.product(range(r+1),repeat=d) if sum(c)==r]
def ok(p,r,d,mu,c):
    T=7*r
    worst=None
    for e in parts(r,d):
        tot=2*(p+r)-2
        cap=sum((p+x)//2+5*(x//2) for x in e)
        val=tot-cap-min(mu,6-d)*((p-1)//2)
        worst=val if worst is None else min(worst,val)
    return worst>T-c
primes=[q for q in range(5,2000) if all(q%t for t in range(2,int(q**.5)+1))]
for row,mu,c in (('row2/5/6',2,2),('row3/4',1,1)):
  for d in (1,2,3):
    out=[]
    for r in range(1,11):
        th=next((p for p in primes if all(ok(q,r,d,mu,c) for q in primes if q>=p and q<p+200)),None)
        out.append('r=%d:%s'%(r,th))
    print(row,'d=%d'%d,' '.join(out))
