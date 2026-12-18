# Final table: Lemma G (good radius rg, eps0(rg)) and Lemma Y' (free floor depth T0 = T - D, D >= R_c).
import sys; sys.path.insert(0,'.'); import chainRc as C, epsg
from multiprocessing import Pool
E2=2.055543
def eps_row(row,rg):
    e=epsg.eps0(rg)
    return min(e,0.999*0.27665) if row=="K_near" else e
jobs=[]
for row in ("C''","K_near","C'","cone6"):
    rgs=(1.02,) if row=="K_near" else (1.2,)
    jobs.append((row,"audited",dict(eps0=0.235)))
    jobs.append((row,"Y' only (D=6)",dict(eps0=0.235,Rct=6.0)))
    for rg in rgs:
        jobs.append((row,"G rg=%.2f"%rg,dict(rg=rg,eps0=eps_row(row,rg))))
        jobs.append((row,"G rg=%.2f + Y' D=6"%rg,dict(rg=rg,eps0=eps_row(row,rg),Rct=6.0)))
jobs.append(("C''","G+Y' fine h=.001",dict(rg=1.2,eps0=eps_row("C''",1.2),Rct=6.0,h=0.001)))
jobs.append(("C''","G+Y' +disk start",dict(rg=1.2,eps0=eps_row("C''",1.2),Rct=6.0,starts=(C.DISK,C.S,C.DIA))))
jobs.append(("C''","G+Y' no diamond",dict(rg=1.2,eps0=eps_row("C''",1.2),Rct=6.0,starts=(C.S,))))
jobs.append(("C''","G+Y' exact e(2)=2.066434*.999",dict(rg=1.2,eps0=eps_row("C''",1.2),Rct=6.0,Cmode=(2.0,2.066434*0.999))))
def f(j):
    row,lab,kw=j; d=dict(Cmode=(2.0,E2),starts=(C.S,C.DIA)); d.update(kw)
    b,i=C.bound(row,**d); return row,lab,d['eps0'],b,i
if __name__=='__main__':
    with Pool(16) as p:
        for row,lab,e,b,i in p.map(f,jobs): print("%-7s %-30s eps0=%.4f %.4f %s"%(row,lab,e,b,i),flush=True)
