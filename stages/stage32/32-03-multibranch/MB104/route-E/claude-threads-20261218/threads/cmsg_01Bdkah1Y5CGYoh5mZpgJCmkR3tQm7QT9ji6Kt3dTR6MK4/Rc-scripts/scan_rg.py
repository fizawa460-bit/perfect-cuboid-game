import sys; sys.path.insert(0,'.'); import chainRc as C, epsg
from multiprocessing import Pool
rgs=[1.0,1.05,1.1,1.12,1.14,1.15,1.16,1.18,1.2,1.25]
def f(rg):
    e=epsg.eps0(rg); b,i=C.bound("C''",eps0=e,rg=rg,Cmode=(2.0,2.055543),starts=(C.S,C.DIA)); return rg,e,b,i
if __name__=='__main__':
    with Pool(10) as p:
        for rg,e,b,i in p.map(f,rgs): print("rg=%.3f eps0=%.4f C''=%.4f %s"%(rg,e,b,i),flush=True)
