# measure coefficient sensitivity to a perturbation of L0 points of size delta (random directions), on polished legs
import pickle,subprocess,random,json,sys,os
from decimal import Decimal as Dm,getcontext
getcontext().prec=50
os.environ['QT']='./qpolish'
src=open('polish.py').read(); exec(src.split("if __name__=='__main__':")[0]); exec(src.split("print(f,e if e else")[1].split('\n',1)[1])
from jtest import chain
def co(ch):
    o=subprocess.run(['./per'],input=' '.join(a+' '+b for a,b in ch),capture_output=True,text=True).stdout.split()
    return [Dm(x) for x in o[1:9]]
random.seed(5)
for f in sys.argv[1:]:
    d=pickle.load(open(D+f,'rb')); r,e=polish(d)
    if e: print(f,e); continue
    L=[pt for y in (2,3,4,5) for pt in r['odd'][y][0]]; ch=chain(L); c0=co(ch)
    import itertools
    Lc=[complex(float(a),float(b)) for a,b in ch]; eps=min(abs(x-y) for x,y in itertools.combinations(Lc,2))
    worst=0
    for t in range(3):
        delta=Dm('1e-20')
        ch2=[(str(Dm(a)+delta*Dm(random.uniform(-1,1))),str(Dm(b)+delta*Dm(random.uniform(-1,1)))) for a,b in ch]
        c1=co(ch2); worst=max(worst,float(max(abs(x-y) for x,y in zip(c0,c1))))
    print(f,'eps %.1e'%eps,'dcoef per 1e-20 shift %.1e'%worst,'-> C=dcoef*eps/delta = %.2f'%(worst*eps/1e-20))
