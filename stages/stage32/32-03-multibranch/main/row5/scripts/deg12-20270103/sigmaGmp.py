"""裏返し σ: z->-conj(z) を 70桁で適用（点が寄った脚用）。2027-01-02"""
import sys,os,glob,pickle,numpy as np
import os
sys.argv=['x',os.environ['NDEG'],os.environ['PROF'],'1','3']
src=open('/tmp/fill/last11d.py').read().split("L=S.L")[0]
exec(src)
sys.path.insert(0,'/tmp/fill/mp'); import mpnewton as M
from decimal import Decimal as Dm
allT=set()
for _k in known:
    if _k not in allT: allT|=set(orbit(_k))
missing=allT-set(known)
img=pickle.load(open('/tmp/fill/sigma_%s_img.pkl'%os.environ['PROF'],'rb'))
todo=[t for t in known if t not in img]
log('known',len(known),'missing',len(missing),'todo',len(todo),'distinct images',len(set(img.values())))
SW={0:0,1:1,2:2,3:3,4:5,5:4} if os.environ.get('SIG')=='conj' else {0:0,1:1,2:3,3:2,4:4,5:5}
SG=M.ONE if os.environ.get('SIG')=='conj' else -M.ONE
fixedM=[M.fromc(z) for z in S.fixed]; LM=[M.fromc(z) for z in S.L]
Wm=[(M.fromc(complex(B0[y,0])),M.fromc(complex(B0[y,1]))) for y in range(6)]
def conj(z): return M.C(z.r,-z.i)
def polymul(a,b):
    r=[M.Z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=r[i+j]+x*y
    return r
def moeb(p,T):  # (cz+d)^n P((az+b)/(cz+d))
    a,b,c,d=T; out=[M.Z]*(n+1)
    pw1=[[M.ONE]]; pw2=[[M.ONE]]
    for i in range(n): pw1.append(polymul(pw1[-1],[b,a])); pw2.append(polymul(pw2[-1],[d,c]))
    for i in range(n+1):
        t=polymul(pw1[i],pw2[n-i])
        for k in range(n+1): out[k]=out[k]+p[i]*t[k]
    return out
def frameM(p):
    # M=[[p0,p1],[1,1]] scaled so that M(1,1)... same as frame(): Mt*lm where Mt lm = (p2,1)
    det=p[0]-p[1]; lm0=(p[2]-p[1])/det; lm1=(p[0]-p[2])/det
    return [[p[0]*lm0,p[1]*lm1],[lm0,lm1]]
def mm(A,B): return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def inv2(A):
    det=A[0][0]*A[1][1]-A[0][1]*A[1][0]; return [[A[1][1]/det,-A[0][1]/det],[-A[1][0]/det,A[0][0]/det]]
out=[]
rng=np.random.default_rng(7)
for t in todo:
    uq=known[t][1]; u=[M.fromstr(a,b) for a,b in uq]
    p=u[:n+1]; q=u[n+1:2*n+2]; cc=fixedM+u[2*n+2:]
    sgn=[M.ONE if (i%2==0 or os.environ.get('SIG')=='conj') else -M.ONE for i in range(n+1)]
    p2=[SG*(conj(p[i])*sgn[i]) for i in range(n+1)]; q2=[conj(q[i])*sgn[i] for i in range(n+1)]
    c2=[SG*conj(z) for z in cc]; lab2=[SW[int(y)] for y in ys]
    c2d=np.array([complex(float(z.r),float(z.i)) for z in c2])
    best=None
    for trial in range(200):
        idx=[];used=set()
        for y in ys:
            cand=[k for k in range(len(c2)) if lab2[k]==y and k not in used]
            k=cand[0] if trial==0 else cand[rng.integers(len(cand))]; used.add(k); idx.append(k)
        cs=c2d[idx]
        try: T=frame(cs[:3])@np.linalg.inv(frame(S.fixed)); Ti=np.linalg.inv(T)
        except Exception: continue
        cn=(Ti[0,0]*cs+Ti[0,1])/(Ti[1,0]*cs+Ti[1,1]); Dd=np.abs(cn[:,None]-cn[None]); np.fill_diagonal(Dd,np.inf)
        sc=max(1,np.abs(cn).max())/Dd.min()
        if best is None or sc<best[0]: best=(sc,idx)
    idx=best[1]; cs=[c2[k] for k in idx]
    T=mm(frameM(cs[:3]),inv2(frameM(fixedM))); Ti=inv2(T)
    cnew=[(Ti[0][0]*z+Ti[0][1])/(Ti[1][0]*z+Ti[1][1]) for z in cs]
    P2=moeb(p2,(T[0][0],T[0][1],T[1][0],T[1][1])); Q2=moeb(q2,(T[0][0],T[0][1],T[1][0],T[1][1]))
    xx=P2+Q2; s_=M.Z
    for i in range(2*n+2): s_=s_+xx[i]*LM[i]
    xx=[z/s_ for z in xx]
    v=xx+cnew[3:]
    try: v,nd=M.newton(v,n,ys,fixedM,LM,Wm,its=20)
    except Exception as e: log('newton err',e); continue
    if nd>Dm('1e-40'): log('no converge',float(nd)); continue
    vq=[tuple(z.s(36).split()) for z in v]
    tt,msg=qtuple(vq,n=n,prof=prof)
    if tt is None:
        src2=open('/tmp/fill/qmonow.py').read().split('if __name__')[0].replace("/tmp/fill/q/qmono'","/tmp/fill/q/qmono2'"); g2={}; exec(src2,g2); tt,msg=g2['qtuple'](vq,n=n,prof=prof)
    st='missing!' if tt in missing else ('known' if tt in known else 'other')
    log('todo',todo.index(t),'scale %.1e'%best[0],'->',st,'fixed' if tt==t else '')
    img[t]=tt
    if tt in missing:
        odd=M.oddpoints(v,n,ys,fixedM,Wm,[2,3,4,5]); oddq={y:([tuple(z.s(36).split()) for z in odd[y]],0) for y in [2,3,4,5]}
        vd=np.array([complex(float(z.r),float(z.i)) for z in v])
        missing.discard(tt); known[tt]=(vd,vq,oddq); save(tt,vd,vq,oddq,('sigma-mp',t)); log('  saved; missing left',len(missing))
pickle.dump(img,open('/tmp/fill/sigma_%s_img3.pkl'%os.environ['PROF'],'wb'))
log('done; images',len(img),'distinct',len(set(img.values())),'missing left',len(missing),'sigma-fixed',sum(1 for a,b in img.items() if a==b))
