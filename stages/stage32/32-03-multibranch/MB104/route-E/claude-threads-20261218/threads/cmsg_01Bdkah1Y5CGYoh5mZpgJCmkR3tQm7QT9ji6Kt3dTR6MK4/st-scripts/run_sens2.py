# sensitivity of the NEW chain (K* + ND) -- same knobs as run_sens.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C, math
from multiprocessing import Pool
import run_sens as R
BASE=dict(floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,T1=11.0,T2=20.0)
def f(j):
    lab,kn=j; C.KMODE='sharp'; C.TND=2*math.log(2); C.KN.clear(); C.KN.update(kn); b,i=C.bound("C''",**BASE); return lab,b,i
if __name__=='__main__':
    with Pool(4) as p: res=p.map(f,R.J)
    b0=res[0][1]
    for lab,b,i in res: print("%-32s %.4f  gain %+.4f  %s"%(lab,b,b0-b,i))
