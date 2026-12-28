# Check: for every composite n with 4 <= n <= N, there is a prime p with 2n/3 <= p <= n-1,
# and then automatically n < 2p (so the p-part of |S_d| is p for d in {n-1, n}).
# For n >= 38 this follows from Nagura (1952): for x >= 25 there is a prime in (x, 6x/5); take x = 2n/3, 6x/5 = 4n/5 < n-1.
import sys
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
sieve = bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**0.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
bad=[]; worst=None
for n in range(4,N+1):
    if sieve[n]: continue
    lo=-(-2*n//3)
    ps=[p for p in range(lo,n) if sieve[p]] if n<200 else None
    # largest prime <= n-1, check >= 2n/3
    p=n-1
    while not sieve[p]: p-=1
    if 3*p<2*n: bad.append(n)
    if n<=40: print(n,"largest prime p<=n-1:",p,"ok" if 3*p>=2*n else "FAIL","n<2p:",n<2*p, "mixed bound 6(n-p)+1 < 2n+1:", 6*(n-p)+1<2*n+1)
    if 6*(n-p)+1 >= 2*n+1: bad.append(("mixed",n,p))
print("N =",N,"failures:",bad[:20],len(bad))
