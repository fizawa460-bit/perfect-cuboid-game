# auditor: R_B(3.2) from E13 §4.0 (Delta(R,L)<2 binding; width condition checked separately in E13)
from math import tanh, cosh, log, exp
def lam(R,L):
    t=tanh(R/2); u=tanh(L/2); return t*(1-u*u)/(t*t-u*u)
def Delta(R,L):
    l1=lam(R,L); Lh=l1*L
    if tanh(Lh/2)>=tanh(R/2): return float('inf')
    l2=lam(R,Lh); return max(2*cosh(2*l1*L)-2*cosh(2*L), 2*cosh(2*l2*Lh)-2*cosh(2*Lh))
lo,hi=8.0,14.0
for _ in range(100):
    m=(lo+hi)/2
    if Delta(m,3.2)<2: hi=m
    else: lo=m
print("R_B(3.2) (Delta<2) =",hi, " Delta(10.78)=",Delta(10.78,3.2))
for L in (1.6,2.0,2.5):
    lo,hi=3.0,14.0
    for _ in range(100):
        m=(lo+hi)/2
        if Delta(m,L)<2: hi=m
        else: lo=m
    print(L,hi)
