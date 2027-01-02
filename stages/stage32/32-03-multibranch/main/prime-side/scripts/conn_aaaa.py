# (A,A,A,A), A=(2^{(n-1)/2},1): transitive tuples with product 1 / n!  ==  sigma(n) (sum of divisors)
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from conn import Nc
from math import factorial
sig=lambda n: sum(d for d in range(1,n+1) if n%d==0)
for n in range(5,32,2):
    A=(0,(n-1)//2,1); v=Nc(n,(A,A,A,A)); assert v%factorial(n)==0
    print(n, v//factorial(n), sig(n), v//factorial(n)==sig(n))
