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
for d in range(5,24,2):
    m=(d-1)//2;o=f.typ(d,m)
    R5=f.typ(d,m-2);T=f.ttyp(d,2);D=f.typ(d,2)
    Da=rat(f.Ndis(d,(o,R5,T,T))*pow(factorial(d)%PR,-1,PR)%PR)
    Dj=rat(f.Ndis(d,(o,o,o,R5,D))*pow(factorial(d)%PR,-1,PR)%PR)
    print(d,Da,Dj,Dj-2*Da,flush=True)
