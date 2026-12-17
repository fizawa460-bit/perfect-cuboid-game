def R(n,A,B,C):
    import math
    c=0
    for s in range(-int(math.isqrt(n//A)),int(math.isqrt(n//A))+1):
        r1=n-A*s*s
        for a in range(-int(math.isqrt(r1//B)),int(math.isqrt(r1//B))+1):
            r2=r1-B*a*a
            if r2%C: continue
            t=r2//C
            b=int(t**.5)
            while b*b<t: b+=1
            if b*b==t: c+= 1 if b==0 else 2
    return c
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
for p in [5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]:
    print(p,p%4,R(p*p,1,12,12),2*p+4, R(p*p,1,3,3))
