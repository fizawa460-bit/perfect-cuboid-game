import pickle,sys
from decimal import Decimal as Dm, getcontext
getcontext().prec=1300
from fractions import Fraction as Fr
Q='/home/user/q10/'
d=pickle.load(open(Q+'full0211_1300.pkl','rb'))
lay=pickle.load(open(Q+'layer0211.pkl','rb')); io=pickle.load(open(Q+'iota0211.pkl','rb'))
C=lambda a,b:(Dm(a),Dm(b))
mul=lambda x,y:(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
add=lambda x,y:(x[0]+y[0],x[1]+y[1]); sub=lambda x,y:(x[0]-y[0],x[1]-y[1])
def div(x,y):
    n=y[0]*y[0]+y[1]*y[1]; return ((x[0]*y[0]+x[1]*y[1])/n,(x[1]*y[0]-x[0]*y[1])/n)
sc=lambda k,x:(k*x[0],k*x[1])
a0=[C(*z[0]) for z in d]
pairs=[];done=set()
for k in range(40):
    if lay[k]!=32 or k in done: continue
    j=io[k]; done|={k,j}; pairs.append((k,j))
one=(Dm(1),Dm(0))
vals={}
for k,j in pairs:
    s=add(a0[k],a0[j]); dd=sub(a0[k],a0[j]); D=mul(dd,dd)
    X=sub(sc(Dm(125),s),one); Y=sub(sc(Dm(5)**7,mul(D,D)),one)
    vals.setdefault('XoverY',[]).append(div(X,Y))
    vals.setdefault('Dover_s2',[]).append(div(D,mul(s,s)))   # v = -7/2+6 = 5/2
def poly(rs):
    c=[one]
    for r in rs:
        c=[sub(c[i] if i<len(c) else (Dm(0),Dm(0)), mul(r,c[i-1]) if i>=1 else (Dm(0),Dm(0))) for i in range(len(c)+1)]
    return c
def rat(x):
    f=Fr(str(x)).limit_denominator(10**550)
    err=abs(Dm(f.numerator)/Dm(f.denominator)-x)
    return f,err
out={}
for name,R in vals.items():
    c=poly(R); worst=0; co=[]
    for z in c:
        f,e=rat(z[0]); co.append(f); worst=max(worst,float(e/(1+abs(z[0]))))
    print(name,'maximag',float(max(abs(z[1]) for z in c)),'worst rel err',worst, 'max den digits',max(len(str(f.denominator)) for f in co))
    out[name]=co
pickle.dump(out,open('mix.pkl','wb'))
