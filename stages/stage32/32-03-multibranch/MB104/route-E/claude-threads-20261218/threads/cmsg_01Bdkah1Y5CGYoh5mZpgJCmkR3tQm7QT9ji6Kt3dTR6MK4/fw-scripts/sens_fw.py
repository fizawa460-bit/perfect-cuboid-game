# sensitivity of the new chain (a+b+c+FH+FD+Ct, C'') to each floor term -> 0 (not a claim)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo_fw as C
from multiprocessing import Pool
cases=[None,{'fw':0},{'LF':0},{'b1':0},{'b2':0},{'Nlow':0},{'fw':0.5},{'LF':0.5},{'b2':0.5}]
def f(m): return m,C.bound("C''",floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,FH=True,FD=True,Ct=True,mul=m)
if __name__=='__main__':
    with Pool(4) as p:
        for m,(v,i) in p.map(f,cases): print(m,"%.4f"%v,i,flush=True)
    import math
    T=16.35; wf=6/11
    y=C.Dinv(T+0.80)
    print("at T=%.3f: fwFH=%.3e  LF+8pi=%.3e  b1=%.3e  b2(Ct)=%.3e  b2(old)=%.3e"%(T,wf*C.nFH(T,0.80),C.LF(T)+8*math.pi,
          C.bandD(T-C.Rc,T),C.bandD(T-2.0,T),C.bandD(T-C.ELL-C.Rc,T)))
