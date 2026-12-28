# independent check of the PC certificate dump (no exact2d code)
import sys,json,gzip,glob,math,pickle,random,subprocess
from fractions import Fraction as Fr
D=sys.argv[1]; n=5
def lin(a):
    d={():a[n]}
    for i in range(n):
        if a[i]: d[(i,)]=a[i]
    return d
def mul(a,b):
    R={}
    for i in range(n+1):
        for j in range(n+1):
            if a[i]==0 or b[j]==0: continue
            k=tuple(sorted(x for x in (i,j) if x<n)); R[k]=R.get(k,0)+a[i]*b[j]
    return R
def cols_of(cs):
    C=[{():Fr(1)}]+[lin(g) for g in cs]
    for i in range(len(cs)):
        for j in range(i,len(cs)): C.append(mul(cs[i],cs[j]))
    return C
def P_of(F):
    Q={}
    for k,v in F.items():
        i,j=map(int,k.split(',')); kk=tuple(sorted(x for x in (i,j) if x>=0)); Q[kk]=Q.get(kk,0)+Fr(v)
    return Q
def farkas_ok(cs,fk):
    y={int(k):Fr(v) for k,v in fk.items()}
    if any(v<0 for v in y.values()): return False
    tot=[sum(y.get(k,0)*cs[k][i] for k in y) for i in range(n+1)]
    return all(t==0 for t in tot[:n]) and tot[n]==-1
def rounded_ok(cs,rows):
    allowed=set()
    for g in cs:
        den=1
        for x in g: den=den*x.denominator//math.gcd(den,x.denominator)
        a=[int(x*den) for x in g[:n]]; b=g[n]*den; gg=0
        for v in a: gg=math.gcd(gg,abs(v))
        if gg: allowed.add(tuple(v//gg for v in a)+(math.floor(b/gg),))
    return all(tuple(int(x) for x in r) in allowed for r in rows)
stat={'leaf':0,'empty':0,'bad_identity':0,'neg_mult':0,'bad_round':0,'bad_farkas':0,'fail':0}; meth={}
LEAVES=[]
for f in sorted(glob.glob(D+'/certs/part_*.jsonl.gz')):
    for line in gzip.open(f,'rt'):
        r=json.loads(line); cs=[tuple(Fr(x) for x in g) for g in r['c']]
        if r['kind']=='empty':
            stat['empty']+=1
            if not farkas_ok(cs,r['farkas']): stat['bad_farkas']+=1
            continue
        stat['leaf']+=1; m=r['method']; meth[m]=meth.get(m,0)+1
        LEAVES.append((cs,r['mods'],r['F']))
        if m=='FAIL': stat['fail']+=1; continue
        if m=='cg_empty':
            rows=[tuple(Fr(x) for x in g) for g in r['rows']]
            if not rounded_ok(cs,rows): stat['bad_round']+=1
            if not farkas_ok(rows,r['farkas']): stat['bad_farkas']+=1
            continue
        base=cs
        if m=='handelman_cg':
            base=[tuple(Fr(x) for x in g) for g in r['rows']]
            if not rounded_ok(cs,base): stat['bad_round']+=1
        C=cols_of(base); R={}
        for k,x in r['cert'].items():
            x=Fr(x)
            if x<0: stat['neg_mult']+=1
            for mm,v in C[int(k)].items(): R[mm]=R.get(mm,0)+x*v
        Q=P_of(r['F'])
        if any(R.get(mm,0)!=Q.get(mm,0) for mm in set(R)|set(Q)): stat['bad_identity']+=1
print('methods',meth); print(stat)
pickle.dump(LEAVES,open('leaves.pkl','wb'))
