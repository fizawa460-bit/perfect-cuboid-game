import sys; sys.path.insert(0,'.')
from polyg import *
t=sys.argv[1]; al=int(sys.argv[2]); be=int(sys.argv[4]) if len(sys.argv)>4 else 0
L=load(t); vals=[mul(pw(n,al),pw(d,be)) for n,d in L]
c=polyfrom(vals); tol=Dm(10)**(-(getcontext().prec-30))
ok=True;out=[]
for re,im in c:
    a=rec(re,tol*max(1,abs(re))); b=rec(im,tol*max(1,abs(im)))
    if a is None or b is None: ok=False
    out.append((a,b))
print('recognized',ok)
print('const',out[-1])
