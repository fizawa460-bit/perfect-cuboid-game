# Row 5, main-main, deg zeta = 1 (all sides in one direction U* of zeta), after Lemma N.
# N = id (row 5: squares => N in V4). Omega: 4 points, 2 per leg, all chi0-valued (0, inf).
# Adversary over: b_c type (square / chi0 / outside Bbar), shift M at each (1,1) side, critical
# directions c_j at bigger sides, Omega placement (even per clean direction; R0 if b_c in chi0).
# Extra zeros (principle; holed-annulus version on the central room R0 when every side is a
# (1,1) side with nontrivial V4 shift and R0 has no Omega) must be <= T - 2.
import ast,sys,itertools,collections
def adjc(c):
    adj=collections.defaultdict(list)
    for a,b in c[2]: adj[a].append(b); adj[b].append(a)
    return adj
def crange(e): return [0] if e==1 else list(range(e-1,2*e-1))
def check(sides,p,r,verbose=False):
    worst=None
    K=2*p+2*r-2; h=(p-1)//2
    for bc in ('sq','chi','out'):
        opts=[]
        for (a,b) in sides:
            o=[]
            if (a,b)==(1,1):
                o.append(('id',0,0,0,1))
                if bc!='out': o.append(('nt',4,0,0,1))
            else:
                if bc=='out':
                    c1,c2=2*a-2,2*b-2; s1,s2=2*a+4,2*b+4
                    o.append(('big',min(s1,s2),c1,c2,1))
                else:
                    for c1 in crange(a):
                        for c2 in crange(b):
                            e0=max(1,min(2*a-1-c1,2*b-1-c2))  # local degree toward zeta (>=1)
                            o.append(('big',min(4*a+1-c1,4*b+1-c2),c1,c2,e0))
            opts.append(o)
        for ch in itertools.product(*opts):
            T=sum(x[1] for x in ch); D1=sum(x[2] for x in ch); D2=sum(x[3] for x in ch)
            allnt=all(x[0]=='nt' for x in ch)
            degR=p+sum(x[4] for x in ch)
            # Omega kills: list of (cost, lost-capacity, kills_R0)
            if bc=='sq': kills=[('c0',2,h),('c1',2,h)]
            elif bc=='chi': kills=[('c0',2,h),('R0',2,None)]
            else: kills=[('c0',2,h),('c1',2,h)]
            nclean={'sq':5,'chi':5,'out':6}[bc]
            for sub in itertools.chain.from_iterable(itertools.combinations(kills,k) for k in range(3)):
                if sum(x[1] for x in sub)>4: continue
                R0omega=any(x[0]=='R0' for x in sub)
                R0use=(bc!='out') and allnt and not R0omega
                lost=sum(x[2] for x in sub if x[2] is not None)
                usablecap=(nclean-sum(1 for x in sub if x[0]!='R0'))*h + (degR//2 if R0use else 0)
                # which legs carry an Omega point in R0: split (1,1), (2,0), (0,2)
                splits=[(True,True),(True,False),(False,True)] if R0omega else [(False,False)]
                for sp in splits:
                    lostR0=[0 if (bc=='out' or R0use) else ((degR-1)//2 if sp[j] else degR//2) for j in (0,1)]
                    ex=[K-D-lost-lostR0[j] for j,D in enumerate((D1,D2))]
                    E=max(ex)
                    # contradiction if E > T-2 (or if the double points do not fit)
                    ok_contra = E>T-2 or min(ex)>usablecap
                    if not ok_contra:
                        w=(bc,ch,sub,sp,E,T)
                        if verbose: print('  open:',w)
                        return False,w
    return True,None
if __name__=='__main__':
    f=sys.argv[1]; r=int(sys.argv[2]); ps=[int(x) for x in sys.argv[3].split(',')]
    seen=collections.Counter(); res={}
    for line in open(f):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line); S=c[4]
        z=[i for i,x in enumerate(S) if x[1]=='Z/Z']
        if not z or S[z[0]][3]!=1: continue
        assert all(x[0]=='sh' for x in S), S
        sides=tuple(sorted(x[2] for x in S if x[1]!='Z/Z'))
        seen[sides]+=1
    for sides,cnt in sorted(seen.items()):
        out=[]
        for p in ps:
            ok,w=check(sides,p,r)
            out.append('p=%d:%s'%(p,'closed' if ok else 'OPEN %s'%(w,)))
        print(sides,'cnt=%d'%cnt,' | '.join(out))
