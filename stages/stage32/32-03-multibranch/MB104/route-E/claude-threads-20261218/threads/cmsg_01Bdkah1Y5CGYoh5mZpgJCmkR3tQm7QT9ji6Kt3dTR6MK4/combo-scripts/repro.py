import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C
from multiprocessing import Pool
jobs=[("audited S+DIA","C''",dict(starts=(C.S,C.DIA))),("audited +disk","C''",dict()),
      ("c2 Y0+ode+W","C''",dict(Y0=True,ode=True,Wk=True)),
      ("NL F","C''",dict(floor='F',starts=(C.S,C.DIA))),("NL F2","C''",dict(floor='F2',starts=(C.S,C.DIA))),
      ("NL FG","C''",dict(floor='FG',starts=(C.S,C.DIA))),
      ("Rc G rg1.2","C''",dict(rg=1.2,starts=(C.S,C.DIA))),("Rc G+Y' D6","C''",dict(rg=1.2,D=6.0,starts=(C.S,C.DIA))),
      ("Rc Knear rg1.02+Y'","K_near",dict(rg=1.02,D=6.0,starts=(C.S,C.DIA)))]
def f(j): lab,row,kw=j; return lab,row,C.bound(row,**kw)
if __name__=='__main__':
    with Pool(9) as p:
        for lab,row,(b,i) in p.map(f,jobs): print("%-22s %-7s %.4f %s"%(lab,row,b,i),flush=True)
