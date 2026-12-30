import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wew import *
p=int(sys.argv[1]); bad=0; nonint=0; n=0; eq=0
for tau in three_point_types(p):
    N=H(tau)
    if N==0: continue
    n+=1; B=B_exact(p,tau)
    for L in tau:
        if t_exact(p,L).denominator!=1: nonint+=1; print('nonint t',p,L,t_exact(p,L))
    if B>N: bad+=1; print('VIOL',tau,B,N)
    if B==N: eq+=1
print('p',p,'types',n,'viol',bad,'nonint',nonint,'B==N',eq)
