import math
N=2_300_000
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**0.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(range(i*i,N+1,i)))
prev=[0]*(N+1); last=0
for n in range(N+1):
    prev[n]=last
    if sieve[n]: last=n
exc=[]; bad=[]
for n in range(4,N+1):
    if sieve[n]: continue
    p=prev[n]; r=n-p
    # window check
    if not (p>=2*n/3): bad.append(('window',n,p))
    if not (p>15*r):   # rows 3/4 strict p>15r ; rows 2,5,6 p>15r-1
        if n<=126: exc.append(n)
        else: bad.append(('gap',n,p,r))
print('exceptions n<=126 (p<=15r):',len(exc),exc)
print('bad above 126 or window fails:',bad[:20],len(bad))
# also rows 2,5,6 threshold p>15r-1 vs rows34 p>15r: list where they differ
d=[n for n in range(4,127) if not sieve[n] and (prev[n]>15*(n-prev[n])-1)!=(prev[n]>15*(n-prev[n]))]
print('differ:',d)
