import sys
sys.argv=[sys.argv[0],'2305843009213693951']
import fast61 as f
from math import factorial
from fractions import Fraction
PR=f.PR
def rat(x):
    for den in range(1,100000):
        n=x*den%PR
        if n<10**12: return Fraction(n,den)
        if PR-n<10**12: return Fraction(n-PR,den)
def H(mus):
    mus=[x for x in mus if any(e>1 for e in x)]
    n=sum(mus[0]); return rat(f.Ncon(n,tuple(mus))*pow(factorial(n)%PR,-1,PR)%PR)
def s1(n): return sum(x for x in range(1,n+1) if n%x==0)
def s3(n): return sum(x**3 for x in range(1,n+1) if n%x==0)
def G(n):
    h=lambda f,k: f(k) if k==int(k) and k>=1 else 0
    a=lambda f: f(n//2) if n%2==0 else 0
    return Fraction(2*n*s1(n)-2*n*a(s1)) - Fraction(5,3)*n*n*s1(n)+Fraction(4,3)*n*n*a(s1)-2*s3(n)+2*a(s3)+Fraction(5,3)*n*s3(n)-Fraction(8,3)*n*a(s3)
for k in range(2,9):
    two=tuple([2]*k); r4=tuple([2]*(k-2)+[1]*4); t4=tuple([4]+[2]*(k-2)); D=tuple([2,2]+[1]*(2*k-4))
    Ead=H([two,two,two,r4,D]); Eal=H([two,r4,t4,t4])
    print(k,'G',G(k),'Eadj',Ead,'Ealt',Eal,'Eadj-2Ealt',Ead-2*Eal,flush=True)
