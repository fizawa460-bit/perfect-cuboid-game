# independent re-run of the PC scan: integer points (q in 0..K)^5 of each failed leaf, group-2000 Δ by fev2
import sys,glob,os,pickle,subprocess,math
import numpy as np
from fractions import Fraction as Fr
FAIL=sys.argv[1]; K=int(sys.argv[2]); n=5
W={g:Fr(w) for g,w in pickle.load(open('/home/user/s44/f4p/groups_comb.pkl','rb'))[0][2000].items()}
ax=np.arange(K+1); Q=np.stack(np.meshgrid(*([ax]*n),indexing='ij'),-1).reshape(-1,n)
pts={}; leaves=0
for fn in sorted(glob.glob(FAIL+'/*.fail')):
    cell=os.path.basename(fn)[:-5]; rr=[int(x) for x in cell.split('_')[1]]
    for k,(rows,F) in enumerate(pickle.load(open(fn,'rb'))):
        leaves+=1
        R=[]
        for g in rows:
            d=1
            for x in g: d=d*Fr(x).denominator//math.gcd(d,Fr(x).denominator)
            R.append([int(Fr(x)*d) for x in g])
        R=np.array(R,dtype=np.int64); ok=((Q@R[:,:n].T)+R[:,n]>=0).all(1)
        for q in Q[ok].tolist():
            p=(2*(2*q[0]+rr[0]),2*(2*q[1]+rr[1]))+tuple(2*q[2+i]+rr[2+i] for i in range(3))
            pts.setdefault(p,[]).append((cell,k))
keys=list(pts)
out=subprocess.run(['/home/user/s44/fast/fev2','/home/user/s44/fast/ev.txt'],input='\n'.join(' '.join(map(str,p)) for p in keys),capture_output=True,text=True).stdout.strip().split('\n')
neg=[]; mn={}
for p,l in zip(keys,out):
    d={int(x.split(':')[0]):int(x.split(':')[1]) for x in l.split(' : ')[1].split()} if ' : ' in l else {}
    v=sum(W.get(g,0)*x for g,x in d.items())
    if v<0: neg.append(p)
    for ck in pts[p]: mn[ck]=min(mn.get(ck,v),v)
print('leaves',leaves,'points',len(keys),'negative',len(neg))
print('negative points lie on lines (s,t,c1):',sorted(set(p[:3] for p in neg)),'with c2==c3:',all(p[3]==p[4] for p in neg))
for ck in sorted(mn): print(ck, round(float(mn[ck]),1))
