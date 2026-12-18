import sys,math; sys.path.insert(0,sys.argv[1])
import chainNL as C
from multiprocessing import Pool
E=2.055543
jobs=[]
for fl in ('old','T','T2','T3'):
    for row in ("C''","K_near","C'","cone6"):
        jobs.append((fl,row,0.235,0.005))
jobs+= [('T3',"C''",0.2357,0.005),('T3',"C''",0.235,0.001),('T3',"C''",0.13,0.005)]
def f(j):
    fl,row,eps,h=j
    return j,C.bound(row,eps0=eps,Cmode=(2.0,E),starts=(C.S,C.DIA),floor=fl,h=h)
if __name__=='__main__':
    with Pool(4) as p:
        for j,(b,i) in p.map(f,jobs): print(j,"%.4f"%b,i,flush=True)
