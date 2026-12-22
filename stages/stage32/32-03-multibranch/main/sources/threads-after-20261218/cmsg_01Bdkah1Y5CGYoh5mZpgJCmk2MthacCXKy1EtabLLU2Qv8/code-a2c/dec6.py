import sys
sys.argv=[sys.argv[0],'2305843009213693951']
import fast61 as f
from math import factorial
PR=f.PR
def sym(x): return x if x<PR//2 else x-PR
def H(mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    return sym(f.Ncon(sum(mus[0]),mus)*pow(factorial(sum(mus[0]))%PR,-1,PR)%PR)
alt=dict((int(l.split()[0]),int(l.split()[1])) for l in open('/home/user/w11/a2/alt2f.txt'))
adj=dict((int(l.split()[0]),int(l.split()[1])) for l in open('/home/user/w11/a2/adj2f.txt'))
for d in range(7,30,2):
    m=(d-1)//2;o=f.typ(d,m);R5=f.typ(d,m-2);T=f.ttyp(d,2)
    C3=tuple([3]+[2]*(m-1));K3=tuple([3]+[1]*(d-3))
    a=H((o,R5,T,C3));b=H((o,R5,C3,C3));c=H((o,o,o,R5,K3))
    lhs=2*(adj[d]-2*alt[d]);main=12*a+9*b-3*c
    print(d,'lhs',lhs,'TC3',a,'C3C3',b,'oooR5K3',c,'resid',lhs-main,flush=True)
