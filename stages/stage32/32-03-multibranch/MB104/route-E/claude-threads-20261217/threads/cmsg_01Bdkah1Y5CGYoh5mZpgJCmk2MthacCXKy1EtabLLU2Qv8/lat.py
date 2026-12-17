from hurw import *
for p in [5,13,17,29,37]:
    m=(p-1)//2;k=m//2
    c0=cls([4]*k+[1]); c=cls([2]*m+[1])
    t=T((c0,c0,c)); print(p,"(4^k1,4^k1,2^m1):",t//factorial(p),flush=True)
