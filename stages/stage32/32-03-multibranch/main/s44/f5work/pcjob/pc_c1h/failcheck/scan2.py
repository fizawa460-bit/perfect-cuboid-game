import sys,os,pickle,glob,math,itertools,subprocess
from fractions import Fraction as Fr
W=sys.argv[1]; K=int(sys.argv[2]); n=5
G=pickle.load(open(W+'/pcjob/groups_comb.pkl','rb'))[0][2000]
pts={}; meta=[]
for fn in sorted(glob.glob(W+'/pcjob/out_c1h/inst/*.fail')):
    cell=os.path.basename(fn)[:-5]; rr=[int(x) for x in cell.split('_')[1]]
    for k,(c,F) in enumerate(pickle.load(open(fn,'rb'))):
        rows=[]
        for g in c:
            d=1
            for x in g: d=d*Fr(x).denominator//math.gcd(d,Fr(x).denominator)
            rows.append([int(Fr(x)*d) for x in g])
        lo=[0]*n
        for i in range(n):  # lower bound via simple scan of LP-free: use 0..K window starting at 0
            pass
        import numpy as np
        ax=np.arange(K+1); Q=np.stack(np.meshgrid(*([ax]*n),indexing="ij"),-1).reshape(-1,n)
        R=np.array(rows,dtype=np.int64); ok=((Q@R[:,:n].T)+R[:,n]>=0).all(1); cnt=0
        for q in map(tuple,Q[ok].tolist()):
            if True:
                sig=2*q[0]+rr[0]; tau=2*q[1]+rr[1]; cc=[2*q[2+i]+rr[2+i] for i in range(3)]
                key=f'{2*sig} {2*tau} {cc[0]} {cc[1]} {cc[2]}'
                pts.setdefault(key,[]).append((cell,k,q)); cnt+=1
        meta.append((cell,k,cnt))
print('leaves',len(meta),'points',len(pts),flush=True)
for m in meta: print('leaf',*m)
inp='\n'.join(pts)+'\n'
out=subprocess.run(['wsl','bash','-c','cd /mnt/c/Users/fizaw/claudework/pr1963_local_out/diag && ./fev ev.txt'],input=inp,capture_output=True,text=True).stdout
res={}
for l in out.strip().split('\n'):
    a,b=l.split(' :'); d={int(x.split(':')[0]):int(x.split(':')[1]) for x in b.split()}
    res[a.strip()]=sum(G[h]*d.get(h,0) for h in G)
worst={}
for key,v in res.items():
    for cell,k,q in pts[key]:
        if (cell,k) not in worst or v<worst[(cell,k)][0]: worst[(cell,k)]=(v,key,q)
neg=[k for k,v in res.items() if v<0]
print('evaluated',len(res),'negative',len(neg))
for ck,(v,key,q) in sorted(worst.items()): print('min',ck[0],ck[1],'Delta',v,float(v),'at s t c =',key,'q',q)
print('NEG')
for key in sorted(neg,key=lambda k:res[k]):
    print('neg',key,float(res[key]),[(c,k,q) for c,k,q in pts[key]])
