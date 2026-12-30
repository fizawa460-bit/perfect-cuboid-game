# 脚の指紋: L0 の6点の 4点部分集合の j（15個）と、α の二重点 d と L0 の3点の j（20個）を並べたもの（メビウス不変）。
# 判定は run6.py と同じ complement_test。使い方: python3 fpx.py 'GLOB' out.pkl
import numpy as np, sys, pickle, glob, os, itertools
sys.path.insert(0,'/tmp/g2')
import refine as RF
from periods import complement_test
R1, R2 = 0.3137 + 0.2718j, -0.5772 + 1.4142j
PAIRS=[(0,1),(2,3),(4,5)]
def jl(a,b,c,d):
    l=((a-c)*(b-d))/((a-d)*(b-c))
    return 256*(l*l-l+1)**3/(l*l*(l-1)**2)
res=[]
for f in sorted(glob.glob(sys.argv[1])):
    d=pickle.load(open(f,'rb')); n=d['n']; prof=d['prof']
    for pi,pr in enumerate(PAIRS):
        if prof[pr[0]]+prof[pr[1]]!=1: continue
        others=[y for y in range(6) if y not in pr]
        for ci,(x,an,au) in enumerate(d['covers']):
            crit=[];ysl=[]
            for y in range(6):
                for c in an[y][1]: crit.append(c); ysl.append(y)
            try: a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
            except Exception: rs_=1.0
            if not (rs_<1e-16): res.append((os.path.basename(f),ci,None,None,'refine_bad')); continue
            mobL=lambda z: complex((z-R1)/(z-R2))
            W=[mobL(RF.polish_root(a_,b_,y,z)) for y in others for z in an[y][0]]
            ydb=pr[0] if an[pr[0]][1] else pr[1]; kd=[k for k in range(len(ysl)) if ysl[k]==ydb][0]
            dd=mobL(cr_[kd])
            j15=sorted((jl(*s) for s in itertools.combinations(W,4)),key=lambda z:(round(z.real,4),round(z.imag,4)))
            j20=sorted((jl(dd,*s) for s in itertools.combinations(W,3)),key=lambda z:(round(z.real,4),round(z.imag,4)))
            r=complement_test(np.array(W),dd,D=1,N=6000)
            res.append((os.path.basename(f),ci,np.array(j15),np.array(j20),r))
pickle.dump(res,open(sys.argv[2],'wb'))
print('covers',len(res))
