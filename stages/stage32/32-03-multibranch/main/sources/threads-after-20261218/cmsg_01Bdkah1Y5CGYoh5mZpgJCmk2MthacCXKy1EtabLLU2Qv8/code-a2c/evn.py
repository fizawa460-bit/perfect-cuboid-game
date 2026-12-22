import sys
sys.argv=[sys.argv[0],'2305843009213693951']
import fast61 as f
from math import factorial
from fractions import Fraction
PR=f.PR
def rat(x):
    for den in range(1,1<<20):
        n=x*den%PR
        if n<10**12: return Fraction(n,den)
        if PR-n<10**12: return Fraction(n-PR,den)
A={2:2,3:48,4:328,5:1280,6:3736,7:8928}
B={2:6,3:144,4:828,5:3168,6:8664,7:20640}
for k in range(2,8):
    n=2*k;two=tuple([2]*k); r4=tuple([2]*(k-2)+[1]*4); t4=tuple([4]+[2]*(k-2)); D=tuple([2,2]+[1]*(n-4))
    inv=pow(factorial(n)%PR,-1,PR)
    Ea=rat(f.Ndis(n,(two,r4,t4,t4))*inv%PR); Eb=rat(f.Ndis(n,(two,two,two,r4,D))*inv%PR)
    print(k,'A',A[k],'NdisAlt',Ea,A[k]/Ea,'B',B[k],'NdisAdj',Eb,B[k]/Eb,flush=True)
