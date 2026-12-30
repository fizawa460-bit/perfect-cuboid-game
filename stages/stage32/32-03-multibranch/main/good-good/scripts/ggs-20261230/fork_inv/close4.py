exec(open('covers4.py').read().split('res={}')[0])
exec(open('invsearch.py').read().split('def search')[0])
import pickle
def cr(p):
    def h(z): return (1.0+0j,0j) if z==complex('inf') else (z,1.0+0j)
    H=[h(z) for z in p]
    def det(u,v): return u[0]*v[1]-u[1]*v[0]
    return det(H[0],H[2])*det(H[1],H[3])/(det(H[0],H[3])*det(H[1],H[2]))
def inv2(pq):
    cps=critdata(*pq); labs=[which(val(*pq,c)) for c in cps]
    if None in labs: return None,None
    d={}
    for S in itertools.combinations(range(6),4):
        l=cr([cps[i] for i in S]); j=256*(l*l-l+1)**3/(l*l*(l-1)**2); jj=j/(1+abs(j))
        d.setdefault(tuple(sorted(labs[i] for i in S)),[]).append(jj)
    vec=[]
    for k in sorted(d):
        a=np.array(d[k]); vec+= [np.sum(a**e) for e in (1,2,3,4)]
    cc=Counter(labs); tt=tuple([(1,1,1,1),(2,1,1),(2,2)][cc[i]] for i in range(6))
    return tt,np.array(vec)
res=pickle.load(open('covers4.pkl','rb'))
store={}  # tt -> list of (vec,pq)
rz=np.exp(2j*np.pi*np.array([0.123,0.377,0.61]))*np.array([0.7,1.3,2.1])
def Fv(pq,z): return np.polyval(pq[0],z)/np.polyval(pq[1],z)
def match(p1,p2):
    c1=critdata(*p1); l1=[which(val(*p1,c)) for c in c1]
    c2=critdata(*p2); l2=[which(val(*p2,c)) for c in c2]
    c1=[c if c!=complex('inf') else 1e9 for c in c1]; c2=[c if c!=complex('inf') else 1e9 for c in c2]
    tri=[0,1,2]
    src=np.array([[c1[i],1] for i in tri],dtype=complex)
    for img in itertools.permutations(range(6),3):
        if any(l2[img[k]]!=l1[tri[k]] for k in range(3)): continue
        tgt=np.array([[c2[i],1] for i in img],dtype=complex)
        M=mob3(tgt[0][None],tgt[1][None],tgt[2][None])[0]@np.linalg.inv(mob3(src[0][None],src[1][None],src[2][None])[0])
        w=(M[0,0]*rz+M[0,1])/(M[1,0]*rz+M[1,1])
        a=Fv(p1,rz); b=Fv(p2,w)
        if np.max(np.abs(a-b)/(1+np.abs(a)))<1e-5: return True
    return False
def add(pq):
    tt,v=inv2(pq)
    if tt is None: return False
    L=store.setdefault(tt,[])
    for v2,pq2 in L:
        if len(v2)==len(v) and np.max(np.abs(v2-v))<1e-2 and match(pq,pq2): return False
    L.append((v,pq)); return True
for tt,l in res.items():
    for pq in l: add(pq)
print('dedup',sum(len(v) for v in store.values()),flush=True)
queue=[pq for L in store.values() for _,pq in L]
while queue:
    Pc,Qc=queue.pop()
    for T in OCT+['conj']:
        if isinstance(T,str): pq=(np.conj(Pc),np.conj(Qc))
        else:
            a,b,c,d=T.ravel(); pq=(a*Pc+b*Qc,c*Pc+d*Qc)
        if add(pq):
            queue.append(pq); print("new",inv2(pq)[0],sum(len(v) for v in store.values()),flush=True)
tot=sum(len(v) for v in store.values())
print('after closure',tot)
mis=[(tt,len(store.get(tt,[])),c) for tt,c in need.items() if len(store.get(tt,[]))!=c]
print('mismatch',mis)
pickle.dump({tt:[pq for _,pq in L] for tt,L in store.items()},open('covers4_closed.pkl','wb'))
