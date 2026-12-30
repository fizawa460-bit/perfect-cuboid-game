exec(open('covers4s.py').read().split('res={}\ntot=0')[0])
exec(open('invsearch.py').read().split('def search')[0])
src=open('close4.py').read()
exec(src[src.index('def cr(p)'):src.index('res=pickle.load')])
exec(src[src.index('rz=np.exp'):src.index('def add(pq)')])
import pickle
res=pickle.load(open('covers4_pre.pkl','rb'))
store={}
def add(pq):
    tt,v=inv2(pq)
    if tt is None or not valid(pq[0],pq[1],tt): return False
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
        if add(pq): queue.append(pq)
print('after closure',sum(len(v) for v in store.values()))
mis=[(tt,len(store.get(tt,[])),c) for tt,c in need.items() if len(store.get(tt,[]))!=c]
print('mismatch',mis)
pickle.dump({tt:[pq for _,pq in L] for tt,L in store.items()},open('covers4_final.pkl','wb'))
