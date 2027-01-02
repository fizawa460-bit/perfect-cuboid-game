# Certified legs (disk centres c, radii r) grouped by layer, full layers.
import pickle, sys, glob, numpy as np
for p in ('/tmp/gg2/fork_cert','/tmp/gg2/fork_gap624','/tmp/gg2/fork_gap624b'): sys.path.insert(0,p)
CONJ=(0,1,2,3,5,4)   # complex conjugation on B=[0,inf,1,-1,i,-i]
def full_from_reps(reps,tt,OCT):
    # reps: list of (c, r, lab) certified reps of S_tt modulo Stab_48(tt); return orbit images (unique later)
    G48=[(p,False) for p in OCT]+[(tuple(CONJ[p[i]] for i in range(6)),True) for p in OCT]
    st=[(p,cj) for p,cj in G48 if all(tt[p[c]]==tt[c] for c in range(6))]
    out=[]
    for (c,r,lab) in reps:
        for p,cj in st:
            out.append((np.conj(c) if cj else c.copy(), r, np.array([p[x] for x in lab])))
    return out
def load_m(m,OCT):
    layers={}
    if m<=5:
        for o in pickle.load(open(f'/tmp/gg2/fork_gapB/spts{m}.pkl','rb')):
            s=np.array(o['mult'])==1
            layers.setdefault(o['tt'],[]).append((np.array(o['c'])[s],np.array(o['r'])[s],np.array(o['lab'])[s]))
        return layers,{}
    reps={}
    for o in pickle.load(open('/tmp/gg2/fork_gap624/spts6_le32.pkl','rb')):
        s=np.array(o['mult'])==1
        reps.setdefault(o['tt'],[]).append((np.array(o['c'])[s],np.array(o['r'])[s],np.array(o['lab'])[s]))
    # tight multiprecision replacements for the 7 clustered reps (if structure known) are not used here: radii 3e-11 suffice numerically
    needdedup={}
    for tt,R in reps.items():
        layers[tt]=full_from_reps(R,tt,OCT); needdedup[tt]=True
    files=sorted(glob.glob('/tmp/gg2/fork_gap624c_data/cert_t*.pkl'))+['/tmp/gg2/fork_gap624b/cert_t012223.pkl']
    for fn in files:
        e=pickle.load(open(fn,'rb')); tt=e['tt']
        if tt in layers: continue
        idx=e['kept'] if 'kept' in e else range(len(e['recs']))
        L=[]
        for i in idx:
            rr=e['recs'][i]; s=np.array(rr['mult'])==1
            L.append((np.array(rr['c'])[s],np.array(rr['r'])[s],np.array(rr['lab'])[s]))
        layers[tt]=L
    return layers,needdedup
