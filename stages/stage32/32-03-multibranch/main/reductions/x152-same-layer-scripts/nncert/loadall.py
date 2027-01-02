# Load certified legs (simple points only: centre c, rigorous radius r, label lab in 0..5 = index in
# B=[0,inf,1,-1,i,-i]) for the representative layers of n = 4, 5, 6.  Returns {tt: [(c,r,lab), ...]}.
# Completeness of each layer is inherited from the certification runs (count = Hurwitz/class count):
#   n=4,5 : fork_gapB/spts{n}.pkl (all covers of the representative tuples, fork_cert)
#   n=6   : 13 small tuples = fork_gap624/spts6_le32.pkl (reps mod Stab_48(tt)) with the 7 clustered reps replaced
#           by the 1e-40 multiprecision boxes (fork_gap624b/tight6_x.pkl), expanded by Stab_48(tt);
#           [0,1,2,2,2,3] = fork_gap624b/cert_t012223.pkl; 8 large = fork_gap624c_data/cert_t*.pkl (kept);
#           [1,2,1,2,2,2] = fork_gap624d_data/cert_t121222.pkl (kept, 2556).
import pickle, sys, glob, numpy as np
for p in ('/tmp/gg2/fork_cert','/tmp/gg2/fork_gap624','/tmp/gg2/fork_gap624b','/tmp/gg2/fork_samelayer'): sys.path.insert(0,p)
CONJ=(0,1,2,3,5,4)
def _oct():
    from samelayer import OCT
    return OCT
def _simple(c,r,lab,mult):
    s=np.array(mult)==1
    return (np.asarray(c,complex)[s].copy(), np.asarray(r,float)[s].copy(), np.asarray(lab,int)[s].copy())
def load(m):
    layers={}
    if m<=5:
        for o in pickle.load(open(f'/tmp/gg2/fork_gapB/spts{m}.pkl','rb')):
            layers.setdefault(tuple(o['tt']),[]).append(_simple(o['c'],o['r'],o['lab'],o['mult']))
        return layers
    OCT=_oct()
    G48=[(p,False) for p in OCT]+[(tuple(CONJ[p[i]] for i in range(6)),True) for p in OCT]
    S=pickle.load(open('/tmp/gg2/fork_gap624/spts6_le32.pkl','rb'))
    T=pickle.load(open('/tmp/gg2/fork_gap624b/tight6_x.pkl','rb'))
    for k,o in enumerate(S):
        src=T[k] if k in T else o
        assert tuple(src['tt'])==tuple(o['tt'])
        c,r,lab=_simple(src['c'],src['r'],src['lab'],src['mult'])
        tt=tuple(o['tt'])
        st=[(p,cj) for p,cj in G48 if all(tt[p[x]]==tt[x] for x in range(6))]
        for p,cj in st:   # sigma o f (or conj o f o conj): same points (conjugated), labels permuted
            layers.setdefault(tt,[]).append((np.conj(c) if cj else c.copy(), r.copy(), np.array([p[x] for x in lab])))
    files=sorted(glob.glob('/tmp/gg2/fork_gap624c_data/cert_t*.pkl'))
    files=[f for f in files if not f.endswith('cert_t121222.pkl')]
    files+=['/tmp/gg2/fork_gap624d_data/cert_t121222.pkl','/tmp/gg2/fork_gap624b/cert_t012223.pkl']
    for fn in files:
        e=pickle.load(open(fn,'rb')); tt=tuple(e['tt'])
        assert tt not in layers, fn
        idx=e['kept'] if 'kept' in e else range(len(e['recs']))
        layers[tt]=[_simple(e['recs'][i]['c'],e['recs'][i]['r'],e['recs'][i]['lab'],e['recs'][i]['mult']) for i in idx]
    return layers
if __name__=='__main__':
    for m in (4,5,6):
        L=load(m); print(m, len(L), sum(len(v) for v in L.values()), 'max r', max(max(x[1]) for v in L.values() for x in v),
              'finite', all(np.all(np.isfinite(x[0])) for v in L.values() for x in v), 'nO', {len(x[0]) for v in L.values() for x in v})
