# 失敗した葉の「合計の見積もりが下がっていく方向」に沿って、遠くの点の Δ_G を fev（事象の式から直接数える）で数える
import sys,re,glob,os,itertools,pickle,subprocess,json
from fractions import Fraction as Fr
ERR=sys.argv[1]; PC=sys.argv[2]; groups=sys.argv[3].split(',')
G,_=pickle.load(open(PC+'/groups_rat7.pkl','rb'))
pts=[]; meta=[]
for f in sorted(glob.glob(ERR+'/c_g*.err')):
    n=os.path.basename(f)[2:-4]
    if n[1:5] not in groups: continue
    t=open(f).read()
    if 'too deep' in t or 'ACC' not in t: continue
    X=[Fr(x) for x in re.search(r'X ([^\n]*)',t).group(1).split()]
    acc=[float(x) for x in re.search(r'ACC ([^\n]*)',t).group(1).split()]
    rows=[]
    for l in t.split('\n'):
        if '<=' in l:
            a,b=l.split('<='); rows.append(([Fr(x) for x in a.split()],Fr(b.strip())))
    r=[int(ch) for ch in n[-5:]]
    X0=[int(x) for x in X] if all(x.denominator==1 for x in X) else None
    if X0 is None:  # 分数点: 領域内の近い整数点を探す
        for dd in itertools.product(range(-1,3),repeat=5):
            y=[int(x)+e for x,e in zip(X,dd)]
            if all(sum(a*v for a,v in zip(A,y))<=b for A,b in rows): X0=y;break
    if X0 is None: continue
    dirs=[]
    for d in itertools.product(range(-3,4),repeat=5):
        if not any(d): continue
        if all(sum(a*v for a,v in zip(A,d))<=0 for A,b in rows):
            sl=sum(a*v for a,v in zip(acc[:5],d))
            if sl<0: dirs.append((sl/sum(abs(v) for v in d),d))
    dirs.sort()
    for sl,d in dirs[:6]:
        for k in (0,1,2,4,8,16,32,64,128,256):
            x=[X0[i]+k*d[i] for i in range(5)]
            sig=2*x[0]+r[0]; tau=2*x[1]+r[1]; c=[2*x[2+i]+r[2+i] for i in range(3)]
            s,tt=2*sig,2*tau
            if s<0 or tt<0 or c[0]<1 or c[1]<c[0] or c[2]<c[1]: continue
            W={2*(p*c[0]+q*c[1]+u*c[2])-2 for p in (1,-1) for q in (1,-1) for u in (1,-1)}
            if s+tt in W and s>0 and tt>0: continue
            pts.append((s,tt,*c)); meta.append((n,d,k))
inp='\n'.join(' '.join(map(str,p)) for p in pts)+'\n'
open('rays_in.txt','w').write(inp)
json.dump(meta,open('rays_meta.json','w'))
print(len(pts))
