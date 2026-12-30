import numpy as np, sys, pickle, itertools
sys.path.insert(0,'/tmp/g2')
import refine as RF
R1,R2=0.3137+0.2718j,-0.5772+1.4142j
S='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2'
def uinv(W):
    s=0
    for a,b,c,d in itertools.combinations(W,4):
        lam=((a-c)*(b-d))/((a-d)*(b-c))
        jl=256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2)
        s+=1/jl
    return s
def wd(x,an,n=10):
    crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    mobL=lambda z: complex((z-R1)/(z-R2))
    W=[mobL(RF.polish_root(a_,b_,y,z)) for y in [2,3,4,5] for z in an[y][0]]
    return W
b=sys.argv[1]
A=pickle.load(open(S+'/covers10/'+b,'rb')); fp=pickle.load(open('/tmp/g2/fp10.pkl','rb'))[b]
us=[]
for x,an,au in A['covers']:
    try: us.append(uinv(wd(x,an)))
    except Exception: us.append(None)
pickle.dump(us,open('/tmp/g2/ufp_'+b,'wb'))
pts=[(u,j) for u,j in zip(us,fp) if u is not None and j is not None and np.isfinite(j)]
for tol in (1e-9,1e-7,1e-5,1e-3):
    cl=[]
    for u,j in pts:
        if not any(abs(u-c)<=tol*max(1,abs(c)) for c in cl): cl.append(u)
    print(b,'U-inv tol',tol,len(cl))
