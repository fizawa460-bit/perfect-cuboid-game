import math,random
def isprime(n):
    if n<2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n);f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n);d=1
        while d==1:
            x=f(x);y=f(f(y));d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,lim=10**6):
    out={};n=abs(n)
    for p in [2,3,5,7]+list(range(11,lim,2)):
        if p*p>n: break
        while n%p==0: out[p]=out.get(p,0)+1;n//=p
        if p>2000 and n>10**40: break
    stack=[n] if n>1 else []
    import signal
    while stack:
        m=stack.pop()
        if m==1: continue
        if isprime(m): out[m]=out.get(m,0)+1; continue
        if m.bit_length()>200: out[('composite',m.bit_length())]=1; continue
        d=rho(m); stack+=[d,m//d]
    return out
