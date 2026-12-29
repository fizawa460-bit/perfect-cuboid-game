# Row 6 / rows 3/4, n=p+4, main-main, deg zeta=1, all sides shared and (Lemma N) each side adjacent to the central room.
# Per shared side Y with degrees (e1,e2): c_j = leg-j critical non-central directions, e_j-1 <= c_j <= 2e_j-2 (e=1: c=0),
# s_j = 4e_j+1-c_j simple non-central B-directions; T_Y <= min(s1,s2), and T_Y<=4 if e1=e2=1 (M in V4 fixes b_c).
# k' >= max_j( base - D_j ), D_j = sum c_j ;  row6 base=(p+11)/2 (two mismatch dirs), rows34 base=p+5.  Need k' > T - c0.
import itertools,ast,sys,pickle
def crange(e): return [0] if e==1 else list(range(e-1,2*e-1))
def worst(sides,row):
    best=None
    for cs in itertools.product(*[[(c1,c2) for c1 in crange(a) for c2 in crange(b)] for a,b in sides]):
        T=0;D1=D2=0
        for (a,b),(c1,c2) in zip(sides,cs):
            s1=4*a+1-c1; s2=4*b+1-c2
            T+= 4 if (a,b)==(1,1) else min(s1,s2)
            D1+=c1; D2+=c2
        # condition: base(p) - min(D1,D2) > T - c0
        need = T - (2 if row=='row6' else 1) + min(D1,D2)   # base(p) must exceed this
        if best is None or need>best[0]: best=(need,cs,T,D1,D2)
    return best
R=int(sys.argv[1]) if len(sys.argv)>1 else 4
def pmin(need,row):
    for p in range(3,200,2):
        if all(p%q for q in range(3,int(p**.5)+1)):
            base=(2*p+2*R-2-(p+R)//2-(p-1)) if row=='row6' else (2*p+2*R-2-(p+R)//2-(p-1)//2)
            if base>need: return p
for row in ('row6','row34'):
    sh,ex=pickle.load(open(('survive_%s_4.log.shapes.pkl'%row) if R==4 else ('survive_out_%s_%d.log.shapes.pkl'%(row,R)),'rb'))
    print(row)
    for k,c in sorted(sh.items()):
        S=ex[k][4]
        z=[x for x in S if x[1]=='Z/Z']
        if not(z and z[0][3]==1): continue
        sides=sorted(x[2] for x in S if x[1]!='Z/Z')
        assert all(x[0]=='sh' for x in S)
        b=worst(sides,row)
        print(' ',sides,'need base >',b[0],'(T=%d D=%d,%d)'%b[2:],'-> p >=',pmin(b[0],row))
