# Part 2 table: every compatible subset of (a) sub-NL, (b) sub-Rc, (c) sub-c2, four rows.
import sys,os,itertools; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C
from multiprocessing import Pool
ROWS=("C''","K_near","C'","cone6")
DS=(None,2.0,3.0,4.0,6.0,8.0)                       # Y' floor offsets (None = R_c)
RG_KN=(None,1.0,1.01,1.02,1.03,1.04)                 # K_near: G-disk radius scan (N3 cap)
def configs(a,b,c,row):
    """yield kw dicts for one (a,b,c) subset; result = min over them (each one is a valid bound)."""
    base=dict(Y0=c,ode=c,Wk=c)
    floors=[a] if a!='Y' else ['Y']
    rgs=[None] if not b else ([r for r in RG_KN if r is not None] if row=="K_near" else [1.2])
    for fl in floors:
        for rg in rgs:
            Ds=[None] if (fl!='Y' or not b) else DS     # Y' only meaningful on the T0 floor
            for D in Ds:
                kw=dict(base); kw.update(floor=fl,rg=rg,D=D); yield kw
def job(j):
    a,b,c,row=j; best=(99,None,None)
    for kw in configs(a,b,c,row):
        v,i=C.bound(row,**kw)
        if v<best[0]: best=(v,i,{k:kw[k] for k in('floor','rg','D')})
    return j,best
if __name__=='__main__':
    jobs=[(a,b,c,row) for a in ('Y','F','F2','FG') for b in (False,True) for c in (False,True) for row in ROWS]
    with Pool(4) as p:
        for (a,b,c,row),(v,i,k) in p.imap(job,jobs):
            print("a=%-2s b=%d c=%d %-7s %.4f %s %s"%(a,b,c,row,v,i,k),flush=True)
