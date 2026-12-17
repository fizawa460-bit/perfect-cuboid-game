import itertools, math
from fractions import Fraction
# forms ax^2+by^2+cz^2+ 2(d yz + e xz + f xy), matrix [[a,f,e],[f,b,d],[e,d,c]]
def det(a,b,c,d,e,f): return a*b*c+2*d*e*f-a*d*d-b*e*e-c*f*f
N=9
forms=[]
for a in range(1,10):
  for b in range(a,20):
    for c in range(b,40):
      if a*b*c>2*N: continue
      for f in range(-(a//2),a//2+1):
        for e in range(-(a//2),a//2+1):
          for d in range(-(b//2),b//2+1):
            if det(a,b,c,d,e,f)==N: forms.append((a,b,c,d,e,f))
M=120
def theta(F):
    a,b,c,d,e,f=F
    r=[0]*(M+1); B=8
    for x in range(-B,B+1):
      for y in range(-B,B+1):
        for z in range(-B,B+1):
          v=a*x*x+b*y*y+c*z*z+2*(d*y*z+e*x*z+f*x*y)
          if 0<=v<=M: r[v]+=1
    return tuple(r)
th={}
for F in forms:
    t=theta(F)
    th.setdefault(t,F)
ref=theta((1,3,3,0,0,0))
print("classes(det9, distinct theta):",len(th))
for t,F in th.items():
    same_support = all((t[n]>0)==(ref[n]>0) for n in range(M+1))
    print(F, t[:13], "same-support" if same_support else "", "REF" if t==ref else "")
