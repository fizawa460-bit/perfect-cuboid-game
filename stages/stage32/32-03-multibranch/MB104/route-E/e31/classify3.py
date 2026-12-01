import sys, pickle, itertools, numpy as np, collections
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'almost_inv.py')).read().split("if __name__ == '__main__':")[0])
import glob
stat = collections.Counter()
for f in sorted(sys.argv[1:]):
    print(f, flush=True)
    d = pickle.load(open(f, 'rb')); n = d['n']
    for ci, (x, aut) in enumerate(d['covers']):
        O, L = cone_set(np.array(x[:n+1]), np.array(x[n+1:]), n)
        m = len(O)
        SEP=np.abs(O[:,None]-O[None,:]); np.fill_diagonal(SEP,9); HT=min(1e-5,1e-3*SEP.min())
        idx = np.array(list(itertools.permutations(range(m), 4)))
        CR = cr(O[idx[:,0]],O[idx[:,1]],O[idx[:,2]],O[idx[:,3]]); order=np.argsort(CR.real); CRs=CR[order]
        found = {}
        for src in itertools.combinations(range(min(6,m)), 4):
            c0 = cr(*O[list(src)]); tol=1e-6*(1+abs(c0))
            lo=np.searchsorted(CRs.real,c0.real-tol); hi=np.searchsorted(CRs.real,c0.real+tol)
            for kk in range(lo,hi):
                if abs(CRs[kk]-c0)>tol: continue
                tgt=idx[order[kk]]
                M=mob_from(O[list(src[:3])],O[list(tgt[:3])]); M=M/np.sqrt(np.linalg.det(M))
                img=apply(M,O)
                if np.max(np.abs(img-O))<1e-3: continue
                D=np.abs(img[:,None]-O[None,:]); hit=D.min(1)<HT; miss=m-int(hit.sum())
                if miss>2: continue
                tg=[int(D[i].argmin()) for i in range(m) if hit[i]]
                if len(set(tg))!=len(tg): continue
                mm=min(sum(1 for i in range(m) if hit[i] and L[i]!=pi[L[D[i].argmin()]]) for pi in itertools.permutations(range(3)))
                t2=complex(np.trace(M))**2
                # order of elliptic: tr = 2cos(pi k/ord)
                if abs(t2.imag)<1e-6 and -1e-6<t2.real<4-1e-6:
                    ang=np.arccos(min(1.0,np.sqrt(max(t2.real,0.0))/2))
                    kind='ell%.0f'%(np.pi/ang) if ang>1e-6 else 'id'
                elif abs(t2-4)<1e-6: kind='parab'
                else: kind='lox'
                key=(miss,mm,kind)
                found[key]=1
        for k in found:
            stat[k]+=1
            if k[:2] in ((1,2),(2,0),(1,1),(2,1),(1,0)): print('EX',k,f,ci,flush=True)
for k in sorted(stat): print(k, stat[k])
