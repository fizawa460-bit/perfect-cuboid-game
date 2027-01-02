# m=6 (or any m): certify every found cover (Krawczyk), check distinctness (fingerprint disks pairwise disjoint
# within each type tuple) and completeness (count == Burnside class count), then reduce each tuple's list modulo
# its stabilizer in OCTxconj rigorously (image fingerprint meets exactly one certified fingerprint).
import sys, pickle, itertools, time, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624')
m=int(sys.argv[1]); PART=sys.argv[2] if len(sys.argv)>2 else None
src=open('/tmp/gg2/fork_gap624/cert.py').read().split('# ---- main loop ----')[0]
sys.argv=['cert.py',str(m)]
g={}; exec(compile(src,'cert_part','exec'),g)
D=g['D']; stack=g['stack']; disjoint=g['disjoint']
d=g['d']; hur=g['hur']
# the 48-element group as position permutations with conj flag (same construction as covers.py)
cs=open('/tmp/gg2/fork_gap624/covers6.py').read()
blk=cs[cs.index('Bv=[0,np.inf'):cs.index('def act(')]
exec(blk,g)
elems=g['elems']
def act(p,tt):
    out=[None]*6
    for i in range(6): out[p[i]]=tt[i]
    return tuple(out)
t0=time.time(); log=open(f'/tmp/gg2/fork_gap624/cert{m}.log','w')
def pr(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); log.write(s+'\n'); log.flush()
allok=True; reps={}; stats=dict(covers=0,ok=0)
for tt,lst in d['covers'].items():
    recs=[]
    for idx,(P,Q,simple) in enumerate(lst):
        pts=g['normalize'](g['config'](P,Q,tt)); S=g['Sys'](pts); x=g['newton'](S,g['initial'](S))
        ok=False
        for rr in (1e-13,1e-12,1e-11,1e-10,1e-9):
            rho=np.full(S.n,rr); ok,q=g['krawczyk'](S,x,rho)
            if ok: break
        stats['covers']+=1
        if not ok: pr('KRAWCZYK FAIL',tt,idx); allok=False; recs.append(None); continue
        Pd,lam=S.unpack(D(x,rho)); Pd=stack(Pd)
        lamok=all(not np.any(np.abs(lam[c].c)<=lam[c].r) for c in lam)
        ii,jj=np.triu_indices(len(pts),1); distinct=bool(np.all(disjoint(Pd[ii],Pd[jj])))
        labc=[c for c,k,_ in pts]; mult=[k for c,k,_ in pts]
        key=g['keydisk'](Pd,[c if k==1 else 6+c for c,k in zip(labc,mult)])
        if not (lamok and distinct): pr('BAD',tt,idx,lamok,distinct); allok=False
        else: stats['ok']+=1
        recs.append(dict(Pd=Pd,labc=labc,mult=mult,key=key,rho=rr,q=q))
    keys=[r['key'] for r in recs if r is not None]
    pair_ok=all(disjoint(keys[a],keys[b]) for a in range(len(keys)) for b in range(a))
    cnt_ok=(len(keys)==hur[tt]) and all(r is not None for r in recs)
    # stabilizer reduction
    stab=[(p,E) for p,E in elems.items() if act(p,tt)==tt]
    covered=[False]*len(recs); rl=[]; red_ok=True
    for i,r in enumerate(recs):
        if covered[i]: continue
        rl.append(i); covered[i]=True
        for p,(Mt,cf) in stab:
            Pc=D(np.conj(r['Pd'].c),r['Pd'].r) if cf else r['Pd']
            labs=[p[c] if k==1 else 6+p[c] for c,k in zip(r['labc'],r['mult'])]
            kimg=g['keydisk'](Pc,labs)
            hit=[j for j in range(len(recs)) if not disjoint(kimg,recs[j]['key'])]
            if len(hit)!=1: red_ok=False; pr('REDUCTION AMBIG',tt,i,len(hit)); continue
            covered[hit[0]]=True
    reps[tt]=rl
    allok&=pair_ok and cnt_ok and red_ok
    pr('TUPLE',tt,'certified',sum(r is not None for r in recs),'/',len(lst),'classes',hur[tt],'keys disjoint',pair_ok,
       'stab',len(stab),'orbit reps',len(rl),'reduction ok',red_ok,'maxq',max(r['q'] for r in recs if r),'t',round(time.time()-t0,1))
pr('ALL OK' if allok else 'NOT ALL OK',stats,'reps total',sum(len(v) for v in reps.values()),'time',round(time.time()-t0,1))
pickle.dump({'covers':{tt:[d['covers'][tt][i] for i in rl] for tt,rl in reps.items()},'repidx':reps},open(f'/tmp/gg2/fork_gap624/covers{m}r.pkl','wb'))
