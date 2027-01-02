# Sanity: for rational mu=a/b (not +-1), some odd prime p>m has |mu|_p!=1 or ord_p(mu)<=4m+2.
from math import gcd
def primes(N):
    s=[1]*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(N+1) if s[i]]
P=primes(20000)
bad=[]
for m in range(1,13):
  for a in range(-30,31):
    for b in range(1,31):
      if a==0 or gcd(abs(a),b)!=1 or abs(a)==b: continue
      found=False
      for p in P:
        if p<=m or p==2: continue
        if a%p==0 or b%p==0: found=True;break
        x=a*pow(b,-1,p)%p; y=1
        for d in range(1,4*m+3):
          y=y*x%p
          if y==1: found=True;break
        if found: break
      if not found: bad.append((m,a,b))
print("violations (witness prime not found below 20000):",bad[:10],len(bad))
