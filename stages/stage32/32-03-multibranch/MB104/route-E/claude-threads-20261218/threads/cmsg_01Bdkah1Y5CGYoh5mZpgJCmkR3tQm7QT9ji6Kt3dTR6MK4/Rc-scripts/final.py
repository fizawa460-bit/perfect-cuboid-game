import sys; sys.path.insert(0,'.'); import chainRc as C, epsg, math
from multiprocessing import Pool
E2=2.055543
def eps_row(row,rg):
    e=epsg.eps0(rg)
    if row=="K_near": e=min(e,0.999*0.27665)   # N3 (S^(4)) cap applies to the K_near row
    return e
jobs=[]
for row in ("C''","K_near","C'","cone6"):
    jobs.append((row,"audited base (rg=1, eps .235)",dict(eps0=0.235)))
    for rg in (1.0,1.02,1.05,1.1,1.15,1.2):
        jobs.append((row,"rg=%.2f"%rg,dict(rg=rg,eps0=eps_row(row,rg))))
jobs.append(("C''","rg=1.20 fine h=.001",dict(rg=1.2,eps0=eps_row("C''",1.2),h=0.001)))
jobs.append(("C''","rg=1.20 +disk start",dict(rg=1.2,eps0=eps_row("C''",1.2),starts=(C.DISK,C.S,C.DIA))))
for Rct in (1.0,1.2,1.5):
    jobs.append(("C''","rg=1.20 Rct=%.1f"%Rct,dict(rg=1.2,eps0=eps_row("C''",1.2),Rct=Rct)))
def f(j):
    row,lab,kw=j; d=dict(Cmode=(2.0,E2),starts=(C.S,C.DIA)); d.update(kw)
    b,i=C.bound(row,**d); return row,lab,d['eps0'],b,i
if __name__=='__main__':
    with Pool(12) as p:
        for row,lab,e,b,i in p.map(f,jobs): print("%-7s %-30s eps0=%.4f %.4f %s"%(row,lab,e,b,i),flush=True)
