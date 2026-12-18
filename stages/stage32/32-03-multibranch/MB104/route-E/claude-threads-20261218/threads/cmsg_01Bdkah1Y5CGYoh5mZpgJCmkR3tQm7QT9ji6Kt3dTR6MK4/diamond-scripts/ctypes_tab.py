"""Per-type cluster receipts: TOTAL R_T(S) (=|S| * clusters.receipt) for all P-subsets (generic Lemma K labels)."""
import math, itertools, sys, clusters
def table(s, N):
    out={}
    for name,(us,links) in clusters.TYPES.items():
        if name=='diamond': continue
        m=len(links); d={}
        for k in range(1,m+1):
            for S in itertools.combinations(range(m),k):
                d[S]=len(S)*clusters.receipt(us,links,S,s,N)
        out[name]=d
    return out
if __name__=='__main__':
    s=float(sys.argv[1]); t=table(s,1<<14)
    for k,v in t.items(): print(s,k,"min avg %.4f"%min(val/len(S) for S,val in v.items()))
