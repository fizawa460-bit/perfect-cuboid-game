from fractions import Fraction as Fr
from adjf import sadj
def sig(n,k=1):
    if n<1 or n!=int(n): return 0
    n=int(n); return sum(e**k for e in range(1,n+1) if n%e==0)
def h(n):  # sigma(n/2) with 0 if odd
    return (lambda k: sig(n//2,k) if n%2==0 else 0)
def G(n):
    s1,s3=sig(n,1),sig(n,3); t1,t3=(sig(n//2,1),sig(n//2,3)) if n%2==0 else (0,0)
    return Fr(2*n*s1-2*n*t1-2*s3+2*t3) + Fr(-5*n*n*s1+4*n*n*t1+5*n*s3-8*n*t3,3)
def salt(d):
    g=sum(sig(d-2*n)*G(n) for n in range(1,(d-1)//2+1))
    return (sadj(d)-g)/2
if __name__=='__main__':
    a={}
    for f in ('/home/user/w11/a2/alt2f.txt','/home/user/w11/a2/alt2g.txt'):
        for l in open(f):
            p=l.split()
            if len(p)>=2: a[int(p[0])]=int(p[1])
    print('G',[G(n) for n in range(1,8)])
    print('all match', all(salt(d)==v for d,v in a.items()), len(a), max(a))
    for d in (61,63,65): print(d,salt(d))
