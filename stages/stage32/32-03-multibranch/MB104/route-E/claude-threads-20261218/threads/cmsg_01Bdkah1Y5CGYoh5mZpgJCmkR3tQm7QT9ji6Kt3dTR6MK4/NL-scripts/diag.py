import sys,math; sys.path.insert(0,sys.argv[1])
import chainNL as C
E=2.055543
for floor in ('old','T'):
  b,i,d=C.bound("C''",eps0=0.235,Cmode=(2.0,E),starts=(C.S,C.DIA),floor=floor,detail=True)
  T=d['T']; T0=T-C.Rc
  print(floor,"%.4f"%b,i)
  print("  A=%.4e B=%.4e cy=%.3e fw=%.3e fL=%.3e NL=%.3e Nlow=%.3e CA=%.3e CB=%.3e y1=%s"%(d['A'],d['B'],d['cy'],d['fw'],d['fL'],d['NL'],d['Nlow'],d['CA'],d['CB'],d['y1']))
  print("  pieces at T*: 1.5*NL=%.3e  1.5/pi*sig*LF(T0)=%.3e  1.5/pi*sig*LF(T)=%.3e  1.5/pi*band(T-Rc,T)=%.3e"%(
      1.5*d['NL'],1.5/math.pi*C.SIG*C.LF(T0),1.5/math.pi*C.SIG*C.LF(T),1.5/math.pi*C.band(C.Dinv(T-C.Rc),C.Dinv(T))))
