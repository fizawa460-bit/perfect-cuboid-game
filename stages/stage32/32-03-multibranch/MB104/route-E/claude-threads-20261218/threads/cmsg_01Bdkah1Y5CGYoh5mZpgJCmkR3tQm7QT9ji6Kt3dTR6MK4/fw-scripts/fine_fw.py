import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo_fw as C
from multiprocessing import Pool
RG={"C''":1.2,"K_near":1.02,"C'":1.2,"cone6":1.2}
def f(row): return row,C.bound(row,floor='FG',rg=RG[row],Y0=True,ode=True,Wk=True,FH=True,FD=True,Ct=True,h=0.001)
def g(r): return r,C.bound("C''",floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,FH=True,FD=True,Ct=True,rfh=r)
if __name__=='__main__':
    with Pool(4) as p:
        for row,(v,i) in p.map(f,RG): print("h=.001 %-7s %.4f %s"%(row,v,i),flush=True)
        for r,(v,i) in p.map(g,[C.ELL/2,0.78,0.80,0.82,C.Rc]): print("rfh=%.4f C'' %.4f"%(r,v),flush=True)
