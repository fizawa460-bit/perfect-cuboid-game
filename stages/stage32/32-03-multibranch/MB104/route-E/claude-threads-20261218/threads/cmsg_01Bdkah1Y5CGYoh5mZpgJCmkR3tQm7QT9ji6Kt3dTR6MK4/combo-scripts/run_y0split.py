import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C
from multiprocessing import Pool
jobs=[("Y floor, Y0 full",dict(Y0=True)),("Y floor, Y0 |C| part only",dict(Y0=True,Y0N=False)),
      ("Y floor, Y0+ode+W full",dict(Y0=True,ode=True,Wk=True)),("Y floor, Y0(|C| only)+ode+W",dict(Y0=True,Y0N=False,ode=True,Wk=True))]
def f(j): lab,kw=j; return lab,C.bound("C''",**kw)
if __name__=='__main__':
    with Pool(4) as p:
        for lab,(b,i) in p.imap(f,jobs): print("%-30s %.4f %s"%(lab,b,i),flush=True)
