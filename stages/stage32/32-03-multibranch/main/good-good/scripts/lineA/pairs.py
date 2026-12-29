# Count type pairs allowed by Lemma F (needpairs.py's exact admissibility, j>=0 included) where both types contain small legs.
# (a,a) rows 3-6: unordered pairs of 24-classes {A,B} (A=B allowed), as in needpairs.py but without the equal-size condition.
# Row 2 (and row 1 for comparison): degrees (n-1, n); pairs (class A of deg n-1, class B of deg n).
# usage: python3 pairs.py n [n ...]   needs logs/small_n.tsv (smalltypes.py or compose12.py for n=12)
import sys, os, itertools
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../../reductions/bridge-scripts'))
import needpairs as NP
def load(n):
    S={}
    for l in open(os.path.join(D,'logs',f'small_{n}.tsv')):
        if l.startswith('type'): continue
        w=l.split('\t'); S[w[0]]=(int(w[1]),int(w[2]))   # classes, small
    return S
def classes(n,S):
    mx=n//2; cls={}
    for t in itertools.product(range(mx+1),repeat=6):
        if sum(t)!=2*n-2: continue
        key=''.join(map(str,sorted(t)))
        tot,sm=S.get(key,(0,0))
        if tot==0: continue
        cls.setdefault(min(NP.act(g,t) for g in NP.G),[]).append(t)
    flag={}
    for A in cls:
        tot,sm=S[''.join(map(str,sorted(A)))]
        flag[A]='ALL' if sm==tot else ('some' if sm>0 else 'none')
    return cls,flag
def rows_aa(n):
    S=load(n); cls,flag=classes(n,S); reps=sorted(cls)
    res={}
    for r in NP.ROWS:
        cnt={'all':0,'ss':0,'AA':0,'Asome':0,'somesome':0}; lst=[]
        for i,A in enumerate(reps):
            for B in reps[i:]:
                if not any(NP.admissible(n,A,t2,NP.CONF[r]) for t2 in cls[B]): continue
                cnt['all']+=1
                fa,fb=flag[A],flag[B]
                if fa!='none' and fb!='none':
                    cnt['ss']+=1; lst.append((A,B,fa,fb))
                    if fa=='ALL' and fb=='ALL': cnt['AA']+=1
                    elif 'ALL' in (fa,fb): cnt['Asome']+=1
                    else: cnt['somesome']+=1
        res[r]=(cnt,lst)
    return res
# row 1/2 configurations: leg1 (deg n-1) has 1 point of Omega, leg2 (deg n) has 3; labels even; delta = 2 (row1) or 4 (row2)
def conf13(delta):
    out=set()
    for al in range(3):
        for b in itertools.product(range(3),repeat=3):
            labs=[al]+list(b)
            if any(labs.count(x)%2 for x in range(3)): continue
            if len(set(labs))!=(1 if delta==2 else 2): continue
            c1=[0,0,0]; c1[al]+=1; c2=[0,0,0]
            for x in b: c2[x]+=1
            out.add((tuple(c1),tuple(c2)))
    return out
def adm13(n,t1,t2,conf):
    o1=NP.o(n-1,t1); o2=NP.o(n,t2)
    for c1,c2 in conf:
        j1=[o1[x]-c1[x] for x in range(3)]; j2=[o2[x]-c2[x] for x in range(3)]
        if j1==j2 and min(j1)>=0: return True
    return False
def rows_13(n):
    S1=load(n-1); S2=load(n); c1,f1=classes(n-1,S1); c2,f2=classes(n,S2)
    res={}
    for name,delta in (('row1 (1,3) d2',2),('row2 (1,3) d4',4)):
        conf=conf13(delta); cnt={'all':0,'ss':0,'AA':0}; lst=[]
        for A in sorted(c1):
            for B in sorted(c2):
                if not any(adm13(n,A,t2,conf) for t2 in c2[B]): continue
                cnt['all']+=1
                if f1[A]!='none' and f2[B]!='none':
                    cnt['ss']+=1; lst.append((A,B,f1[A],f2[B]))
                    if f1[A]=='ALL' and f2[B]=='ALL': cnt['AA']+=1
        res[name]=(cnt,lst)
    return res
if __name__=='__main__':
    verbose='-v' in sys.argv
    for a in sys.argv[1:]:
        if a=='-v': continue
        if a.startswith('r2:'):
            n=int(a[3:]); R=rows_13(n); print(f'degrees ({n-1},{n})')
        else:
            n=int(a); R=rows_aa(n); print(f'n={n}')
        for r,(cnt,lst) in R.items():
            print('  ',r,cnt)
            if verbose:
                for x in lst: print('      ',''.join(map(str,x[0])),''.join(map(str,x[1])),x[2],x[3])
