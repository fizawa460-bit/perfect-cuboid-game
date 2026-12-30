import sys, itertools
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../../audits/audit2-scripts'))
from hurw_ind import Ncon
from math import factorial
from fractions import Fraction
for n in map(int,sys.argv[1:]):
    tot=0
    for k in itertools.combinations_with_replacement(range(n//2+1),6):
        if sum(k)!=2*n-2: continue
        v=Fraction(Ncon(n,tuple(sorted(k,reverse=True))),factorial(n))
        if v: print(n,k,float(v)); tot+=v
    print('n',n,'sum over sorted types',float(tot))
