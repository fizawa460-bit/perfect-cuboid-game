def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def r(n):  # number of ideals of Z[i] of norm n
    if n<=0: return 0
    t=1
    for q,e in fac(n).items():
        if q==2: continue
        if q%4==3:
            if e%2: return 0
        else: t*=e+1
    return t
def v3(n):
    k=0
    while n%3==0: n//=3;k+=1
    return k
obs={7:6,11:12,19:12,23:12,31:28,43:34,47:32,59:54,79:62}
for strict in (True,False):
  print("strict" if strict else "loose")
  for p in sorted(obs):
    S=0;cnt=0
    for m in range(1,(p-1)//3+1):
        k=p-3*m
        if m%2==1 and strict and k%4!=0: continue
        n=m*k; rr=r(n)
        if rr==0: continue
        e=1+v3(m)//2
        w=-2 if m%2 else 4
        S+=w*e*rr; cnt+=rr
    print(p,(p+1)//4,cnt, 2*(p+1)//4+S, obs[p])
import sys
bad=[];tot=0
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for p in range(7,20000,4):
    if not isprime(p): continue
    tot+=1
    c=0
    for m in range(1,(p-1)//3+1):
        k=p-3*m
        if m%2==1 and k%4!=0: continue
        c+=r(m*k)
    c2=sum(r(m*(p-3*m)) for m in range(1,(p-1)//3+1))
    if c!=(p+1)//4 or c2!=(p+1)//4: bad.append((p,c,c2))
print("tested",tot,"bad",bad[:10])
