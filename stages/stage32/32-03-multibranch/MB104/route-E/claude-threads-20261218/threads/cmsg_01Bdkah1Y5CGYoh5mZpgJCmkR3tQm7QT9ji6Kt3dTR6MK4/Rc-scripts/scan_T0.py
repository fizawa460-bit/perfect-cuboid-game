import sys; sys.path.insert(0,'.'); import chainRc as C, epsg
from multiprocessing import Pool
E2=2.055543
jobs=[(rg,Rct) for rg in (1.0,1.2) for Rct in (C.Rc,1.5,2.0,2.5,3.0,3.5,4.0,5.0)]
def f(j):
    rg,Rct=j; e=0.235 if rg==1.0 else epsg.eps0(rg)
    b,i=C.bound("C''",eps0=e,rg=rg,Rct=Rct,Cmode=(2.0,E2),starts=(C.S,C.DIA)); return rg,Rct,b,i
if __name__=='__main__':
    with Pool(16) as p:
        for rg,Rct,b,i in p.map(f,jobs): print("rg=%.2f T0=T-%.3f  C''=%.4f %s"%(rg,Rct,b,i),flush=True)
