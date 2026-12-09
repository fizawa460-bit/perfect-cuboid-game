import pickle,mpmath as mp
mp.mp.dps=160
r=pickle.load(open('h7_112233_150.pkl','rb'))
V=[[mp.mpc(s.replace('j','*1j').strip('()').replace('*1j','j')) if False else mp.mpmathify(complex(0)) for s in c] for c,e in r][:0]
def P(s):
    s=s.strip('()').replace(' ','')
    k=max(s.rfind('+'),s.rfind('-'))
    while s[k-1] in 'eE': k=max(s.rfind('+',0,k-1),s.rfind('-',0,k-1))
    return mp.mpc(mp.mpf(s[:k]),mp.mpf(s[k:-1]))
V=[[P(s) for s in c] for c,e in r]
def nd(idx): return len(set(tuple(mp.nstr(v[i],40) for i in idx) for v in V))
print('entries',len(V),'full',nd(range(6)),'n0',nd([0]),'n1',nd([1]),'n2',nd([2]),'d0',nd([3]),'d1',nd([4]),'d2',nd([5]))
# symmetry f(x)->-f(-x): N(x)->(-1)^3 N(-x) monic: n0->-n0? check pairing on n1
keys={}
for v in V: keys.setdefault(mp.nstr(v[1],40),[]).append(v)
pairs=[g for g in keys.values() if len(g)==2]
ok=all(abs(a[0]+b[0])<mp.mpf(10)**-100 and abs(a[2]+b[2])<mp.mpf(10)**-100 for a,b in pairs)
print('n1 groups sizes',sorted(set(len(g) for g in keys.values())),'pairs differ by sign of n0,n2:',ok)
import collections
idx={mp.nstr(v[0],30):i for i,v in enumerate(V)}
nopart=0; self_=0; dist=[]
for i,v in enumerate(V):
    j=idx.get(mp.nstr(-v[0],30))
    if j is None: nopart+=1; continue
    w=V[j]; dd=max(abs(w[0]+v[0]),abs(w[1]-v[1]),abs(w[2]+v[2]),abs(w[3]+v[3]),abs(w[4]-v[4]),abs(w[5]+v[5]))
    dist.append(float(mp.log10(dd+mp.mpf(10)**-200)))
    if j==i: self_+=1
print('no partner',nopart,'self',self_,'max log10 partner mismatch',max(dist) if dist else None)
# n1 near-collisions
s=sorted(V,key=lambda v:(float(v[1].real),float(v[1].imag)))
import itertools
md=min(abs(a[1]-b[1]) for a,b in zip(s,s[1:]) if abs(a[1]-b[1])>mp.mpf(10)**-100)
print('min nonzero n1 gap (adjacent sorted)',mp.nstr(md,5))
