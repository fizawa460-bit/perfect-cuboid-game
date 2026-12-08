import clusters2 as C, pickle, sys
from fractions import Fraction as Fr
P=C.P
fn=sys.argv[1]; p=int(sys.argv[2])
D=pickle.load(open(fn,'rb')); degfull=D['degW']+(D['degW']%2)
for K,facs in C.prep2(D['W'],D['m'],p,degfull):
    pr=C.profiles2(K,facs)
    degs=[len(f)-1 for f in facs]; m=len(degs)
    print('Kp deg',K.d,'local factor degrees',degs)
    for j in range(m):
        allv=sorted(v for k in range(m) for v in pr[(j,k)])
        print(' factor',j,'dist profile', [str(v) for v in allv])
