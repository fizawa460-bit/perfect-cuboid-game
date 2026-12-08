"""Step 1: which (P1,P2) (leg k unramified over the pair P_k of B) are compatible with delta=4 (1,3).
B indices: 0:0 1:inf 2:1 3:-1 4:i 5:-i ; labels chi0={0,1} chi'={2,3} chi''={4,5}.
Constraints (README s1): o_k(b) = #simple points of p_k over b, o_k(b)=n_k on P_k, o_k(b) == n_k mod 2,
sum o_k = 2n_k+4 ; label sums: c1(chi0)=c2(chi0)=c>=2, c1(chi')=c2(chi')=c'>=2, c2(chi'')=c1(chi'')+2.
Even leg with o=4 at one point needs n=0 mod 4 (Lambda in 2Lambda_Q). Symmetry: (Z/2)^3 swapping inside each label."""
import itertools, sys, collections
LAB=[0,0,1,1,2,2]; NM=['0','oo','1','-1','i','-i']
def ovecs(n,P):
    Qs=[b for b in range(6) if b not in P]
    for rest in itertools.product(range(0,5),repeat=4):
        if sum(rest)!=4: continue
        if any((r-n)%2 for r in rest): continue
        o=[0]*6
        for b in P: o[b]=n
        for b,r in zip(Qs,rest): o[b]=r
        if any(o[b]>n for b in range(6)): continue
        if 4 in rest and n%4: continue
        yield tuple(o)
def labsum(o): return [o[0]+o[1],o[2]+o[3],o[4]+o[5]]
SYM=[]
for s in itertools.product([0,1],repeat=3):
    SYM.append([b^1 if s[LAB[b]] else b for b in range(6)])
def canon(P1,P2,o1,o2):
    best=None
    for g in SYM:
        key=(tuple(sorted(g[b] for b in P1)),tuple(sorted(g[b] for b in P2)),
             tuple(o1[g.index(b)] for b in range(6)),tuple(o2[g.index(b)] for b in range(6)))
        best=key if best is None or key<best else best
    return best
def typ(P):
    l=sorted(LAB[b] for b in P)
    return 'L'+'0\'"'[l[0]] if l[0]==l[1] else 'M'+''.join('0\'"'[x] for x in l)
def classify(a):
    pairs=list(itertools.combinations(range(6),2)); out=set()
    for P1 in pairs:
        for P2 in pairs:
            for o1 in ovecs(a,P1):
                for o2 in ovecs(a+1,P2):
                    s1,s2=labsum(o1),labsum(o2)
                    if s1[0]!=s2[0] or s1[1]!=s2[1] or s2[2]!=s1[2]+2: continue
                    if s1[0]<2 or s1[1]<2: continue
                    out.add(canon(P1,P2,o1,o2))
    return sorted(out)
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    for a in range(lo,hi+1):
        res=classify(a); T=collections.Counter((typ(r[0]),typ(r[1])) for r in res)
        print(f"a={a}: {len(res)} classes; by (type1,type2): {dict(sorted(T.items()))}")
        if a<=6 or a in (7,8):
            for r in res:
                print("   P1=",[NM[b] for b in r[0]],"P2=",[NM[b] for b in r[1]],"o1=",r[2],"o2=",r[3],"c,c',c''=",labsum(r[2]))
