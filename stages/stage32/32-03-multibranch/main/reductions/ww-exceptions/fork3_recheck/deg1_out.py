# deg zeta = 1, main-main, case b_c NOT in B-bar (omitted in #1985 deg1count.py).
# Facts: R0 has no B point (no double points at b_c); every side's inward direction maps outside B-bar, so inward
# multiplicity a=1 (all ramification lies over B), hence all 2e-2 critical points are in outward directions, one per
# direction (Lemma N), c_j = 2e_j-2, simple outward B-bar directions s_j = 2e_j+4.  (1,1) sides: the V4 shift fixes
# b_c outside B-bar, so it is the identity: T_Y = 0.  Clean zeta directions: all 6 B-bar values.
# usable k' >= 2p+2r-2 - D_j - (#Omega-killed clean dirs)*(p-1)/2, killed = 2 (rows 5/6), 1 (rows 3/4, as in deg1count.py).
import pickle,sys
def isprime(p): return p>2 and all(p%q for q in range(2,int(p**.5)+1))
R=int(sys.argv[1])
for row in ('row6','row34'):
    f=('/tmp/np4/fork_mm_deg1/survive_%s_4.log.shapes.pkl'%row) if R==4 else ('/tmp/np4/fork_mm_deg1/survive_out_%s_%d.log.shapes.pkl'%(row,R))
    sh,ex=pickle.load(open(f,'rb'))
    worstp=0
    for k,c in sorted(sh.items()):
        S=ex[k][4]
        z=[x for x in S if x[1]=='Z/Z']
        if not(z and z[0][3]==1): continue
        sides=sorted(x[2] for x in S if x[1]!='Z/Z')
        T=sum(0 if (a,b)==(1,1) else min(2*a+4,2*b+4) for a,b in sides)
        D1=sum(2*a-2 for a,b in sides); D2=sum(2*b-2 for a,b in sides)
        c0=2 if row=='row6' else 1; kill=2 if row=='row6' else 1
        need=T-c0+min(D1,D2)
        p=3
        while not (isprime(p) and 2*p+2*R-2-kill*(p-1)//2>need): p+=2
        worstp=max(worstp,p)
        print(row,'r=%d'%R,sides,'T=%d D=%d,%d -> closes p>=%d'%(T,D1,D2,p))
    print(row,'r=%d worst p>=%d'%(R,worstp))
