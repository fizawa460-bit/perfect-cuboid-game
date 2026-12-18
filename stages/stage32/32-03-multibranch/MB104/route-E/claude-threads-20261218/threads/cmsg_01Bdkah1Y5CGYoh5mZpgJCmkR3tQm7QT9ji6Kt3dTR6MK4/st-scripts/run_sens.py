# sensitivity of the full combo C'' chain (a+b+c) to single constants
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C, math
from multiprocessing import Pool
BASE=dict(floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,T1=13.0,T2=20.0)
J=[("base",{}),
   ("tau_nd 5->1.39 (2log2)",dict(tau_nd=2*math.log(2))),
   ("tau_nd 5->0",dict(tau_nd=0.0)),
   ("eps0 .549->.57",dict(eps0=0.57)),
   ("eps0 x2 (1.098)",dict(eps0=1.098)),
   ("eps0 .549->.57 & tau_nd 2log2",dict(eps0=0.57,tau_nd=2*math.log(2))),
   ("rho_f +0.5",dict(drf=0.5)),("rho_f +1",dict(drf=1.0)),
   ("Lambda +0.5",dict(dLa=0.5)),("Lambda +1",dict(dLa=1.0)),
   ("err(Lambda) x0.5",dict(errLa=0.5)),("err(rho_f) x0.5",dict(errrf=0.5)),("both err x0.5",dict(errLa=0.5,errrf=0.5)),
   ("alpha (start) x0.9",dict(alpha=0.9)),("alpha x0.5",dict(alpha=0.5)),
   ("tc 5.5->5",dict(tc=5.0)),("cst 9->0",dict(cst=0.0)),("wC 2/11->0",dict(wC=0.0)),
   ("|C| term kC x0.5",dict(kC=0.5)),("|C| term kC->0",dict(kC=0.0)),
   ("fw x0.5",dict(fw=0.5)),("fw->0",dict(fw=0.0)),
   ("Fc x0.5",dict(Fc=0.5)),("b1->0",dict(b1=0.0)),("b2->0",dict(b2=0.0)),
   ("Nlow x0.5",dict(Nlow=0.5)),
  ]
def f(j):
    lab,kn=j; C.KN.clear(); C.KN.update(kn); b,i=C.bound("C''",**BASE); return lab,b,i
if __name__=='__main__':
    with Pool(4) as p:
        res=p.map(f,J)
    b0=res[0][1]
    for lab,b,i in res: print("%-32s %.4f  gain %+.4f  %s"%(lab,b,b0-b,i))
