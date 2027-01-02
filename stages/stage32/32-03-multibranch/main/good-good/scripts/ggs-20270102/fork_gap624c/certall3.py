# Certify every candidate cover of one tuple (fixed-point Krawczyk, rho=1e-40, as fork_gap624b/certall.py),
# prove pairwise distinctness rigorously by Mobius-invariant feature disks (dedup.rig_distinct_greedy),
# check #distinct == class count (=> complete), reduce modulo the tuple stabilizer rigorously (the image of a rep is an
# exact cover of the same tuple, hence equal to exactly one listed class; we prove it is distinct from all but one),
# and write the simple points of the representatives for gapx.
import sys, pickle, time, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624'); sys.path.insert(0,'/tmp/gg2/fork_gap624b'); sys.path.insert(0,'/tmp/gg2/fork_gap624c')
from dedup import Classes, feat_rig, rig_distinct_greedy
from disk import D, disjoint
INP=sys.argv[1]; TAG=sys.argv[2]; DATA='/tmp/gg2/fork_gap624c_data'
cx=open('/tmp/gg2/fork_gap624b/certx.py').read().split("if __name__=='__main__':")[0]
sys.argv=['certx.py','6','0']; h={}; exec(compile(cx,'certx_part','exec'),h)
gc=h['g']; X=h['X']
cs=open('/tmp/gg2/fork_gap624/covers6.py').read()
blk=cs[cs.index('Bv=[0,np.inf'):cs.index('def act(')]
ge={'np':np}; exec(blk,ge); elems=ge['elems']
def act(p,tt):
    out=[None]*6
    for i in range(6): out[p[i]]=tt[i]
    return tuple(out)
d=pickle.load(open(INP,'rb')); tt=d['tt']; labs=d['labs']; mults=d['mults']; cnt=d['cnt']
stab=[(p,E) for p,E in elems.items() if act(p,tt)==tt]
log=open(f'/tmp/gg2/fork_gap624c/certall2_{TAG}.log','w')
def pr(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); log.write(s+'\n'); log.flush()
t0=time.time(); recs=[]
import os
PREV=os.environ.get('PREVCERT')
if PREV:
    pc=pickle.load(open(PREV,'rb')); recs=[pc['recs'][k] for k in pc['kept']]; NSKIP=len(recs)
    pr('reusing',NSKIP,'certified records from',PREV)
else: NSKIP=0
for idx,z in enumerate(d['sols']):
    if idx<NSKIP: continue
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
    if not ok: pr('CERT FAIL',idx); continue
    cd=[p.err_to_double() for p in Pp]
    # reorder into canonical class order (labels may have been permuted by normalize? no: normalize keeps labels)
    recs.append(dict(c=np.array([c for c,_ in cd]),r=np.array([r for _,r in cd]),lab=[c for c,_,_ in pn],mult=[k for _,k,_ in pn],cond=cond,q=q))
    if idx%100==0: pr('  ',idx,'cond',round(cond),'q',q,round(time.time()-t0,1))
pr('certified',len(recs),'of',len(d['sols']),'t',round(time.time()-t0,1))
# put every record in the same label order (labs,mults) so that Classes applies
C=Classes(labs,mults)
def to_canon(r):
    order=[]
    used=set()
    for (c,k) in zip(labs,mults):
        j=[i for i in range(len(r['lab'])) if r['lab'][i]==c and r['mult'][i]==k and i not in used][0]; used.add(j); order.append(j)
    return D(r['c'][order],r['r'][order])
Pds=[to_canon(r) for r in recs]
assert all(np.all(np.isfinite(P.c)) for P in Pds)
kept,dropped,maxr=rig_distinct_greedy(C,Pds)
pr('rigorously distinct',len(kept),'dropped (numerically equal to a kept one)',len(dropped),'classes',cnt,'max feature radius',maxr)
complete=(len(kept)==cnt)
# stabilizer reduction
prim=[feat_rig(C,Pds[k],C.triples[:1])[0] for k in kept]
RES=1e-6; PGRID={}
for b,pf in enumerate(prim):
    f0=pf[0]; PGRID.setdefault((int(np.floor(f0.c.real/RES)),int(np.floor(f0.c.imag/RES))),[]).append(b)
covered=[False]*len(kept); reps=[]; red_ok=True
for a,k in enumerate(kept):
    if covered[a]: continue
    reps.append(k); covered[a]=True
    for p,(Mt,cf) in stab:
        if all(v==i for i,v in enumerate(p)) and not cf: continue
        P=Pds[k]; Pc=D(np.conj(P.c),P.r) if cf else P
        # image cover: same points, labels c -> p[c]; reorder to canonical label order
        il=[p[c] for c in labs]; used=set(); order=[]
        for (c,kk) in zip(labs,mults):
            j=[i for i in range(len(il)) if il[i]==c and mults[i]==kk and i not in used][0]; used.add(j); order.append(j)
        Pim=D(Pc.c[order],Pc.r[order])
        FR=feat_rig(C,Pim,C.triples)
        for fl in FR: assert max(float(np.max(f.r)) for f in fl)<RES/10
        cand=set()
        for fl in FR:
            f0=fl[0]; cx=int(np.floor(f0.c.real/RES)); cy=int(np.floor(f0.c.imag/RES))
            for dx in (-1,0,1):
                for dy in (-1,0,1): cand.update(PGRID.get((cx+dx,cy+dy),()))
        # kept covers outside the neighbouring cells are proven distinct (|centre diff|>=RES>r1+r2)
        hits=[b for b in sorted(cand) if not all(any(bool(disjoint(x,y)) for x,y in zip(fl,prim[b])) for fl in FR)]
        if len(hits)!=1: red_ok=False; pr('REDUCTION AMBIG',k,len(hits)); continue
        covered[hits[0]]=True
allok=complete and red_ok and all(covered)
pr('TUPLE',[sum(x==2 for x in c) for c in tt],'classes',cnt,'distinct',len(kept),'complete',complete,'stab',len(stab),'reps',len(reps),'reduction ok',red_ok,
   'maxr',max(float(P.r.max()) for P in Pds),'t',round(time.time()-t0,1))
pr('ALL OK' if allok else 'NOT ALL OK')
pickle.dump(dict(tt=tt,recs=recs,kept=kept,reps=reps,allok=allok),open(f'{DATA}/cert_{TAG}.pkl','wb'))
with open(f'{DATA}/simple6_{TAG}.bin','wb') as f:
    for k in reps:
        r=recs[k]; s=[j for j,kk in enumerate(r['mult']) if kk==1]; assert len(s)==16
        f.write(np.array([[r['c'][j].real,r['c'][j].imag,r['r'][j]] for j in s],float).tobytes())
