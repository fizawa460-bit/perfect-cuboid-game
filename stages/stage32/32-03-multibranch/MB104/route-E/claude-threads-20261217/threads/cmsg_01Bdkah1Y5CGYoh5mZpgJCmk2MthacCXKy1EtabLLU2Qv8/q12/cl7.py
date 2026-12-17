import numpy as np,sys
t=sys.argv[1]
a=np.load('/home/user/w/legs_7_%s.npy'%t)
n0=a[:,0]; d0=a[:,3]
P=np.stack([n0,d0],1)
def find(x):
    d=np.abs(P-x).max(1); j=d.argmin(); return d[j]/max(1,abs(x).max())
for name,f in [('iota',lambda n,d:(d**5/n**6,d**6/n**7)),('neg',lambda n,d:(-n,-d)),('conj',lambda n,d:(np.conj(n),np.conj(d)))]:
    miss=0
    for n,d in P:
        x=np.array(f(n,d)); e=find(x)
        if e>1e-6: miss+=1
    print(name,'miss',miss,'of',len(P))
print('n0 sample',n0[:3]); print('#n0 distinct',len(set(np.round(n0,6))))
