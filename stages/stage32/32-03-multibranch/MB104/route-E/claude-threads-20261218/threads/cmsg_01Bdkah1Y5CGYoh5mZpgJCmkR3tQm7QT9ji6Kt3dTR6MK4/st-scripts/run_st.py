# sub-st: new options Lemma K* (KMODE) and Lemma ND (TND) on top of the full combo chain (a+b+c)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C, math
from multiprocessing import Pool
L2=2*math.log(2)
VARS=[("combo (repro)",'old',5.0),("ND only",'old',L2),("K* only",'sharp',5.0),
      ("K*(no pt-depth) + ND",'sharpnoe',L2),("K* + ND",'sharp',L2)]
ROWRG={"C''":1.2,"K_near":1.02,"C'":1.2,"cone6":1.2}
def f(j):
    lab,km,tnd,row,h=j; C.KMODE=km; C.TND=tnd
    b,i=C.bound(row,floor='FG',rg=ROWRG[row],Y0=True,ode=True,Wk=True,T1=11.0,T2=24.0,h=h); return j,b,i
J=[(lab,km,t,row,0.005) for lab,km,t in VARS for row in ROWRG]
J+=[("K* + ND h=.001",'sharp',L2,"C''",0.001)]
J+=[("K* + tau_ND=%g"%t,'sharp',t,"C''",0.005) for t in (5.0,4.0,3.5,3.4,3.0,2.0)]
if __name__=='__main__':
    with Pool(4) as p:
        for (lab,km,t,row,h),b,i in p.imap(f,J): print("%-24s %-7s %.4f %s"%(lab,row,b,i),flush=True)
