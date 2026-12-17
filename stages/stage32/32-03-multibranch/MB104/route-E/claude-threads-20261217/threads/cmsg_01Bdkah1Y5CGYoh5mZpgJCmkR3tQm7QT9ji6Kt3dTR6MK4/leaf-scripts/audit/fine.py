import chain_ind as C, sys
d=float(sys.argv[1]); st=float(sys.argv[2])
print("d=%g step=%g  K''+island cone2: %.3f (T*=%.2f)"%((d,st)+C.bound(9,5.5,C.K2,step=st,Tlo=24.5,Thi=26.5,d=d)),flush=True)
print("d=%g step=%g  K''+island cone6: %.3f (T*=%.2f)"%((d,st)+C.bound(7,5.5,C.K2,step=st,Tlo=24.5,Thi=26.5,d=d,wC=6/11)),flush=True)
