# toy check of the one-sided count (補題C′ の補い, #2000) in Gamma = C2 * V4 (free product, reduced words)
import random, itertools
A='a'; V=[1,2,3]
def mul(s,w):
    if w and ((s==A and w[0]==A) or (s!=A and w[0]!=A)):
        if s==A: return w[1:]
        t=s^w[0]; return w[1:] if t==0 else (t,)+w[1:]
    return (s,)+w
def ball(r):
    B={():0}; fr=[()]
    for l in range(1,r+1):
        nf=[]
        for w in fr:
            for s in [A]+V:
                x=mul(s,w)
                if x not in B: B[x]=l; nf.append(x)
        fr=nf
    return B
random.seed(1); bad=0; trials=0
for trial in range(400):
    R=random.randint(2,6); B=ball(R)
    # random F closed under left mult by H1={1,a}; and growing random walk to be "connected"
    F=set(); w=()
    for _ in range(random.randint(3,40)):
        w=mul(random.choice(V+[A]),w); F.add(w); F.add(mul(A,w))
    a1=max(len({mul(s,x) for x in F}-F) for s in V)
    assert all(len({mul(A,x) for x in F}-F)==0 for _ in [0])
    for r in range(1,R+1):
        Br=[g for g,l in B.items() if l<=r]
        def img(g,x):
            for s in reversed(g): x=mul(s,x)
            return x
        lhs=sum(len({img(g,x) for x in F}-F) for g in Br)
        upper=a1*sum((B[g]+1)//2 for g in Br)      # a1 * ceil(l/2)
        lower=len(F)*(len(Br)-len(F))
        trials+=1
        if not (lower<=lhs<=upper): bad+=1; print('FAIL',r,len(F),lhs,lower,upper)
print('trials',trials,'failures',bad)
