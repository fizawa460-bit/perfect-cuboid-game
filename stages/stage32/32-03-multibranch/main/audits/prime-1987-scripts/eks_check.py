# Independent check of the Edmonds-Kulkarni-Stong product lemma used in K1/K1'/S1:
# for classes A,B of S_n with v(A)+v(B) <= n-1 there are a in A, b in B with v(ab) = v(A)+v(B).
import itertools, sys
def cyc(perm):
    n=len(perm); seen=[0]*n; c=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=perm[j]; l+=1
            c.append(l)
    return tuple(sorted(c,reverse=True))
def v(t): return sum(x-1 for x in t)
for n in range(2,int(sys.argv[1])+1):
    perms=list(itertools.permutations(range(n)))
    bycls={}
    for q in perms: bycls.setdefault(cyc(q),[]).append(q)
    classes=list(bycls); bad=0; tested=0
    for A in classes:
        a=bycls[A][0]
        for B in classes:
            if v(A)+v(B)>n-1: continue
            tested+=1
            ok=any(v(cyc(tuple(a[b[i]] for i in range(n))))==v(A)+v(B) for b in bycls[B])
            if not ok: bad+=1; print('FAIL',n,A,B)
    print('n',n,'pairs',tested,'fail',bad,flush=True)
