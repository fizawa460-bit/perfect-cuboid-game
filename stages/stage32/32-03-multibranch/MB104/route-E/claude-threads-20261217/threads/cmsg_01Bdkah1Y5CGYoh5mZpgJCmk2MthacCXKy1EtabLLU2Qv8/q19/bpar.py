import sys
N=int(sys.argv[1])
M=N+10
# smallest prime factor sieve
spf=list(range(M))
for i in range(2,int(M**.5)+1):
    if spf[i]==i:
        for j in range(i*i,M,i):
            if spf[j]==j: spf[j]=i
def odds(n):
    r=set()
    while n%2==0: n//=2
    while n>1:
        q=spf[n];e=0
        while n%q==0: n//=q;e+=1
        if e%2: r^={q}
    return r
def oddsq2(a,b): return not (odds(a)^odds(b))
def oddsq(n):  # odd part of n is a perfect square AND all primes ≡3 mod4 even (r(n) odd and nonzero)
    # r(n)=prod over q≡1(4) (e+1), zero if some q≡3 mod 4 with odd e. r odd iff all (e+1) odd and nonzero
    while n%2==0: n//=2
    while n>1:
        q=spf[n];e=0
        while n%q==0: n//=q;e+=1
        if e%2: return False
    return True
def isp(n): return n>1 and spf[n]==n
fails=[]
for p in range(7,N,8):
    if not isp(p): continue
    lat=set()
    t=1
    while 2*t*t<p:
        n=p-2*t*t
        while n>1:
            q=spf[n]; lat.add(q)
            while n%q==0: n//=q
        t+=2
    ok=None
    for l in range(7,p,4):
        if not isp(l) or l in lat: continue
        par=0
        for m in range(1,(p-1)//l+1,2):
            if oddsq2(m,p-m*l): par^=1
        if par: ok=l;break
    if ok is None: fails.append(p)
print("fails",fails[:50],len(fails))
