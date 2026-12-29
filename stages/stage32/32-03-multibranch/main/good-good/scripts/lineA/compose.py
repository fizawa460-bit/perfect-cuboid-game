# Types of decomposable legs f = h o g (deg h = d >= 2 outer, deg g = e >= 2 inner, n = d e).
# h: degree-d leg over B, kappa_b double points over b (sum 2d-2, existence: Ncon(d,kappa) > 0).
# g: degree-e genus-0 map with only double points, branched at simple points y of h over B, r_y double points
#    (sum r_y = 2e-2, existence: Ncon(e, r's) > 0).  Over a double point of h, g must be unramified (index <= 2).
# Then k_b = e*kappa_b + sum_{y simple over b} r_y.  (Luroth: imprimitive Mon on genus-0 source <=> decomposable.)
# usage: python3 compose.py check   (compare with legs.c imprimitive types n=6,8,9,10)
#        python3 compose.py 12      (write logs/small_12.tsv: types with a small leg = decomposable or M12 (GG-1))
import sys, os, itertools
from functools import lru_cache
from math import factorial
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../../audits/audit2-scripts'))
from hurw_ind import Ncon
@lru_cache(None)
def exists(deg,ks):
    ks=tuple(sorted(k for k in ks if k>0))
    if sum(ks)!=2*deg-2 or any(2*k>deg for k in ks): return False
    return Ncon(deg,ks)>0
def gdata(e):
    # realizable multisets of r's (each 1..e//2, sum 2e-2)
    out=[]
    def rec(rem,mx,cur):
        if rem==0:
            if exists(e,tuple(cur)): out.append(tuple(cur))
            return
        for r in range(min(rem,mx),0,-1): rec(rem-r,r,cur+[r])
    rec(2*e-2,e//2,[]); return out
def comp_types(n):
    res={}   # sorted k -> set of (d,e)
    for d in range(2,n):
        if n%d: continue
        e=n//d
        G=gdata(e)
        for kap in itertools.product(range(d//2+1),repeat=6):
            if sum(kap)!=2*d-2 or not exists(d,kap): continue
            slots=[d-2*x for x in kap]   # simple points of h over each b
            for rs in G:
                # distribute the multiset rs over the 6 b's with at most slots[b] values at b
                rs=list(rs)
                seen=set()
                def rec(i,assign):
                    if i==len(rs):
                        R=[sum(a) for a in assign]
                        k=tuple(sorted(e*kap[b]+R[b] for b in range(6)))
                        res.setdefault(k,set()).add((d,e)); return
                    for b in range(6):
                        if len(assign[b])<slots[b]:
                            assign[b].append(rs[i]); rec(i+1,assign); assign[b].pop()
                rec(0,[[] for _ in range(6)])
    return res
if __name__=='__main__':
    if sys.argv[1]=='check':
        for n in (6,8,9,10):
            C=comp_types(n)
            L=os.path.join(D,'logs',f'small_{n}.tsv')
            imp=set()
            for l in open(L):
                if l.startswith('type'): continue
                w=l.split('\t')
                if int(w[3])>0: imp.add(tuple(int(c) for c in w[0]))
            print(n,'composition types',len(C),'legs.c imprimitive types',len(imp),'equal' if set(C)==imp else ('DIFF',set(C)^imp))
    else:
        n=int(sys.argv[1]); C=comp_types(n)
        m12={tuple(sorted((4,4,4,4,6,0)))}
        with open(os.path.join(D,'logs',f'small_{n}.tsv'),'w') as f:
            f.write('type\tclasses\tsmall\timprim\tprimsmall\tnote\n')
            for k in itertools.combinations_with_replacement(range(n//2+1),6):
                if sum(k)!=2*n-2 or not exists(n,k): continue
                sm = k in C or k in m12
                L2 = sorted(k).count(n//2)>=2 if n%2==0 else False
                # classes column: 2 = 'some' marker, 1 = ALL marker (small==classes); 0 small = none
                if not sm: f.write(f"{''.join(map(str,k))}\t1\t0\t0\t0\tnone\n")
                elif L2: f.write(f"{''.join(map(str,k))}\t1\t1\t1\t0\tALL(L2) {sorted(C.get(k,[]))}\n")
                else: f.write(f"{''.join(map(str,k))}\t2\t1\t{int(k in C)}\t{int(k in m12)}\tsome? {sorted(C.get(k,[]))}{' M12' if k in m12 else ''}\n")
        print(open(os.path.join(D,'logs',f'small_{n}.tsv')).read())
