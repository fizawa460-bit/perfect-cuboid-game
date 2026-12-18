import sys,math; sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else '.')
import chainNL as C
E=2.055543
for floor in ('old','T'):
  for row in ("C''","K_near","C'","cone6"):
    b,i=C.bound(row,eps0=0.235,Cmode=(2.0,E),starts=(C.S,C.DIA),floor=floor)
    print(floor,row,"%.4f"%b,i,flush=True)
