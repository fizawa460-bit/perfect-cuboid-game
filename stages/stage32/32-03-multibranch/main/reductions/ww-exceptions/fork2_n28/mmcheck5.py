# Row 2, n=p+4, main-main shapes surviving the tame-cell filter.
# Case enumeration of local data; checks E_min >= T_max - 1 (contradiction with E <= T-2).
import itertools, ast, sys, pickle
from collections import defaultdict
R=int(sys.argv[3]) if len(sys.argv)>3 else 4
def run(c,p,verbose=False):
    s1,s2,edges,pairs,S,ns=c
    m=len(S); N=m+ns
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    z=[i for i,x in enumerate(S) if x[1]=='Z/Z'][0]
    # directions at zeta: sets of shared sides
    dirs=[]
    for nb in adj[z]:
        st=[(nb,z)];T=[]
        while st:
            x,par=stack_pop=st.pop()
            if x<m: T.append(x)
            for y in adj[x]:
                if y!=par: st.append((y,x))
        dirs.append(T)
    sides=[i for i in range(m) if i!=z]
    assert all(S[i][0]=='sh' for i in sides)
    e={i:S[i][2] for i in sides}   # (e1,e2)
    Kl=[2*p+2*R-4,2*p+2*R-2]
    worst=None
    # per side options
    def sideopts(i):
        e1,e2=e[i]; out=[]
        for m1 in range(1,e1+1):
          for m2 in range(1,e2+1):
            rels=['none'] if e1!=e2 else (['id','RK'] if e1==1 else ['id','RK','none'])
            for r in rels:
                if r!='none' and m1!=m2: continue
                out.append((m1,m2,r))
        return out
    for betas in itertools.product([True,False],repeat=len(dirs)):
      for opts in itertools.product(*[sideopts(i) for i in sides]):
        o=dict(zip(sides,opts))
        bet={}
        for d,inB in zip(dirs,betas):
            for i in d: bet[i]=inB
        ok=True; T=0; forced=[0,0]; pendcrit=[0,0]; cut=False
        for i in sides:
            e1,e2=e[i]; m1,m2,r=o[i]; inB=bet[i]
            if r=='RK' and not inB: ok=False;break
            ee=(e1,e2); mm=(m1,m2)
            pc=[2*ee[k]-1-mm[k] for k in (0,1)]
            for k in (0,1): pendcrit[k]+=pc[k]
            P=[6*ee[k]-(mm[k] if inB else 0)-2*pc[k] for k in (0,1)]
            E=e1+e2
            if r=='id': Ty=0; L=P[0]
            elif r=='RK':
                Ty=min(4*e1,P[0]); L=P[0]
            else:
                if inB: Ty=(3*E-1)//2; L=2*E-1
                else: Ty=(3*E)//2; L=2*E
                Ty=min(Ty,P[0],P[1])
            T+=Ty
            for k in (0,1):
                forced[k]+=max(0,P[k]-min(P[1-k],L))
        if not ok: continue
        # regions
        regs=[]
        for d,inB in zip(dirs,betas):
            if not inB: continue
            sg=[sum(o[i][k] for i in d) for k in (0,1)]
            cap=[(p+sg[k])//2 for k in (0,1)]
            good=all(o[i][2]=='RK' for i in d) and sum(e[i][0] for i in d)==sum(e[i][1] for i in d)
            odd=(sg[0]-sg[1])%2==1
            regs.append(dict(cap=cap,good=good,odd=odd))
        nclean=6-sum(betas)
        f_reg_forced=sum(1 for R in regs if R['odd'])
        # forced failing: sides (leg-specific) + odd regions (either leg)
        if forced[0]>1 or forced[1]>3: continue   # infeasible
        left=4-forced[0]-forced[1]-f_reg_forced
        if left<0: continue
        # leg-1 left: 1-forced[0]; could odd regions take u? fine either way
        # base E per leg: K - pendcrit - caps of bad/odd regions
        base=[Kl[k]-pendcrit[k]-sum(R['cap'][k] for R in regs if (not R['good']) or R['odd']) for k in (0,1)]
        # adversary kills up to left//2 pieces among clean dirs and good even regions
        pieces=[[(p-1)//2,(p-1)//2] for _ in range(nclean)]+[R['cap'] for R in regs if R['good'] and not R['odd']]
        best=None
        for kill in itertools.combinations(range(len(pieces)),min(left//2,len(pieces))):
            Ek=max(base[k]-sum(pieces[x][k] for x in kill) for k in (0,1))
            if best is None or Ek<best: best=Ek
        Emin=best
        margin=Emin-(T-1)
        if worst is None or margin<worst[0]: worst=(margin,betas,opts,T,Emin,forced,left)
    return worst
if __name__=='__main__':
    sh,ex=pickle.load(open(sys.argv[1],'rb'))
    for p in [int(x) for x in sys.argv[2].split(',')]:
        print('p=',p)
        for k in sorted(sh):
            if not k.startswith('sh:Z:Z'): continue
            c=ex[k]
            if not all(x[0]=='sh' for x in c[4]): print(' NOTALLSHARED',k[:150]); continue
            w=run(c,p)
            print(' %s margin=%s %s'%('OK ' if w and w[0]>=0 else 'BAD',w[0] if w else None,k[:150]))
