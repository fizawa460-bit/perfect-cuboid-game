# Composite n with p = largest prime < n, r = n - p.
# rows 3/4 corrected (hole 2: h points only in W of dirty directions; u, w in at most 2 bad directions):
#   extra >= 2(p+r) - 2 - 10r - (p-1) = p - 8r - 1, budget extra <= T - 1 <= 7r - 1  ->  need p > 15r
# rows 2/5/6 (audit B.2): p - 8r - 1 > 7r - 2 -> p > 15r - 1
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 2200000
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
last=0; f34=[]; f256=[]
for n in range(2,N+1):
    if sieve[n]: last=n; continue
    p=last; r=n-p
    if not (p>15*r): f34.append(n)
    if not (p-8*r-1>7*r-2): f256.append(n)
print("rows 3,4 (corrected, p>15r): failing composite n <= %d: count %d, max %d"%(N,len(f34),max(f34)))
print("   ",f34)
print("rows 2,5,6 (check, p>15r-1): count %d, max %d"%(len(f256),max(f256)))
