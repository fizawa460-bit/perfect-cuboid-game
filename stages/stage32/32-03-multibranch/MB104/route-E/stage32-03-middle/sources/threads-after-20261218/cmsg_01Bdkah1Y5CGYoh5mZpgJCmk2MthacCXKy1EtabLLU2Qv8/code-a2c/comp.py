import sys
sys.argv=[sys.argv[0],'2305843009213693951']
import fast61 as f
from math import factorial
PR=f.PR
def H(mus):
    n=sum(mus[0])
    return f.Ncon(n,tuple(mus))*pow(factorial(n)%PR,-1,PR)%PR
def sym(x): return x if x<PR//2 else x-PR
def T(n,**k): pass
print('odd pure (2^k,1)^4:',[ (n,sym(H([f.typ(n,(n-1)//2)]*4))) for n in range(1,16,2)])
G=[]
for n in range(2,9):
    two=tuple([2]*n); r4=tuple([2]*(n-2)+[1]*4); t4=tuple([4]+[2]*(n-2))
    G.append((n,sym(H([two,r4,t4,t4]))))
print('even (2^n),(2^{n-2},1^4),(4,2^{n-2})^2:',G)
