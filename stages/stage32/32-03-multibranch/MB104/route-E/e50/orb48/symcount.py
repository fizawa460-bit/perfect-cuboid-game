# count legs fixed by target symmetries (tau∘f ≅ f) using a source-Mobius-invariant fingerprint
import numpy as np, pickle, sys
from collections import Counter
fn=sys.argv[1]
d=pickle.load(open(fn,'rb')); covs=[c for c,_ in d['covers']]
if len(sys.argv)>2 and sys.argv[2]:
    h=pickle.load(open(sys.argv[2],'rb'))
    if 'sols' in h: covs+=[np.asarray(v)[:16] for v in h['sols']]
    else: covs+=[np.concatenate([v[0],v[1]]) for v in h.values()]
V=np.array(covs); S=len(V); print(fn,d.get('prof'),'covers',S)
def simple_root(T):
    r=np.roots(T[::-1]); 
    # simple root = the one whose nearest neighbour is farthest
    nn=[min(abs(r[i]-r[j]) for j in range(len(r)) if j!=i) for i in range(len(r))]
    return r[int(np.argmax(nn))]
def fp(P,Q):
    z=np.roots(P[::-1]); a=simple_root(P-1j*Q); b=simple_root(P+1j*Q)
    t=(z-a)/(z-b); e=np.poly(t); e1,e2,e3,e7=-e[1],e[2],-e[3],-e[7]
    return np.array([e1**7/e7, e2**7/e7**2, e3**7/e7**3])
F=np.array([fp(v[:8],v[8:]) for v in V])
def ident(G):
    D=sum(np.abs(G[:,None,k]-F[None,:,k])/(1+np.abs(F[None,:,k])) for k in range(3))
    j=D.argmin(1); s=np.sort(D,1); return j,s[:,0],s[:,1]
j,d0,d1=ident(F); print('self ok',(j==np.arange(S)).all(),'min 2nd',d1.min())
syms={'-w':lambda P,Q:(-P,Q),'1/w':lambda P,Q:(Q,P),'-1/w':lambda P,Q:(-Q,P),'(1-w)/(1+w)':lambda P,Q:(Q-P,Q+P)}
for name in sys.argv[3].split(','):
    G=np.array([fp(*syms[name](v[:8],v[8:])) for v in V]); j,d0,d1=ident(G)
    bij=len(set(j))==S; fixed=[s for s in range(S) if j[s]==s]
    print(name,'bijective',bij,'max ratio match/2nd',(d0/d1).max(),'fixed',len(fixed),flush=True)
    pickle.dump((j,fixed),open(f'e50/orb48/sym_{d.get("prof")}_{name.replace("/","d")}.pkl','wb'))
r=d0/d1; print('ratio>0.1:',int((r>0.1).sum()),' ratio>0.01:',int((r>0.01).sum()))
bad=np.where(r>0.1)[0]; print('bad idx',bad[:40]); print('bad among fixed?',[b for b in bad if j[b]==b])
# involution check on well-matched
good=np.where(r<0.01)[0]; print('involution on good', all(j[j[s]]==s for s in good if r[j[s]]<0.01))
