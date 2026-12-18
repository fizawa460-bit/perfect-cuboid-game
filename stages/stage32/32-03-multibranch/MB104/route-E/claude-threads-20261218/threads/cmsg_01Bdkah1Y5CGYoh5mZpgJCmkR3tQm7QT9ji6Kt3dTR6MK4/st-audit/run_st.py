# auditor's run: K* / K*_2 / ND on the independent chain (base.py = copy of combo-audit/mine.py, ND threshold made a variable)
import sys, math
sys.path.insert(0, sys.argv[1])
import base as B
from math import pi, sinh, cosh, tanh, exp, log
def eps(D): return -0.5*log(1-4*exp(-D))
def G1(R): return 4/(pi*sinh(R))
def G2(R): return 0.5*(sinh(R)+R-(sinh(R)-R)/tanh(R/2)**2)*(2-1/cosh(R))
MODE={'K':'old','R':1.0,'pt':True}
oldbK=B.bK
def newbK(tm):
    if MODE['K']=='old': return oldbK(tm)
    x=exp(-tm); e=eps(tm); b=e/(2*x)
    R=MODE['R']; tR=tm+1-R
    if tR<B.TAUSTAR: return b, math.inf
    eR=eps(tR); bR=eR/(2*exp(-tR))
    g=G1(R)+G2(R)*(exp(2*eR)-1-2*eR)/eR
    return b, exp(R-1)*(bR/b)*g+(exp(e-1) if MODE['pt'] else exp(e))
B.bK=newbK
L2=2*log(2)
RG={"C''":1.2,"K_near":1.02,"C'":1.2,"cone6":1.2}
cases=[("old, tau*=5",'old',1.0,True,5.0),("ND only",'old',1.0,True,L2),("K* only",'sharp',1.0,True,5.0),
       ("K* no-pt + ND",'sharp',1.0,False,L2),("K* + ND",'sharp',1.0,True,L2),("K*2 + ND",'sharp',2.0,True,L2),("K*2 only",'sharp',2.0,True,5.0)]
rows=sys.argv[2].split(',') if len(sys.argv)>2 else ["C''"]
for lab,k,R,pt,tnd in cases:
    MODE.update(K=k,R=R,pt=pt); B.TND=tnd
    for row in rows:
        v,info=B.scan(row,'FG',RG[row],True,True,True,T1=11.0,T2=24.0,h=0.005)
        print("%-16s %-7s %.4f %s"%(lab,row,v,info),flush=True)
