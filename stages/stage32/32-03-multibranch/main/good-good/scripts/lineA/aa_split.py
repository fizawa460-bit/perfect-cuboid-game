# Split the Lemma-F-admissible pairs where BOTH types are L2 (two points with k=n/2; all legs q_ab o phi)
# by how the k=n/2 point sets of the two legs meet (over all admissible representatives (A,t2)):
#   'common-opp' : the two legs have a common k=m pair that is an opposite pair (same label)  -> common outer q
#   'common-adj' : a common k=m pair, not opposite
#   'disjoint-ish': no common pair of k=m points
# usage: python3 aa_split.py n
import sys, os, itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pairs as P
NP=P.NP
n=int(sys.argv[1]); m=n//2
S=P.load(n); cls,flag=P.classes(n,S); reps=sorted(cls)
OPP={frozenset(p) for p in NP.PAIRS}
def mset(t): return {i for i in range(6) if t[i]==m}
for r in NP.ROWS:
    cnt={}
    for i,A in enumerate(reps):
        for B in reps[i:]:
            if flag[A]!='ALL' or flag[B]!='ALL': continue
            kinds=set()
            for t2 in cls[B]:
                if not NP.admissible(n,A,t2,NP.CONF[r]): continue
                c=mset(A)&mset(t2)
                prs=[frozenset(x) for x in itertools.combinations(sorted(c),2)]
                if any(p in OPP for p in prs): kinds.add('common-opp')
                elif prs: kinds.add('common-adj')
                else: kinds.add('no-common')
            if kinds:
                k='+'.join(sorted(kinds)); cnt[k]=cnt.get(k,0)+1
    print(n,r,cnt)
