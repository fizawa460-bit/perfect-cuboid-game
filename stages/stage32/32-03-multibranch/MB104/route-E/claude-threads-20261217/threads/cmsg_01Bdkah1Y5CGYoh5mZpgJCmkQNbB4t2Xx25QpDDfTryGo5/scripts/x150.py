import math
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def r2(n):  # #{(a,b): a^2+b^2=n}
    c=0;a=0
    while a*a<=n:
        b2=n-a*a; b=math.isqrt(b2)
        if b*b==b2: c+= (1 if a==0 else 2)*(1 if b==0 else 2)
        a+=1
    return c
def R(n,k): # #{(s,a,b): s^2+k(a^2+b^2)=n}
    c=0;s=0
    while s*s<=n:
        t=n-s*s
        if t%k==0: c+=(1 if s==0 else 2)*r2(t//k)
        s+=1
    return c
bad=[];cnt=0
for p in primes(4000):
    if p<5: continue
    chi=0 if p==2 else (1 if p%4==1 else -1)
    r3=R(p*p,3); r12=R(p*p,12)
    ok1 = r3==2*(p+1-chi); ok2 = r12==r3
    if p%4==3:
        S=sum(r2(m*(p-3*m))//4 for m in range(1,(p-1)//3+1) if 3*m<p)
        ok3 = S==(p+1)//4
    else: ok3=True
    cnt+=1
    if not(ok1 and ok2 and ok3): bad.append((p,r3,r12,2*(p+1-chi)))
print("primes checked",cnt,"bad",bad[:10])
