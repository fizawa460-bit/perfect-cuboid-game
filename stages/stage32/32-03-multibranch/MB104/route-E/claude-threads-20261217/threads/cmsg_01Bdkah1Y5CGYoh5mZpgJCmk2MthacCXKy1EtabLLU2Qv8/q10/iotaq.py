import pickle,sys
sys.path.insert(0,'/home/user/q10')
from decimal import Decimal as Dm, getcontext
getcontext().prec=1300
from fractions import Fraction as Fr
d=pickle.load(open('full0211_1300.pkl','rb'))
lay=pickle.load(open('layer0211.pkl','rb')); io=pickle.load(open('iota0211.pkl','rb'))
def C(a,b): return (Dm(a),Dm(b))
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def div(x,y):
    n=y[0]*y[0]+y[1]*y[1]; return ((x[0]*y[0]+x[1]*y[1])/n,(x[1]*y[0]-x[0]*y[1])/n)
a0=[C(*z[0]) for z in d]; b0=[C(*z[2]) for z in d]
# check iota formula
for k in range(40):
    t=div(mul(mul(b0[k],b0[k]),b0[k]),mul(mul(a0[k],a0[k]),mul(a0[k],a0[k])))
    j=io[k]; e=abs(float(t[0]-a0[j][0]))+abs(float(t[1]-a0[j][1]))
    if e>1e-100: print('iota mismatch',k,j,e); break
else: print('iota formula ok on all 40')
S=[];D=[]
done=set()
for k in range(40):
    if lay[k]!=32 or k in done: continue
    j=io[k]; done|={k,j}
    S.append(add(a0[k],a0[j])); dd=sub(a0[k],a0[j]); D.append(mul(dd,dd))
def poly(rs):
    c=[(Dm(1),Dm(0))]
    for r in rs:
        c=[sub(c[i] if i<len(c) else (Dm(0),Dm(0)), mul(r,c[i-1]) if i>=1 else (Dm(0),Dm(0))) for i in range(len(c)+1)]
    return c
def rat(x):
    f=Fr(str(x)).limit_denominator(10**500)
    assert abs(Dm(f.numerator)/Dm(f.denominator)-x)<Dm(10)**-1000*(1+abs(x)), x
    return f
out={}
for name,R in (('s',S),('d',D)):
    c=poly(R)
    print(name,len(R),'max imag',float(max(abs(v[1]) for v in c)))
    out[name]=[rat(v[0]) for v in c]
pickle.dump(out,open('iotaq0211.pkl','wb'))
