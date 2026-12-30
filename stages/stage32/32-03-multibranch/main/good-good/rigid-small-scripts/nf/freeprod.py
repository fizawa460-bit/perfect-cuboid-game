# Free products of finite letter-generated subgroups A, B of Gamma (in a Galois-conjugate embedding):
# A, B finite (dihedral) fix points o_A, o_B of H^3.  With d = d(o_A,o_B), delta_A = min over a != 1 of the angle at o_A
# between o_B and a.o_B (and delta_B likewise), if  artanh(cos(delta_A/2)) + artanh(cos(delta_B/2)) < d,
# the plane perpendicular to [o_A,o_B] at the right point gives ping-pong discs: <A,B> = A*B.
import sys,os,itertools,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from certify_fast import lift
def sl2(m): return np.array(m,dtype=complex)
def closure(gens,cap=200):
    I=np.eye(2,dtype=complex); G=[I]
    def has(M): return any(min(np.abs(M-X).max(),np.abs(M+X).max())<1e-8 for X in G)
    fr=[I]
    while fr:
        nf=[]
        for X in fr:
            for g in gens:
                Y=g@X
                if not has(Y): G.append(Y); nf.append(Y)
        fr=nf
        if len(G)>cap: return None
    return G
def fixpt(G):
    P=sum(g@g.conj().T for g in G); P=P/np.sqrt(np.linalg.det(P).real); return P
def ch(P,Q): return (np.trace(np.linalg.inv(P)@Q).real)/2
def test(Ga,Gb):
    PA,PB=fixpt(Ga),fixpt(Gb); c=ch(PA,PB)
    if c<1+1e-9: return None
    d=np.arccosh(c); s2=c*c-1
    def delta(G,P,Q):
        best=np.pi
        for g in G:
            if min(np.abs(g-np.eye(2)).max(),np.abs(g+np.eye(2)).max())<1e-8: continue
            Qg=g@Q@g.conj().T; c12=ch(Q,Qg)
            cphi=(c*c-c12)/s2; best=min(best,np.arccos(np.clip(cphi,-1,1)))
        return best
    dA=delta(Ga,PA,PB); dB=delta(Gb,PB,PA)
    if dA<1e-6 or dB<1e-6: return (d,dA,dB,np.inf)
    need=np.arctanh(np.cos(dA/2))+np.arctanh(np.cos(dB/2))
    return (d,dA,dB,need)
def run(O):
    L={'a':lift(np.eye(3)[0]),'b':lift(np.eye(3)[1]),'c':lift(np.eye(3)[2]),'x':lift(O[:,0]),'y':lift(O[:,1]),'z':lift(O[:,2])}
    L={k:sl2(v) for k,v in L.items()}
    subs={}
    for p in 'abc':
        for q in 'xyz':
            G=closure([L[p],L[q]])
            if G is not None: subs[p+q]=G
    for k in ('abc','xyz'):
        subs[k]=closure([L[ch_] for ch_ in k])
    out=[]
    for s1,s2 in itertools.combinations(subs,2):
        if set(s1)&set(s2): continue
        r=test(subs[s1],subs[s2])
        if r: out.append((s1,len(subs[s1])//2,s2,len(subs[s2])//2,round(r[0],4),round(r[3],4),r[3]<r[0]-1e-6))
    return out
for fn in sys.argv[1:]:
    name=None;k=0
    for line in open(fn):
        line=line.strip()
        if not line: continue
        if line.startswith('#'): name=line[2:]; k=0; continue
        k+=1
        if line=='REAL': continue
        v=[float(x) for x in line.split()]
        z=[complex(v[2*i],v[2*i+1]) for i in range(9)]
        O=np.array(z).reshape(3,3).T
        for r in run(O): print(name,k,r)
