# Exactness of the near-N(V4) survivors: for each leg line "L cv a b c mask", show nu(O)=O exactly.
# Route: cover-level twisted symmetries (sigma,h) with sigma∘F = F∘h are certified via the complete list +
# disjoint fingerprints; h is pinned by disk arithmetic; then nu-bar = L h L^{-1} exactly.
import sys, pickle, itertools, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_cert')
from disk import D, disjoint, stack
m=int(sys.argv[1])
covs=pickle.load(open(f'/tmp/gg2/fork_gapB/spts{m}.pkl','rb'))
src=open('/tmp/gg2/fork_cert/cert.py').read()
kd_src=src[src.index('G=np.exp'):src.index('# ---- progression test ----')]
g={'np':np,'itertools':itertools}; exec(kd_src,g); keydisk=g['keydisk']
# octahedral rotations as matrices and their action on labels [0,inf,1,-1,i,-i]
def nm(M): return M/np.sqrt(np.linalg.det(M)+0j)
a=np.array([[1j,0],[0,1]]); c=np.array([[1,1],[-1,1]])
Gm=[np.eye(2,dtype=complex)]
ch=True
while ch:
    ch=False
    for gg in list(Gm):
        for h in (a,c):
            x=nm(gg@h)
            if not any(np.allclose(x,y) or np.allclose(x,-y) for y in Gm): Gm.append(x); ch=True
assert len(Gm)==24
Bv=[0,np.inf,1,-1,1j,-1j]
def act(M,z):
    if z==np.inf: return np.inf if abs(M[1,0])<1e-12 else M[0,0]/M[1,0]
    den=M[1,0]*z+M[1,1]
    return np.inf if abs(den)<1e-12 else (M[0,0]*z+M[0,1])/den
def lab_of(z):
    for i,b in enumerate(Bv):
        if (z==np.inf and b==np.inf) or (z!=np.inf and b!=np.inf and abs(z-b)<1e-9): return i
    raise Exception
perms=[tuple(lab_of(act(M,b)) for b in Bv) for M in Gm]
# disk Mobius from 3 point pairs
def Tp(a,b,c,t): return ((t-a)*(c-b))/((t-b)*(c-a))
def Tinv(a,b,c,l): return (a*(c-b)-l*(b*(c-a)))/((c-b)-l*(c-a))
bytype={}
for ci,o in enumerate(covs): bytype.setdefault(o['tt'],[]).append(ci)
symcache={}
def cover_syms(ci):
    if ci in symcache: return symcache[ci]
    o=covs[ci]; tt=o['tt']; Pd=D(o['c'],o['r']); labs=o['lab']; mult=o['mult']; n=len(labs)
    res=[]
    for sg in perms:
        if any(tt[sg[cc]]!=tt[cc] for cc in range(6)): continue
        nl=[(sg[cc] if k==1 else 6+sg[cc]) for cc,k in zip(labs,mult)]
        ks=keydisk(Pd,nl)
        hits=[cj for cj in bytype[tt] if not disjoint(ks,covs[cj]['keyd'])]
        if hits==[ci]: exact=True
        elif ci not in hits: continue
        else: res.append((sg,'AMBIG',hits)); continue
        # pin h: images of 3 reference points
        ref=sorted(range(n),key=lambda i:sum(1 for j in range(n) if labs[j]==labs[i] and mult[j]==mult[i]))[:3]
        # ensure the 3 refs distinct
        cands=[]
        cls=lambda i:[j for j in range(n) if labs[j]==sg[labs[i]] and mult[j]==mult[i]]
        for im in itertools.product(*[cls(i) for i in ref]):
            if len(set(im))<3: continue
            try:
                perm=[None]*n; ok=True
                for t in range(n):
                    if t in ref: perm[t]=im[ref.index(t)]; continue
                    l=Tp(Pd[ref[0]],Pd[ref[1]],Pd[ref[2]],Pd[t]); v=Tinv(Pd[im[0]],Pd[im[1]],Pd[im[2]],l)
                    hit=[j for j in cls(t) if not disjoint(v,Pd[j])]
                    if not hit: ok=False; break
                    if len(hit)>1: perm[t]=-1
                    else: perm[t]=hit[0]
                if ok: cands.append(tuple(perm))
            except ZeroDivisionError:
                cands.append(None)
        res.append((sg,'EXACT',cands))
    symcache[ci]=res; return res
