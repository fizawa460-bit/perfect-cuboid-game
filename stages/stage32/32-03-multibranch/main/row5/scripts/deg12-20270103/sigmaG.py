"""σ: z -> -conj(z) は分岐値 {0,∞,1,-1,i,-i} を保ち、印2と3を入れ替える（他は固定）。形 0,1,5,5,5,4 は 2,3 で対称なので、
被覆の集合に作用する。既知の脚の σ 像の組（タプル）を計算し、欠けている7本が σ 像かを調べる。2027-01-02"""
import sys,os,glob,pickle,numpy as np
import os
sys.argv=['x',os.environ['NDEG'],os.environ['PROF'],'1','3']
src=open('/tmp/fill/last11d.py').read().split("L=S.L")[0]
exec(src)
allT=set()
for _k in known:
    if _k not in allT: allT|=set(orbit(_k)); missing=allT-set(known)
log('known',len(known),'missing',len(missing))
SW={0:0,1:1,2:2,3:3,4:5,5:4} if os.environ.get('SIG')=='conj' else {0:0,1:1,2:3,3:2,4:4,5:5}
SGN=1.0 if os.environ.get('SIG')=='conj' else -1.0
def sigma_u(u,trial,rng):
    p,q,cc=S.unpack(u[None]); p,q,cc=p[0],q[0],cc[0]
    sg=SGN**np.arange(n+1)
    p2=SGN*np.conj(p)*sg; q2=np.conj(q)*sg; c2=SGN*np.conj(cc); lab2=np.array([SW[int(y)] for y in ys])
    idx=[];used=set()
    for y in ys:
        cand=[k for k in range(len(c2)) if lab2[k]==y and k not in used]
        k=cand[0] if trial==0 else cand[rng.integers(len(cand))]; used.add(k); idx.append(k)
    cs=c2[idx]; T=frame(cs[:3])@np.linalg.inv(frame(S.fixed)); Ti=np.linalg.inv(T)
    cnew=(Ti[0,0]*cs+Ti[0,1])/(Ti[1,0]*cs+Ti[1,1])
    P2,Q2=_seed.moebius_poly(p2,T,n),_seed.moebius_poly(q2,T,n); xx=np.concatenate([P2,Q2]); xx=xx/(xx@S.L)
    v=np.concatenate([xx,cnew[3:]])
    for _ in range(6):
        F,J,_=S.FJ(v[None],B0[None]); v=v-np.linalg.solve(J[0],F[0])
    return v
rng=np.random.default_rng(5)
keys=list(known); cand=[]
for t in keys:
    for trial in range(3):
        try: cand.append((t,sigma_u(known[t][0],trial,rng))); break
        except Exception: pass
log('sigma candidates',len(cand))
res=par_qrun([v for _,v in cand],[B0])
img={}; bad=0
log('qrun done')
def _tq(r): return tup_quad(r[3]) if r and r[0] else None
with cfu.ThreadPoolExecutor(4) as ex: tts=list(ex.map(_tq,res))
log('tuples done')
for (t,v),r,tt in zip(cand,res,tts):
    if tt is None: bad+=1; continue
    img[t]=tt
    if tt in missing:
        log('MISSING HIT', 'from', keys.index(t)); missing.discard(tt); known[tt]=(r[2],r[3],r[4]); save(tt,r[2],r[3],r[4],('sigma',t))
log('qrun fail',bad,'images',len(img),'in orbit',sum(1 for x in img.values() if x in allT),'fixed',sum(1 for a,b in img.items() if a==b),'missing left',len(missing))
pickle.dump(img,open('/tmp/fill/sigma_%s_img.pkl'%os.environ['PROF'],'wb'))
