import sys,math; sys.path.insert(0,sys.argv[1])
import chainNL as C
from multiprocessing import Pool
cases=[{},{'fw':0},{'Nlow':0},{'b1':0},{'b2':0},{'LF':0},{'b1':0,'b2':0,'LF':0},{'b1':0,'b2':0,'LF':0,'fw':0,'Nlow':0}]
def f(m): return m,C.bound("C''",eps0=0.235,Cmode=(2.0,2.055543),starts=(C.S,C.DIA),floor='T3',mul=m)
if __name__=='__main__':
    with Pool(4) as p:
        for m,(b,i) in p.map(f,cases): print(m,"%.4f"%b,i,flush=True)
