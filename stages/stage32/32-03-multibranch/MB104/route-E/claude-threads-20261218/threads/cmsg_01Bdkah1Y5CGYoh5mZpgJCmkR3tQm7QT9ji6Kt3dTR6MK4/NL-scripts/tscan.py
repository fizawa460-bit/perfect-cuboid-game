import sys,math; sys.path.insert(0,sys.argv[1])
import chainNL as C
from multiprocessing import Pool
E={1.8:1.851011,1.9:1.979901,2.0:2.056102,2.1:2.083728,2.2:2.083923}
def f(t):
    return t,C.bound("C''",eps0=0.235,Cmode=(t,E[t]),starts=(C.S,C.DIA),floor='T2')
if __name__=='__main__':
    with Pool(5) as p:
        for t,(b,i) in p.map(f,sorted(E)): print("t=%.1f e=%.6f C''=%.4f"%(t,E[t],b),i,flush=True)
