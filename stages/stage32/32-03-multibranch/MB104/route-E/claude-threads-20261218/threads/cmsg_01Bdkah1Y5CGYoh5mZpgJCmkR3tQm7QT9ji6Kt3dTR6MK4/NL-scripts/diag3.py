import sys,math; sys.path.insert(0,sys.argv[1])
import chainNL as C
pi=math.pi
b,i,d=C.bound("C''",eps0=0.235,Cmode=(2.0,2.055543),starts=(C.S,C.DIA),floor='T3',detail=True)
T=d['T']; print(b,i)
print("B=%.3e: fw %.3e | 1.5/pi*y1c %.3e | cy %.3e | (1+wC)CB %.3e"%(d['B'],d['fw'],1.5/pi*d['y1'][1],d['cy'],(1+2/11)*d['CB']))
print("A=%.4e: 1.5/pi*y1a %.4e (1+wC)CA %.4e ; 5.5A=%.3f"%(d['A'],1.5/pi*d['y1'][0],(1+2/11)*d['CA'],5.5*d['A']))
print("fw parts nv(0,L)=%.3e  (6/11) nv(L,T)=%.3e ; Nlow=%.3e fL=%.3e"%(C.nv(0,C.L),6/11*C.nv(C.L,T),d['Nlow'],d['fL']))
print("cy parts: 1.5/pi*LF(T)=%.3e 1.5/pi*band1=%.3e"%(1.5/pi*C.LF(T),1.5/pi*C.band(C.Dinv(T-C.Rc),C.Dinv(T))))
print("CB parts: band2/e=%.3e LF/e=%.3e"%(C.band(C.Dinv(T-C.L-C.Rc),C.Dinv(T))/2.055543,C.LF(T)/2.055543))
