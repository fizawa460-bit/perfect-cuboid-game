import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import chain_c2w as C
from multiprocessing import Pool
E2=2.055543
TAUS=tuple(round(0.005*k,3) for k in range(0,13))
base=dict(eps0=0.235,Cmode=(2.0,E2),starts=(C.DISK,C.S,C.DIA))
jobs=[]
for row in ("C''","K_near","C'","cone6"):
  for lab,kw in [("audited",{}),("startC+odeF",dict(startC=True,odeF=True)),("startC+odeF+W",dict(startC=True,odeF=True,taus=TAUS))]:
    d=dict(base); d.update(kw); jobs.append((row,lab,d))
  d=dict(base); d.update(startC=True,odeF=True,taus=TAUS,h=0.001); jobs.append((row,"all,h=.001",d))
def f(j):
  row,lab,kw=j; b,i=C.bound(row,**kw); return row,lab,b,i
if __name__=='__main__':
  with Pool(4) as p:
    for row,lab,b,i in p.map(f,jobs): print("%-7s %-14s %.4f %s"%(row,lab,b,i),flush=True)
