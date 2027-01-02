# Load all legs (degree-n covers P^1->P^1 branched over B=[0,inf,1,-1,i,-i], all critical points simple),
# grouped by layer (type tt = tuple of fibre partitions over B in that order), as lists of simple points
# with B-index labels.  Sources: the certified cover data of the gap-lemma work (/tmp/gg2/fork_m5, fork_gap624*, fork_gap624c_data).
import pickle, sys, glob, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624'); sys.path.insert(0,'/tmp/gg2/fork_gap624b')
BV=[0,np.inf,1,-1,1j,-1j]
def chord(a,b):
    if not np.isfinite(a) and not np.isfinite(b): return 0.0
    if not np.isfinite(a): return 2/np.sqrt(1+abs(b)**2)
    if not np.isfinite(b): return 2/np.sqrt(1+abs(a)**2)
    return 2*abs(a-b)/np.sqrt((1+abs(a)**2)*(1+abs(b)**2))
def bidx(w,tol=1e-3):
    d=[chord(w,b) for b in BV]
    k=int(np.argmin(d)); return k if d[k]<tol else None
def evalPQ(P,Q,z,order):
    if not np.isfinite(z):
        # value at infinity: ratio of leading coefficients
        p=np.trim_zeros(P if order=='asc' else P[::-1],'b'); q=np.trim_zeros(Q if order=='asc' else Q[::-1],'b')
        if len(p)>len(q): return np.inf
        if len(p)<len(q): return 0
        return p[-1]/q[-1]
    pp=P[::-1] if order=='asc' else P; qq=Q[::-1] if order=='asc' else Q
    num=np.polyval(pp,z); den=np.polyval(qq,z)
    return np.inf if abs(den)<1e-300 else num/den
def labels_from_PQ(P,Q,pts):
    for order in ('asc','desc'):
        labs=[bidx(evalPQ(P,Q,z,order)) for z in pts]
        if None not in labs: return labs
    return None
def check_counts(tt,labs):
    n=sum(tt[0]); need=[tt[c].count(1) for c in range(6)]
    got=[labs.count(c) for c in range(6)]
    return need==got
def load_m(m):
    d=pickle.load(open(f'/tmp/gg2/fork_m5/covers{m}.pkl','rb'))['covers'] if m<=5 else None
    layers={}
    if m<=5:
        for tt,L in d.items():
            legs=[]
            for (P,Q,pts) in L:
                pts=[complex(z) if np.isfinite(z) else np.inf for z in pts]
                labs=labels_from_PQ(np.array(P),np.array(Q),pts)
                assert labs is not None and check_counts(tt,labs),(tt,labs)
                legs.append((np.array(pts,dtype=complex),np.array(labs)))
            layers[tt]=legs
        return layers
    # m == 6
    d=pickle.load(open('/tmp/gg2/fork_gap624/covers6_le32.pkl','rb'))['covers']
    for tt,L in d.items():
        legs=[]
        for ent in L:
            P,Q,pts=ent[0],ent[1],ent[2]
            pts=[complex(z) if np.isfinite(z) else np.inf for z in pts]
            labs=labels_from_PQ(np.array(P),np.array(Q),pts)
            assert labs is not None and check_counts(tt,labs),(tt,labs)
            legs.append((np.array(pts,dtype=complex),np.array(labs)))
        layers[tt]=legs
    files=sorted(glob.glob('/tmp/gg2/fork_gap624c_data/cert_t*.pkl'))+['/tmp/gg2/fork_gap624b/cert_t012223.pkl']
    for fn in files:
        e=pickle.load(open(fn,'rb')); tt=e['tt']
        if tt in layers: continue
        idx=e['kept'] if 'kept' in e else range(len(e['recs']))
        legs=[]
        for i in idx:
            r=e['recs'][i]; c=np.array(r['c']); mult=np.array(r['mult']); lab=np.array(r['lab'])
            s=mult==1; legs.append((c[s],lab[s]))
            assert check_counts(tt,list(lab[s])),fn
        layers[tt]=legs
    return layers
if __name__=='__main__':
    for m in (3,4,5,6):
        L=load_m(m); print(m,len(L),sum(len(v) for v in L.values()),sorted(len(v) for v in L.values()))
