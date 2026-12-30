exec(open('closure.py').read().split('a,b=-1.3')[0])
import numpy as np
def j(a,b): return 1728*4*a**3/(4*a**3+27*b**2)
def norm(A,B):
    lam=(abs(A)**0.25+abs(B)**(1/6)+1e-12)/2; return A/lam**4,B/lam**6
a,b=-1.3+0.4j,0.7-0.2j
V=velu3(a,b); g1=G(*V[0][:3])
res={}
for name,(A,B) in {'isog E1/T1':norm(*V[0][3:5]),'isog E1/T2':norm(*V[1][3:5]),'same E (D2=D1)':(a,b),'random':(0.9-0.5j,-0.4+1.1j)}.items():
    W=velu3(A,B)
    for k in range(4):
        g2=G(*W[k][:3])
        row=[]
        for tol in (1e-6,1e-8,1e-10):
            row.append(tuple(close(d,[g1,g2],cap=300,tol=tol) for d in defects(g1)))
        print(name,k,row)
