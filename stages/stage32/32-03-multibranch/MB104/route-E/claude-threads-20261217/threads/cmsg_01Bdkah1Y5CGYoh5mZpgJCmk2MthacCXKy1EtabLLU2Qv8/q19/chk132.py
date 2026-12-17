import sys
N=int(sys.argv[1])
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**0.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
bad=[]
for p in range(7,N+1,8):
    if not sieve[p]: continue
    ok=False; m=1
    while 4*m*m < p/2:
        if sieve[p-4*m*m]: ok=True;break
        m+=1
    if not ok:
        m=1
        while 8*m*m < p/2:
            if sieve[p-8*m*m]: ok=True;break
            m+=1
    if not ok: bad.append(p)
print(len(bad), bad[:30])
