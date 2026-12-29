import sys; sys.path.insert(0,'/home/user/ps')
from math import comb, factorial
from fractions import Fraction
def ratio(p,b,c):
    f=p-2*b; N=b+f; l=N-c
    tot=sum(comb(l,i)*comb(l,f-l+i)*comb(2*l+b-i-1,b-i) for i in range(0,min(l,b)+1) if 0<=f-l+i<=l)
    return Fraction(factorial(b)*factorial(f)*tot, l*factorial(N-1))
if __name__=='__main__':
    from invpair import S2, F
    for p in (11,13,17):
        m=(p-1)//2
        for b in range(1,m+1):
            for c in range(1,m+1):
                if b+c>p-2: continue
                assert ratio(p,b,c)==S2(p,b,c)/F(p,b), (p,b,c,ratio(p,b,c),S2(p,b,c)/F(p,b))
    print('formula ok')
