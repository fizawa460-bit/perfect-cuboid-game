# far points in each failed leaf: random LP objectives with box q<=M, round, keep feasible, plus points along segments; Δ (group 2000) and total by fev2
import sys,glob,os,pickle,random,subprocess,re,itertools
from fractions import Fraction as Fr
FAIL=sys.argv[1]; M=int(sys.argv[2]); NDIR=int(sys.argv[3])
W={g:Fr(w) for g,w in pickle.load(open('/home/user/s44/c1y/groups_2001.pkl','rb'))[0][2001].items()}
n=5; random.seed(1)
def feas(rows,q): return all(sum(Fr(r[i])*q[i] for i in range(n))+Fr(r[n])>=0 for r in rows)
def lp(rows,d,M):
    L=["max: "+" + ".join(f"{d[i]} q{i}" for i in range(n))+";"]
    L+=[" + ".join(f"{float(r[i]):.12g} q{i}" for i in range(n))+f" >= {float(-Fr(r[n])):.12g};" for r in rows]
    L+=[f"q{i} <= {M};" for i in range(n)]+["int q0,q1,q2,q3,q4;"]
    o=subprocess.run(['lp_solve','-S3'],input="\n".join(L)+"\n",capture_output=True,text=True,timeout=60).stdout
    xs=dict((int(a),float(b)) for a,b in re.findall(r'^q(\d)\s+(\S+)',o,re.M))
    return [int(round(xs[i])) for i in range(n)] if len(xs)==n else None
pts={}
for fn in sorted(glob.glob(FAIL+'/*.fail')):
    cell=os.path.basename(fn)[:-5]; rr=[int(x) for x in cell.split('_')[1]]
    for k,(rows,F) in enumerate(pickle.load(open(fn,'rb'))):
        found=set()
        for t in range(NDIR):
            d=[random.randint(-3,3) for _ in range(n)]
            for Mx in (M//20,M//4,M):
                q=lp(rows,d,Mx)
                if q and feas(rows,q): found.add(tuple(q))
        for q in found:
            s=2*(2*q[0]+rr[0]); t_=2*(2*q[1]+rr[1]); c=[2*q[2+i]+rr[2+i] for i in range(3)]
            pts.setdefault((s,t_)+tuple(c),[]).append((cell,k,q))
keys=list(pts)
out=subprocess.run(['/home/user/s44/fast/fev2','/home/user/s44/fast/ev.txt'],input='\n'.join(' '.join(map(str,p)) for p in keys),capture_output=True,text=True).stdout.strip().split('\n')
worst={}
for p,l in zip(keys,out):
    d={int(x.split(':')[0]):int(x.split(':')[1]) for x in l.split(' : ')[1].split()} if ' : ' in l else {}
    v=sum(W.get(g,0)*x for g,x in d.items()); tot=sum(d.values())
    for cell,k,q in pts[p]:
        w=worst.get((cell,k))
        if w is None or v<w[0]: worst[(cell,k)]=(v,p,tot)
    if tot<0: print('TOTAL NEGATIVE',p,tot)
for ck,(v,p,tot) in sorted(worst.items()): print(ck[0],ck[1],'min group2000',round(float(v),1),'at',p,'total there',tot)
print('points',len(keys))
