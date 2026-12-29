# For two legs f, f' (lists of (label, point)), find the largest number of label-matched odd points that some Mobius map
# mu (source change) brings into coincidence: |{v in O_f : mu(v) in O_f' with the same label}|.
# A solution of rows 3-6 needs >= j label-matched coincidences (j = 2n+2 for (2,2) rows, 2n+1 for (1,1) rows).
# Exhaustive: if the best matching set M has |M| >= |O|-3, one of 4 disjoint triples of O_f lies in M; we try every
# label-compatible ordered triple of O_f' as its image.
import sys, itertools, numpy as np
def load(fn):
    legs={}
    for line in open(fn):
        if line.startswith('#') or not line.strip(): continue
        k,lab,re,im=line.split(); legs.setdefault(int(k),[]).append((int(lab),complex(float(re),float(im))))
    return legs
def mob(z,w):
    # Mobius M with M(z_i)=w_i, as 2x2 matrix
    def to01inf(a,b,c):  # map a->0, b->1, c->inf
        return np.array([[ (b-c), -a*(b-c)],[ (b-a), -c*(b-a)]],dtype=complex)
    A=to01inf(*z); B=to01inf(*w)
    return np.linalg.inv(B)@A
def best(f,g,tol=1e-7):
    lf=np.array([l for l,_ in f]); zf=np.array([p for _,p in f])
    lg=np.array([l for l,_ in g]); zg=np.array([p for _,p in g])
    n=len(f); triples=[tuple(range(3*i,3*i+3)) for i in range(n//3)][:4] if n>=12 else None
    bestc=0
    for tr in triples:
        labs=[lf[i] for i in tr]
        cand=[ [j for j in range(len(g)) if lg[j]==labs[t]] for t in range(3)]
        for j0 in cand[0]:
            for j1 in cand[1]:
                if j1==j0: continue
                for j2 in cand[2]:
                    if j2 in (j0,j1): continue
                    M=mob([zf[i] for i in tr],[zg[j0],zg[j1],zg[j2]])
                    den=M[1,0]*zf+M[1,1]
                    img=(M[0,0]*zf+M[0,1])/den
                    # count matches
                    c=0
                    for i in range(n):
                        d=np.abs(zg-img[i])/(1+np.abs(zg))
                        ok=(d<tol)&(lg==lf[i])
                        if ok.any(): c+=1
                    if c>bestc: bestc=c
    return bestc
if __name__=="__main__":
    legs=load(sys.argv[1])
    conj={k:[(l,np.conj(p)) for l,p in v] for k,v in legs.items()}
    print("sanity (same leg):",[best(legs[k],legs[k]) for k in legs])
    print("within layer t, different legs:",{(a,b):best(legs[a],legs[b]) for a in legs for b in legs if a<b})
    print("t vs c(t) (conjugate legs):",{(a,b):best(legs[a],conj[b]) for a in legs for b in legs})

def best_all_labelings(f,g):
    out=0
    for perm in itertools.permutations(range(3)):
        gg=[(perm[l],p) for l,p in g]
        out=max(out,best(f,gg))
    return out
