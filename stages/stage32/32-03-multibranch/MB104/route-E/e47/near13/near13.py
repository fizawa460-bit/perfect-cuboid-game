# near candidates of the delta=4 (1,3) type: pairs (p1 deg a, p2 deg a+1), chi0-odd sets coincide after a Mobius map mu.
import sys,os,pickle,itertools,collections,time
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
D=os.path.abspath(H+'/../../slack0'); sys.path.insert(0,D+'/numeric-upto5-20261118')
from common import AUT,BLAB
from covers import invariant
TOL=1e-8; TOLX=1e-6
LAB={0:-1,1:-1,2:1,3:1,4:2,5:2}   # chi0 -> -1, chi' -> 1, chi'' -> 2
STAB=[(M,perm) for M,perm in AUT if set(perm[:2])=={0,1}]
def load(n): return pickle.load(open(f'{H}/all_{n}.pkl','rb'))
def prep(an):
    z0=[];o=[]   # z0: (point,y) chi0-odd ; o: (point,labelclass)
    for y in range(6):
        for z in an[y][0]:
            (z0 if y<2 else o).append((z,y if y<2 else LAB[y]))
    return z0,o
def hom(z): return (1.0+0j,0j) if z is None else (z,1.0+0j)
def mob3(a,b,c):
    """matrix sending a->0,b->inf,c->1 (homog); points via hom()"""
    A=hom(a);B=hom(b);C=hom(c)
    # w=(z x B^perp... ) use cross ratio: T(z)=[(z,a)(c,b)]/[(z,b)(c,a)], (u,v)=u0v1-u1v0
    def d(u,v): return u[0]*v[1]-u[1]*v[0]
    return lambda z:(lambda Z:(d(Z,A)*d(C,B),d(Z,B)*d(C,A)))(hom(z))
def ratio(t):
    return np.inf if abs(t[1])<1e-14*abs(t[0]) else t[0]/t[1]
def orbit_reps(F):
    inv=np.array([invariant(c[2]) for c in F]); used=np.zeros(len(F),bool); reps=[]
    for i in range(len(F)):
        if used[i]: continue
        reps.append(i); used[i]=True
        for M,perm in STAB:
            an2={perm[y]:F[i][2][y] for y in range(6)}
            v=invariant(an2)
            dist=np.abs(inv-v).max(1)
            j=np.where(dist<1e-7*(1+np.abs(v).max()))[0]
            used[j]=True
    return reps
def chi0_S(z1,z2,pairs):  # pairs: list of (i1,i2) bijection; S=#{same tag}
    return sum(1 for i,j in pairs if z1[i][1]==z2[j][1])
def match_count(w1,w2):
    """w1: list of (value,label) in p1 normalized coords; w2 same; return best over lambda of (m',m'') for c=2 case handled by caller"""
def count_match(P1,P2w):
    m=[0,0,0]
    used=set()
    for (a,la) in P1:
        for k,(b,lb) in enumerate(P2w):
            if k in used or la!=lb: continue
            if abs(a-b)<=TOL*(abs(a)+abs(b)): used.add(k); m[la]+=1; break
    return m[1],m[2]
def best_c2(z1,o1,z2,o2):
    u1,u2=z1[0][0],z1[1][0]
    def coords(zs,a,b,c=0.123+0.4j):
        T=mob3(a,b,c); return [(ratio(T(z)),l) for z,l in zs]
    w1=[x for x in coords(o1,u1,u2) if np.isfinite(x[0])]
    X=np.array([x for x,_ in w1]); LX=np.array([l for _,l in w1])
    best=(-1,0,0,None); Ss=[]; err2=np.inf
    for (a,b),pr in (((z2[0][0],z2[1][0]),[(0,0),(1,1)]),((z2[1][0],z2[0][0]),[(0,1),(1,0)])):
        S=chi0_S(z1,z2,pr); Ss.append(S)
        w2=[x for x in coords(o2,a,b) if np.isfinite(x[0]) and abs(x[0])>1e-12]
        Y=np.array([x for x,_ in w2]); LY=np.array([l for _,l in w2])
        mask=(LX[:,None]==LY[None,:])
        bh=(0,0,0)
        for i in range(len(X)):
            for j in range(len(Y)):
                if not mask[i,j]: continue
                lam=X[i]/Y[j]; LYj=lam*Y
                E=np.abs(X[:,None]-LYj[None,:])/(np.abs(X)[:,None]+np.abs(LYj)[None,:])
                E=np.where(mask,E,np.inf); ok=E<TOL
                m1=int(((ok)&(LX[:,None]==1)).any(1).sum()); m2=int(((ok)&(LX[:,None]==2)).any(1).sum())
                if m1+m2>bh[0]: bh=(m1+m2,m1,m2)
                E[i,:]=np.inf; E[:,j]=np.inf
                err2=min(err2,E.min())
        if bh[0]>best[0]: best=(bh[0],bh[1],bh[2],S)
    return best,Ss,err2