# nu-bar for the 9 octahedral involutions in z: w=z^2+z^-2 ; compute numerically
INVM=[np.array([[1j,0],[0,-1j]]),np.array([[0,1],[-1,0]])]  # placeholder (recomputed below)
inv9=[Mz for Mz in Gm if abs(np.trace(Mz))<1e-9]
# same ordering as C table: match to C's INVM list order
Ctab=[[0,1,0,0,0,0,0,-1],[0,0,1,0,-1,0,0,0],[0,.70710678118654757,0,.70710678118654757,0,.70710678118654757,0,-.70710678118654757],
[0,.70710678118654746,.70710678118654746,0,-.70710678118654746,0,0,-.70710678118654746],[0,0,.70710678118654746,.70710678118654746,-.70710678118654746,.70710678118654746,0,0],
[0,.70710678118654757,0,-.70710678118654757,0,-.70710678118654757,0,-.70710678118654757],[0,0,.70710678118654746,-.70710678118654746,-.70710678118654746,-.70710678118654746,0,0],
[0,0,0,1,0,1,0,0],[0,.70710678118654746,-.70710678118654746,0,.70710678118654746,0,0,-.70710678118654746]]
Cm=[np.array([[r[0]+1j*r[1],r[2]+1j*r[3]],[r[4]+1j*r[5],r[6]+1j*r[7]]]) for r in Ctab]
def mobz(M,z): return (M[0,0]*z+M[0,1])/(M[1,0]*z+M[1,1])
def nubar_perm(M):  # action of nu-bar on (inf,2,-2) as indices 0,1,2; via points z with w=inf (z=0),2 (z=1),-2 (z=i)
    q=lambda z: np.inf if (z==0 or not np.isfinite(z) or abs(z)>1e12 or abs(z)<1e-12) else z*z+1/(z*z)
    out=[]
    for z in (0,1,1j):
        v=mobz(M,z) if abs(M[1,0]*z+M[1,1])>1e-12 else np.inf
        w=q(v)
        out.append(0 if w==np.inf else (1 if abs(w-2)<1e-9 else 2))
    return tuple(out)
stats={'legpairs':0,'ok':0,'fail':0}
fails=[]
for line in open(f'/tmp/gg2/fork_gapB/surv{m}.txt'):
    f=line.split()
    if f[0]!='L': continue
    ci,A,Bi,Ci,mask=map(int,f[1:6])
    syms=cover_syms(ci)
    for cl in range(9):
        if not (mask>>cl)&1: continue
        stats['legpairs']+=1
        pr=nubar_perm(Cm[cl])     # nu-bar sends {inf,2,-2}[i] -> {inf,2,-2}[pr[i]]
        abc=[A,Bi,Ci]; want={abc[i]:abc[pr[i]] for i in range(3)}
        # need an EXACT certified h whose (unique) candidate permutation maps A,B,C as wanted
        simple=[i for i,k in enumerate(covs[ci]['mult']) if k==1]
        good=False
        for sg,kind,cands in syms:
            if kind!='EXACT' or len(cands)!=1 or cands[0] is None or -1 in cands[0]: continue
            perm=cands[0]
            # indices A,B,C are indices into the simple list; map to special indices
            if all(perm[simple[x]]==simple[y] for x,y in want.items()): good=True; break
        if good: stats['ok']+=1
        else: stats['fail']+=1; fails.append((line.strip(),cl))
print(stats); print(fails[:5])
allsym={ci:[(s[0],s[1],len(s[2]) if s[1]=='EXACT' else s[2]) for s in v] for ci,v in symcache.items()}
print('covers with certified twisted symmetries:',len(allsym))
for ci,v in list(allsym.items())[:6]: print(ci,covs[ci]['tt'],covs[ci]['idx'],v)
amb=[(ci,v) for ci,v in allsym.items() if any(x[1]=='AMBIG' or (x[1]=='EXACT' and x[2]!=1) for x in v)]
print('ambiguous/multi:',amb[:5])
