import sys; sys.path.insert(0,'.'); import chainRc as C
from multiprocessing import Pool
B=dict(eps0=0.235,Cmode=(2.0,2.055543),starts=(C.S,C.DIA))
jobs=[("base",{}),("Rcd=0",dict(Rcd=0.0)),("Rct=0",dict(Rct=0.0)),("both0",dict(Rcd=0.0,Rct=0.0)),
("dRf+0.25",dict(dRf=0.25)),("dRf+0.5",dict(dRf=0.5)),("eps.3",dict(eps0=0.3)),("eps.4",dict(eps0=0.4)),
("rg1.1 eps.3357",dict(rg=1.1,eps0=0.3357)),("rg1.2 eps.4357",dict(rg=1.2,eps0=0.4357))]
def f(j):
    lab,kw=j; d=dict(B); d.update(kw); b,i=C.bound("C''",**d); return lab,b,i
if __name__=='__main__':
    with Pool(8) as p:
        for lab,b,i in p.map(f,jobs): print("%-18s %.4f %s"%(lab,b,i),flush=True)
