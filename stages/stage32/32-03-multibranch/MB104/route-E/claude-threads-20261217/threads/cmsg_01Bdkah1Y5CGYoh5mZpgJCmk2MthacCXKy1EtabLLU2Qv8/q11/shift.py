import pickle,sys
from fractions import Fraction as Fr
sys.argv=[sys.argv[0]]
exec(open('nres.py').read().split("d=pickle.load")[0])
P=pickle.load(open('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/q10/iotaq0211.pkl','rb'))
def asc(desc): return [Fr(x) for x in desc[::-1]]
def mul(a,b):
    c=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def graeffe(a):  # roots squared
    am=[x*(-1)**i for i,x in enumerate(a)]
    c=mul(a,am); return [c[2*i]*(-1)**(len(a)-1) for i in range((len(c)+1)//2)]
def scale(a,lam): # roots multiplied by lam: p(x/lam)
    return [x/Fr(lam)**i for i,x in enumerate(a)]
def shift(a,c): # roots minus c: p(x+c)
    n=len(a)-1; out=[Fr(0)]*(n+1)
    from math import comb
    for i,x in enumerate(a):
        for k in range(i+1): out[k]+=x*comb(i,k)*Fr(c)**(i-k)
    return out
def polygon(a,p,lab):
    pts=[(i,v(a[i],p)) for i in range(len(a)) if a[i]!=0]
    h=hull(pts); res=[]
    for (x1,y1),(x2,y2) in zip(h,h[1:]):
        res.append((str(-Fr(y2-y1,x2-x1)),x2-x1))
    print(lab,res)
d=asc(P['d']); s=asc(P['s'])
d2=graeffe(d)
polygon(d2,5,'d^2')
e=shift(scale(d2,Fr(5)**7),1); polygon(e,5,'d^2*5^7-1')
e2=shift(scale(d2,Fr(5)**7),-1); polygon(e2,5,'d^2*5^7+1')
t=shift(scale(s,125),1); polygon(t,5,'s*125-1')
polygon(shift(scale(s,125),-1),5,'s*125+1')
pickle.dump({'d':d,'s':s},open('ds.pkl','wb'))
