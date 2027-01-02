import sys
_b=sys.argv[1]; NWs=sys.argv[2]
sys.argv=['fill5.py',_b,'0',NWs]
src=open('/tmp/fill/fill5.py').read(); exec(src.split('# fingerprints of known covers')[0])
def usable(keys):
    if not keys: return False
    return len([k for k in keys if isinstance(k,tuple)])==1
from orb import hmove
FINY=[y for y in ORDER if y!=1]
CALF=OUT+'/cal_'+b[:-4]+'.pkl'; CAL=pickle.load(open(CALF,'rb'))
OBSF=OUT+'/obs_'+b[:-4]+'.pkl'; OBS=pickle.load(open(OBSF,'rb')) if os.path.exists(OBSF) else {}
cfs=list(known)
def words(pos,maxlen):
    gens=[(k,e) for k in pos for e in (0,1)]
    out=[()]
    for L in range(1,maxlen+1): out+= [w for w in itertools.product(gens,repeat=L)]
    return out
def apply(s,w):
    for k,e in w: s=hmove(s,k,e)
    return s
def inv(w): return tuple((k,1-e) for k,e in reversed(w))
todo=[lt for lt in CAL if isinstance(lt[0],int) and not usable(CAL[lt]) and lt[0]!=0 and lt[1]!=0 and prof[lt[0]]>0 and prof[lt[1]]>0]
log('loops to recalibrate',todo)
for lt in todo:
    if lt not in OBS:
        srcs=[cfs[k] for k in rng.choice(len(cfs),3*NW,replace=False)]
        U=renorm(np.array([known[c] for c in srcs]),B0); res=par_qrun(list(U),loop_cfgs(*lt))
        OBS[lt]=[(c,tup_of(r[2])[0]) for c,r in zip(srcs,res) if r and r[0]]
        OBS[lt]=[(c,t) for c,t in OBS[lt] if t is not None]; pickle.dump(OBS,open(OBSF,'wb'))
    i,j=sorted([ORDER.index(lt[0]),ORDER.index(lt[1])])
    W=words(range(i,j),4)
    cand=None
    for c,t in OBS[lt]:
        s=to_seq(c); ok=set()
        for w in W:
            for e in (0,1):
                for kk in range(i,j):
                    s2=apply(s,w); s2=hmove(s2,kk,e); s2=hmove(s2,kk,e); s2=apply(s2,inv(w))
                    if md.canon(from_seq(s2))[0]==t: ok.add((w,kk,e))
        cand=ok if cand is None else cand&ok
        if not cand: break
    log('lt',lt,'obs',len(OBS[lt]),'consistent words',len(cand) if cand else 0, sorted(cand,key=lambda x:(len(x[0]),x))[:3] if cand else '')
    if cand:
        best=sorted(cand,key=lambda x:(len(x[0]),x))[0]; CAL[('word',)+lt]=best
pickle.dump(CAL,open(CALF,'wb'))
