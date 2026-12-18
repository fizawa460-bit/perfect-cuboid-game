# sub-st: Lemma K*_R with R=2 (+ND), all rows; and K*_R=2 without ND
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C, math
from multiprocessing import Pool
ROWRG={"C''":1.2,"K_near":1.02,"C'":1.2,"cone6":1.2}
def f(j):
    lab,R,tnd,row,h=j; C.KMODE='sharpR'; C.KR=R; C.TND=tnd
    b,i=C.bound(row,floor='FG',rg=ROWRG[row],Y0=True,ode=True,Wk=True,T1=11.0,T2=24.0,h=h); return j,b,i
L2=2*math.log(2)
J=[("K*_R=2 + ND",2.0,L2,row,0.005) for row in ROWRG]+[("K*_R=2 + ND h=.001",2.0,L2,"C''",0.001),("K*_R=2, tau_ND=5",2.0,5.0,"C''",0.005),
   ("K*_R=1 (=sharp) + ND",1.0,L2,"C''",0.005)]
if __name__=='__main__':
    with Pool(4) as p:
        for (lab,R,t,row,h),b,i in p.imap(f,J): print("%-22s %-7s %.4f %s"%(lab,row,b,i),flush=True)
    # binding constraints at the C'' optimum
    C.KMODE='sharpR'; C.KR=2.0; C.TND=L2; T=14.63; rg=1.2
    La=C.supb(lambda m: C.err(T,m,m,0)<C.ELL,0,T); rf_e=C.supb(lambda m: C.err(T,m+rg,La,rg)<C.eps0_of(rg,"C''"),0,T)
    print("at T=%.3f: Lambda %.3f, rho_f(eps0) %.3f, rho_f(ND) %.3f, rho_f+l %.3f, kappa_T %.3f>2l=%.3f, tmLa %.3f, tm_rf %.3f, tmR(rf) %.3f, seedT %.3f"%(
        T,La,rf_e,T-rg-1-L2,rf_e+C.ELL,T-La,2*C.ELL,T-La/2-1,T-(rf_e+2*rg)/2-1,T-(rf_e+2*rg)/2-1+1-2.0,C.seedT))
