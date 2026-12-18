# sub-fw table: the full a+b+c chain of combo.md, plus Lemma FH / FD / Ct, four rows.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo_fw as C
from multiprocessing import Pool
RG={"C''":1.2,"K_near":1.02,"C'":1.2,"cone6":1.2}
VERS=[("a+b+c (combo.md)",{}),
      ("+FH r=ELL/2",dict(FH=True,rfh=C.ELL/2)),
      ("+FH r=0.80",dict(FH=True,rfh=0.80)),
      ("+FH+FD",dict(FH=True,FD=True)),
      ("+Ct",dict(Ct=True)),
      ("+FH+FD+Ct",dict(FH=True,FD=True,Ct=True))]
def job(j):
    lab,row,kw=j; d=dict(floor='FG',rg=RG[row],Y0=True,ode=True,Wk=True); d.update(kw)
    return lab,row,C.bound(row,**d)
if __name__=='__main__':
    jobs=[(l,r,k) for r in ("C''","K_near","C'","cone6") for l,k in VERS]
    with Pool(4) as p:
        for lab,row,(v,i) in p.imap(job,jobs): print("%-20s %-7s %.4f %s"%(lab,row,v,i),flush=True)
