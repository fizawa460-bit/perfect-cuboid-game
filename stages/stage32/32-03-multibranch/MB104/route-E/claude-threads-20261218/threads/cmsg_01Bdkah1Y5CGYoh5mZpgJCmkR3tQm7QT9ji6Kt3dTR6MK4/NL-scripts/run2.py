import sys,math; sys.path.insert(0,sys.argv[1])
import chainNL as C
E=2.055543
for floor in ('old','T','T2','T3'):
    b,i,d=C.bound("C''",eps0=0.235,Cmode=(2.0,E),starts=(C.S,C.DIA),floor=floor,detail=True)
    print(floor,"%.4f"%b,i,"cy=%.3e CB=%.3e fw=%.3e"%(d['cy'],d['CB'],d['fw']),flush=True)
