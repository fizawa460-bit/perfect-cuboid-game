from fractions import Fraction as Fr
import sys
# variables a,b,c0,c1,s0,s1
def P(d): return {tuple(k):Fr(v) for k,v in d}
def mul(A,B):
    C={}
    for k1,x in A.items():
        for k2,y in B.items():
            k=tuple(u+v for u,v in zip(k1,k2));C[k]=C.get(k,0)+x*y
    return {k:v for k,v in C.items() if v}
def m(i=0,j=0,k=0,l=0,mm=0,o=0): return (i,j,k,l,mm,o)
one={m():Fr(1)}
fT={m(k=1):Fr(2),m(l=1):Fr(2)}
fR3={m(i=1):Fr(1,3),m(j=1):Fr(-1,3)}
fR5={m(i=2):Fr(1,10),m(i=1,j=1):Fr(-1,5),m(j=2):Fr(1,10),m(i=1):Fr(-1,10),m(j=1):Fr(-1,10),m(k=1):Fr(-2,15),m(l=1):Fr(2,15)}
fR2={m(j=1):Fr(1),m(i=1):Fr(-1)}
fR4={m(i=2):Fr(-1,6),m(i=1,j=1):Fr(1,3),m(j=2):Fr(-1,6),m(i=1):Fr(1,6),m(j=1):Fr(1,6),m(k=1):Fr(-2,3),m(l=1):Fr(2,3)}
w2_1={m(k=1):Fr(4),m(l=1):Fr(4),m(i=1):Fr(3),m(j=1):Fr(-3)}
w2_0={m(k=1):Fr(4),m(l=1):Fr(4),m(i=1):Fr(-1),m(j=1):Fr(1)}
def D22(core):
    if core==1:
        L=[((0,0,0,0,0,1),-12),((0,0,0,0,1,0),-12),((0,0,0,1,0,0),18),((0,0,0,2,0,0),8),((0,0,1,0,0,0),-18),((0,0,1,1,0,0),16),((0,0,2,0,0,0),8),((0,1,0,0,0,0),Fr(-13,2)),((0,1,0,1,0,0),-12),((0,1,1,0,0,0),-12),((0,2,0,0,0,0),Fr(13,2)),((1,0,0,0,0,0),Fr(-13,2)),((1,0,0,1,0,0),12),((1,0,1,0,0,0),12),((1,1,0,0,0,0),-5),((2,0,0,0,0,0),Fr(13,2))]
    else:
        L=[((0,0,0,0,0,1),-12),((0,0,0,0,1,0),-12),((0,0,0,1,0,0),-6),((0,0,0,2,0,0),8),((0,0,1,0,0,0),6),((0,0,1,1,0,0),16),((0,0,2,0,0,0),8),((0,1,0,0,0,0),Fr(-5,2)),((0,1,0,1,0,0),4),((0,1,1,0,0,0),4),((0,2,0,0,0,0),Fr(5,2)),((1,0,0,0,0,0),Fr(-5,2)),((1,0,0,1,0,0),-4),((1,0,1,0,0,0),-4),((1,1,0,0,0,0),3),((2,0,0,0,0,0),Fr(5,2))]
    return P(L)
TT=mul(fT,fT)
polys={1:[one,mul(fR5,D22(1)),mul(fR3,w2_1),D22(1),mul(fR5,TT),mul(fR3,fT),TT],
       0:[one,mul(fR4,D22(0)),mul(fR2,w2_0),D22(0),fR4,mul(fR4,TT),mul(fR2,fT),TT]}
for core,L in polys.items():
    with open('poly%d.txt'%core,'w') as fh:
        fh.write('%d\n'%len(L))
        for p in L:
            fh.write('%d\n'%len(p))
            for k,v in p.items(): fh.write('%d %d %s\n'%(v.numerator,v.denominator,' '.join(map(str,k))))
    print(core,[len(p) for p in L],max(max(k) for p in L for k in p))
