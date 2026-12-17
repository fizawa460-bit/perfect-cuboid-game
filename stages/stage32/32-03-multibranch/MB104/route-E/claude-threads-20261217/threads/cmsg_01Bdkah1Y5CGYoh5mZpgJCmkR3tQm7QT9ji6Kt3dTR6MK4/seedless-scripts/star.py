# geometry of the {3,8} star (triangles with angles pi/4), hyperboloid model
import math, itertools
a=math.pi/4
L=math.acosh((math.cos(a)+math.cos(a)**2)/math.sin(a)**2)
print("l_min",L)
def pt(r,th): return (math.cosh(r),math.sinh(r)*math.cos(th),math.sinh(r)*math.sin(th))
def mink(x,y): return x[0]*y[0]-x[1]*y[1]-x[2]*y[2]
def d(x,y): return math.acosh(max(1,mink(x,y)))
def mid(x,y):
    s=[x[i]+y[i] for i in range(3)]; n=math.sqrt(mink(s,s)); return [c/n for c in s]
# vertices of tiling near origin: generate via rotations by pi/4 about vertices (Lorentz matrices)
import numpy as np
def boost(r):
    c,s=math.cosh(r),math.sinh(r); return np.array([[c,s,0],[s,c,0],[0,0,1]])
def rot(t):
    c,s=math.cos(t),math.sin(t); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
R0=rot(a)                      # rotation about b=origin
B=boost(L); Binv=boost(-L)
R1=B@R0@Binv                   # rotation about u0
gens=[R0,R1]
o=np.array([1.,0,0])
verts=[o]; seen={tuple(np.round(o,6))}
frontier=[np.eye(3)]
for depth in range(9):
    nf=[]
    for M in frontier:
        for g in gens:
            N=M@g
            v=N@o
            if v[0]>math.cosh(4.5): continue
            key=tuple(np.round(v,6))
            nf.append(N)
            if key not in seen: seen.add(key); verts.append(v)
    # dedupe frontier by image of two points
    ded={}
    for N in nf:
        k=tuple(np.round((N@np.array([math.cosh(.3),math.sinh(.3),0])),6))+tuple(np.round(N@o,6))
        ded[k]=N
    frontier=list(ded.values())
print("vertices within r<4.5:",len(verts))
u=[pt(L,i*a) for i in range(8)]
for k in range(1,5):
    m=mid(u[0],u[k]); dm=min(d(m,v) for v in verts)
    print("k",k,"d(u0,uk)=%.4f"%d(u[0],u[k]),"dist(b,mid)=%.4f"%d(m,(1,0,0)),"min dist mid->vertex=%.4f"%dm)
print("2h",2*math.asinh(math.sinh(L)*math.sin(3*a/2)) if False else "")
print("l0=2*acosh(1+sqrt2)=",2*math.acosh(1+math.sqrt(2)), "2*l_min=",2*L)
