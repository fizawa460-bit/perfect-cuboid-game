# Is the type-stabiliser of the Veech group image "big" on each type T?  (Jordan test)
# transitive on T + an element whose restriction to T has a prime cycle l with |T|/2 < l <= |T|-3  =>  contains Alt(T).
import sys, pickle, random
import numpy as np
p=int(sys.argv[1])
D=pickle.load(open('/home/user/legs_%d.pkl'%p,'rb'))
arrof=D['arrof']; N=len(arrof)
R=np.array(D['R']); P=np.array(D['P'])
Ri=np.argsort(R); Pi=np.argsort(P)
gens=[R,P,Ri,Pi]
types=sorted(set(arrof))
idx={t:np.array([i for i in range(N) if arrof[i]==t]) for t in types}
def isprime(x): return x>1 and all(x%q for q in range(2,int(x**.5)+1))
random.seed(7)
reps={}
for t in types:
    key=tuple(sorted(t))  # just to print one per class
done=set()
for t in types:
    T=idx[t]; d=len(T)
    # skip types D4-equivalent to an already done one (same class -> same answer)
    cls=frozenset([t, t[1:]+t[:1], t[2:]+t[:2], t[3:]+t[:3]] + [ (s[0],s[3],s[2],s[1]) for s in [t, t[1:]+t[:1], t[2:]+t[:2], t[3:]+t[:3]]])
    if cls & done: continue
    done|=cls
    stab=[]; found=None; tries=0
    pos=-np.ones(N,dtype=np.int64); pos[T]=np.arange(d)
    while (len(stab)<6 or found is None) and tries<4000:
        tries+=1
        g=np.arange(N)
        for _ in range(random.randint(5,40)): g=gens[random.randrange(4)][g]
        img=g[T]
        if not all(arrof[i]==t for i in img[:5]) : continue
        if not np.all(pos[img]>=0): continue
        h=pos[img]   # perm of range(d)
        stab.append(h)
        # cycle structure
        seen=np.zeros(d,bool)
        for s in range(d):
            if seen[s]: continue
            j=s;l=0
            while not seen[j]: seen[j]=True; j=h[j]; l+=1
            if isprime(l) and 2*l>d and l<=d-3: found=l
    # transitivity of <stab> on T
    reach={0}; st=[0]
    while st:
        x=st.pop()
        for h in stab:
            y=int(h[x])
            if y not in reach: reach.add(y); st.append(y)
    print('p=%d type %s |T|=%d: %d type-preserving random elements, <them> transitive on T: %s, prime cycle > |T|/2: %s'%(p,''.join(map(str,t)),d,len(stab),len(reach)==d,found))
