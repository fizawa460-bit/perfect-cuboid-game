from hurw import *
import sys
p=int(sys.argv[1]); a=int(sys.argv[2]); m=(p-1)//2; b=m-a
c0=cls([2]*m+[1]); ca=cls([2]*a+[1]*(p-2*a)); cb=cls([2]*b+[1]*(p-2*b))
t=T((c0,c0,ca,ca,cb,cb)); print("all",p,a,b,t//factorial(p))
