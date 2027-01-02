# Certify every cover found by mono.py for one tuple with the fixed-point Krawczyk (certx.certify, rho=1e-40),
# prove distinctness (fingerprint disks pairwise disjoint) and completeness (count == class count), reduce modulo
# the tuple's stabilizer in OCT x conj, and write the simple points of the representatives for gapx.
import sys, pickle, time, itertools, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624'); sys.path.insert(0,'/tmp/gg2/fork_gap624b')
INP=sys.argv[1]; TAG=sys.argv[2]
cx=open('/tmp/gg2/fork_gap624b/certx.py').read().split("if __name__=='__main__':")[0]
sys.argv=['certx.py','6','0']; h={}; exec(compile(cx,'certx_part','exec'),h)
D=h['D']; gc=h['g']; X=h['X']
cs=open('/tmp/gg2/fork_gap624/covers6.py').read()
blk=cs[cs.index('Bv=[0,np.inf'):cs.index('def act(')]
ge={'np':np}; exec(blk,ge); elems=ge['elems']
def act(p,tt):
    out=[None]*6
    for i in range(6): out[p[i]]=tt[i]
    return tuple(out)
d=pickle.load(open(INP,'rb')); tt=d['tt']; labs=d['labs']; mults=d['mults']; cnt=d['cnt']
stab=[(p,E) for p,E in elems.items() if act(p,tt)==tt]
log=open(f'/tmp/gg2/fork_gap624b/certall_{TAG}.log','w')
def pr(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); log.write(s+'\n'); log.flush()
t0=time.time(); recs=[]; allok=True
for idx,z in enumerate(d['sols']):
    pts=[(labs[i],mults[i],z[i]) for i in range(len(z))]
    ok=False
    for attempt in range(3):
        pn=gc['normalize'](pts) if attempt else pts
        S=gc['Sys'](pn)
        try:
            x=gc['newton'](S,gc['initial'](S))
            okx,q,xx,fm,cond,SX=h['certify'](S,x,1e-40)
        except Exception as e: continue
        if not okx: continue
        Pp,lam=SX.unpack([X(a.re,a.im,1e-40) for a in xx])
        lamok=all(not (abs(lam[c].c())*(1-1e-14)<=lam[c].r) for c in lam)
        nP=len(Pp); dis=all(h['disjointX'](Pp[a],Pp[b]) for a in range(nP) for b in range(a))
        if lamok and dis: ok=True; break
    if not ok: pr('CERT FAIL',idx); allok=False; recs.append(None); continue
    cd=[p.err_to_double() for p in Pp]
    Pd=D(np.array([c for c,_ in cd]),np.array([r for _,r in cd]))
    key=gc['keydisk'](Pd,[c if k==1 else 6+c for c,k,_ in pn])
    recs.append(dict(c=Pd.c.copy(),r=Pd.r.copy(),lab=[c for c,_,_ in pn],mult=[k for _,k,_ in pn],key=key,cond=cond,q=q))
    if idx%50==0: pr('  ',idx,'cond',round(cond),'q',q,round(time.time()-t0,1))
keys=[r['key'] for r in recs if r is not None]
kc=np.array([complex(k.c) for k in keys]); kr=np.array([float(k.r) for k in keys])
dd=np.abs(kc[:,None]-kc[None,:])*(1-4*2.0**-52)>(kr[:,None]+kr[None,:])*(1+1e-13)
np.fill_diagonal(dd,True); pair_ok=bool(dd.all())
# overlap components; one representative per component; reps of different components have disjoint keys
ncomp=0; comp=[-1]*len(keys)
for a in range(len(keys)):
    if comp[a]>=0: continue
    st=[a]; comp[a]=ncomp
    while st:
        u=st.pop()
        for v in np.where(~dd[u])[0]:
            if comp[v]<0: comp[v]=ncomp; st.append(v)
    ncomp+=1
pr('components',ncomp,'entries',len(keys))
cnt_ok=(ncomp==cnt) and all(r is not None for r in recs)
firsts=sorted(set(comp.index(k) for k in range(ncomp)))
recs=[recs[i] for i in firsts]; kc=kc[firsts]; kr=kr[firsts]; pair_ok=True
covered=[False]*len(recs); rl=[]; red_ok=True
for i,r in enumerate(recs):
    if r is None or covered[i]: continue
    rl.append(i); covered[i]=True
    for p,(Mt,cf) in stab:
        Pc=D(np.conj(r['c']),r['r']) if cf else D(r['c'],r['r'])
        kimg=gc['keydisk'](Pc,[p[c] if k==1 else 6+p[c] for c,k in zip(r['lab'],r['mult'])])
        hit=np.where(~(np.abs(kimg.c-kc)*(1-4*2.0**-52)>(float(kimg.r)+kr)*(1+1e-13)))[0]
        if len(hit)!=1: red_ok=False; pr('REDUCTION AMBIG',i,len(hit)); continue
        covered[hit[0]]=True
allok&=pair_ok and cnt_ok and red_ok
pr('TUPLE',[sum(x==2 for x in c) for c in tt],'certified',len(keys),'/',len(recs),'classes',cnt,'keys disjoint',pair_ok,'stab',len(stab),'reps',len(rl),'reduction ok',red_ok,
   'maxr',max(r['r'].max() for r in recs if r),'t',round(time.time()-t0,1))
pr('ALL OK' if allok else 'NOT ALL OK')
pickle.dump(dict(tt=tt,recs=recs,reps=rl,allok=allok),open(f'/tmp/gg2/fork_gap624b/cert_{TAG}.pkl','wb'))
with open(f'/tmp/gg2/fork_gap624b/simple6_{TAG}.bin','wb') as f:
    for i in rl:
        r=recs[i]; s=[j for j,k in enumerate(r['mult']) if k==1]; assert len(s)==16
        f.write(np.array([[r['c'][j].real,r['c'][j].imag,r['r'][j]] for j in s],float).tobytes())
