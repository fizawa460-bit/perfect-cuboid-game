import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import chain_c2 as C
from multiprocessing import Pool
E2=2.055543
base=dict(eps0=0.235,Cmode=(2.0,E2),starts=(C.DISK,C.S,C.DIA))
jobs=[]
for row in ("C''","K_near","C'","cone6"):
  for lab,kw in [("audited",{}),("startC",dict(startC=True)),("odeF",dict(odeF=True)),("startC+odeF",dict(startC=True,odeF=True))]:
    d=dict(base); d.update(kw); jobs.append((row,lab,d))
def f(j):
  row,lab,kw=j; b,i=C.bound(row,**kw); return row,lab,b,i
if __name__=='__main__':
  with Pool(4) as p:
    for row,lab,b,i in p.map(f,jobs): print("%-7s %-12s %.4f %s"%(row,lab,b,i),flush=True)
