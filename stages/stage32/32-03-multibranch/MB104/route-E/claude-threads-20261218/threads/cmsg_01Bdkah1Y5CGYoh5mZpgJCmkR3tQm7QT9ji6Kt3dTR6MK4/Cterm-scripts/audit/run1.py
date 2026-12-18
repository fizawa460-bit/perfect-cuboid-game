import sys, math; sys.path.insert(0,'/home/user/work/auditC'); import chain as C
from multiprocessing import Pool
E2=2.055543  # sub's conservative e(2.00); exact 2.066434
jobs=[]
for row in ("C''","K_near","C'","cone6"):
  for lab,kw in [("audited R+S",dict()),("R+S+diamond",dict(starts=(C.S,C.DIA))),
                 ("+LemmaC",dict(Cmode=(2.0,E2))),("+LemmaC+diamond",dict(Cmode=(2.0,E2),starts=(C.S,C.DIA))),
                 ("eps.235",dict(eps0=0.235)),("eps.235+C",dict(eps0=0.235,Cmode=(2.0,E2))),
                 ("eps.235+C+diamond",dict(eps0=0.235,Cmode=(2.0,E2),starts=(C.S,C.DIA))),
                 ("eps.235+diamond",dict(eps0=0.235,starts=(C.S,C.DIA)))]:
    jobs.append((row,lab,kw))
def f(j): row,lab,kw=j; b,i=C.bound(row,**kw); return row,lab,b,i
if __name__=='__main__':
  with Pool(8) as p:
    for row,lab,b,i in p.map(f,jobs): print("%-7s %-22s %.4f %s"%(row,lab,b,i),flush=True)
