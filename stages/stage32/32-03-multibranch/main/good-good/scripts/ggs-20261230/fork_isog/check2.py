exec(open('closure.py').read().split('a,b=-1.3')[0])
import numpy as np
a,b=-1.3+0.4j,0.7-0.2j
V=velu3(a,b); g1=G(*V[0][:3])
x0,t,u,A,B=V[0]; W=velu3(A,B)
for tol in (1e-6,1e-9):
  for k in range(4):
    g2=G(*W[k][:3])
    print(tol,k,[close(d,[g1,g2],cap=600,tol=tol) for d in defects(g1)])
# which W[k] is the dual kernel: E2/T should be isomorphic to E1 (compare j)
def j(a,b): return 1728*4*a**3/(4*a**3+27*b**2)
print('j(E1)',j(a,b)); print('j(E2)',j(A,B))
for k in range(4): print(k,'j(E2/T)',j(W[k][3],W[k][4]))
