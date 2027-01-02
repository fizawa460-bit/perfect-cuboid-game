# Toy test of Theorem G/G+/G++ inequality: Gamma = V4*V4 acting on cosets Gamma/K, K = H1 (order 4) or <a> (order 2) or trivial.
import random, itertools
V=[1,2,3]  # nonidentity of V4: 1,2,3 with 1*2=3 etc (xor)
GENS=[(0,v) for v in V]+[(1,v) for v in V]
def mul_left(s,w):
    f,v=s
    if w and w[0][0]==f:
        nv=w[0][1]^v
        return w[1:] if nv==0 else ((f,nv),)+w[1:]
    return ((f,v),)+w
def ball(r):
    B=[()]; layers=[[()]]; seen={()}
    for j in range(r):
        nl=[]
        for w in layers[-1]:
            for s in GENS:
                x=mul_left(s,w)
                if x not in seen: seen.add(x); nl.append(x)
        layers.append(nl)
    sizes=[];c=0
    for L in layers: c+=len(L); sizes.append(c)
    return sizes
def coset(w,K):
    # K = 'H1' : strip trailing factor-0 letter; 'a' : strip trailing (0,1); 'triv'
    if K=='H1' and w and w[-1][0]==0: return w[:-1]
    if K=='a' and w and w[-1]==(0,1): return w[:-1]
    if K=='a' and w and w[-1][0]==0 and w[-1][1]!=1:
        # (0,v) with v in {2,3}: (0,v)K = {(0,v),(0,v^1)} -> canonical min
        return w[:-1]+((0,min(w[-1][1],w[-1][1]^1)),)
    return w
def act(s,c,K): return coset(mul_left(s,c),K)
kof={'H1':4,'a':2,'triv':1}
random.seed(1)
B=ball(14)
viol=0;tests=0
for K in ['triv','a','H1']:
    k=kof[K]
    for t in range(300):
        # grow random connected set of cosets
        X={coset((),K)}
        size=random.randint(3,40)
        while len(X)<size:
            c=random.choice(list(X)); s=random.choice(GENS); X.add(act(s,c,K))
        N=len(X)
        a=max(sum(1 for c in X if act(s,c,K) not in X) for s in GENS)
        S=0
        for r in range(0,len(B)):
            if a*r>N: break
            tests+=1
            # G++ : |B(r)|(N-ar) <= kN^2 - a*sum_{j<r}|B(j)|
            if B[r]*(N-a*r) > k*N*N - a*S: viol+=1; print('VIOL',K,N,a,r)
            S+=B[r]
print('tests',tests,'violations',viol)