def best_cge4(z1,o1,z2,o2):
    c=len(z1); pts1=[z for z,_ in z1]; pts2=[z for z,_ in z2]
    a1,a2,a3=pts2[:3]; T2=mob3(a1,a2,a3)
    t2=[ratio(T2(z)) for z in pts2[3:]]
    best_err=np.inf; sols=[]
    for perm in itertools.permutations(range(c),3):
        T1=mob3(*[pts1[i] for i in perm])
        rest=[i for i in range(c) if i not in perm]
        t1=[ratio(T1(pts1[i])) for i in rest]
        # match t2 -> t1 as sets
        err=0;ok=True;pairs=[(0,perm[0]),(1,perm[1]),(2,perm[2])]; usedr=set()
        for k,t in enumerate(t2):
            dl=[(abs(t-s)/(1+min(abs(t),abs(s))) if np.isfinite(t) and np.isfinite(s) else (0 if t==s else np.inf)) for s in t1]
            r=int(np.argmin(dl)); err=max(err,dl[r]); pairs.append((3+k,rest[r])); usedr.add(r)
        if len(usedr)<len(t2): err=np.inf
        best_err=min(best_err,err)
        if err<TOLX: sols.append((T1,T2,[(j,i) for i,j in pairs]))
    return best_err,sols
def run(a):
    F1=load(a);F2=load(a+1)
    reps=orbit_reps(F1)
    P1=[(prep(F1[i][2])) for i in reps]; P2=[prep(c[2]) for c in F2]
    print(f'a={a}: |F_a|={len(F1)} S-orbit reps={len(reps)} |F_a+1|={len(F2)}',flush=True)
    cnt=collections.Counter(); S_par=collections.Counter(); hist=collections.Counter(); rows=[]
    c4=collections.Counter(); nerrs=collections.defaultdict(list); t0=time.time()
    nchi=lambda o,l:sum(1 for _,x in o if x==l)
    for i,(z1,o1) in enumerate(P1):
        for jx,(z2,o2) in enumerate(P2):
            c=len(z1)
            if c!=len(z2): continue
            cnt[c]+=1
            pat=(nchi(o1,1)==nchi(o2,1) and nchi(o2,2)==nchi(o1,2)+2)
            if c==0: continue
            if c==2:
                (j,m1,m2,S),Ss,nerr=best_c2(z1,o1,z2,o2)
                for S_ in Ss: S_par[(c,(S_-(c-1))%2)]+=1
            else:
                err,sols=best_cge4(z1,o1,z2,o2); nerr=err; nerrs[c].append(err)
                c4[(c,'min cr err <1e-6' if err<TOLX else ('<1e-3' if err<1e-3 else '>=1e-3'))]+=1
                if not sols: continue
                j=-1
                for T1,T2,pr in sols:
                    for z in [0]: pass
                    S=chi0_S(z1,z2,[(jj,ii) for jj,ii in pr]) if False else sum(1 for q,p in pr if z1[p][1]==z2[q][1])
                    S_par[(c,(S-(c-1))%2)]+=1
                    # chi'/chi'' match under mu=T1^-1 T2: compare in T1 coordinates
                    w1=[(ratio(T1(z)),l) for z,l in o1]; w2=[(ratio(T2(z)) ,l) for z,l in o2]
                    m=count_match([x for x in w1 if np.isfinite(x[0])],[x for x in w2 if np.isfinite(x[0])])
                    if m[0]+m[1]>j: j,m1,m2=m[0]+m[1],m[0],m[1]
                # note: T1,T2 normalised with same (0,inf,1) targets so w1,w2 comparable
            jt=c+j if c==2 else c+j
            deficit=2*a+3-jt
            hist[(c,deficit,pat)]+=1
            if c==2: nerrs[c].append(nerr)
            rows.append((deficit,nerr,c,m1,m2,pat,reps[i],jx))
    print('time',time.time()-t0)
    return dict(a=a,cnt=cnt,S=S_par,c4=c4,hist=hist,rows=sorted(rows)[:40],reps=reps,nerr={c:np.sort(v)[:20] for c,v in nerrs.items()},nerr_cnt={c:(int((np.array(v)<1e-6).sum()),int((np.array(v)<1e-3).sum()),len(v)) for c,v in nerrs.items()})
if __name__=='__main__':
    out={}
    for a in map(int,sys.argv[1:]):
        r=run(a); out[a]=r
        print('pairs per c',dict(r['cnt'])); print('S parity (c,(S-(c-1))%2)',dict(r['S'])); print('c>=4 cr',dict(r['c4']))
        h=collections.defaultdict(collections.Counter)
        for (c,d,p),v in r['hist'].items(): h[(c,p)][d]+=v
        for k in sorted(h): print(' c,patternOK',k,'deficit dist',dict(sorted(h[k].items())))
        print(' near-miss err (c: [#<1e-6,#<1e-3,#all], 3 smallest)',{c:(r['nerr_cnt'][c],[float('%.2e'%x) for x in r['nerr'][c][:3]]) for c in r['nerr']})
        for row in r['rows'][:10]: print('  top',row)
        pickle.dump(r,open(f'{H}/res_{a}.pkl','wb'))
