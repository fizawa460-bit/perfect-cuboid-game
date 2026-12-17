import math, itertools
import indep as I
# (a) direct-term integral vs closed form
def simpson(f,a,b,n=4000):
    h=(b-a)/n; return h/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))
T=27.0
for S in (1.0,5.0,15.0,20.0):
    num = I.K1*simpson(lambda u: 2*I.BETA*math.exp(-(T-u-1))*math.cosh(S-u),0,S)
    print("direct S=%.0f  numeric %.6e closed %.6e" % (S,num,I.direct_cf(T,S)))
# (b) monotonicity of 2 sinh(E(L)/2)/sinh L on (0, 30]
vals=[]
for i in range(1,30001):
    Lm=i*0.001; E=I.direct_cf(30.0,Lm); vals.append(2*math.sinh(E/2)/math.sinh(Lm))
print("monotone on (0,30]:", all(vals[i+1]>vals[i] for i in range(len(vals)-1)))
# (c) octahedral rotation group: #sigma in S16 with sigma x = y
import numpy as np
mats=[]
for perm in itertools.permutations(range(3)):
    for signs in itertools.product((1,-1),repeat=3):
        M=np.zeros((3,3),int)
        for i,j in enumerate(perm): M[j,i]=signs[i]
        if round(np.linalg.det(M))==1: mats.append(M)
assert len(mats)==24
def axisperm(M): return tuple(int(np.nonzero(M[:,i])[0][0]) for i in range(3))
def is3cycle(p): return all(p[i]!=i for i in range(3))
S16=[M for M in mats if not is3cycle(axisperm(M))]
print("|S16|",len(S16))
verts=[s*np.eye(3,dtype=int)[i] for i in range(3) for s in (1,-1)]
res=set()
for x in verts:
    for y in verts:
        n=sum(1 for M in S16 if (M@x==y).all()); same=(np.nonzero(x)[0][0]==np.nonzero(y)[0][0])
        res.add((same,n))
print("(same axis, count in S16):",sorted(res))
# (d) margin geometry: distances from a vertex to edge midpoint / face centre, edge midpoint to face centre
L=I.L
print("l/2=%.4f circumradius=%.4f inradius=%.4f" % (L/2, math.acosh(1/math.tan(math.pi/3)/math.tan(math.pi/8)), math.acosh(math.cos(math.pi/8)/math.sin(math.pi/3))))
# (e) validity at T*
for T in (26.4,26.48):
    print(T, I.geo(T,True))
