# the 2 remaining leaves: piece A = leaf ∩ {q2>=2} by exact2d; piece B = leaf ∩ {q2<=1}: bounded, every integer point checked with fev2 (true value, group 2001)
import sys,os,pickle,subprocess,re,itertools
sys.path.insert(0,'/home/user/s44/c2N')
from fractions import Fraction as Fr
from exact2d import *
D='/home/claude/perfect-cuboid-game/stages/stage32/32-03-multibranch/main/s44/f5work/pcjob/pc_c1h/fail/'
W={g:Fr(w) for g,w in pickle.load(open('groups_2001.pkl','rb'))[0][2001].items()}
n=5
for cell in ['c1_00000_11111111','c1_01111_11111111']:
    rr=[int(x) for x in cell.split('_')[1]]
    terms,reg=pickle.load(open(f'inst/{cell}.pkl','rb')); T=gterms_to_q(terms,drop=())
    rows,F=pickle.load(open(D+cell+'.fail','rb'))[0]
    c=[tuple(Fr(x) for x in r) for r in rows]+reg_to_cons(reg,drop=())
    A=c+[(Fr(0),Fr(0),Fr(1),Fr(0),Fr(0),Fr(-2))]
    nodes,lv,fl,st=solve_any(T,A,5)
    print(cell,'piece q2>=2: leaves',lv,'fail',len(fl),'left',len(st),flush=True)
    B=c+[(Fr(0),Fr(0),Fr(-1),Fr(0),Fr(0),Fr(1))]
    ub=[]
    for i in range(n):
        L=[f"max: q{i};"]+[" + ".join(f"{float(r[j]):.12g} q{j}" for j in range(n))+f" >= {float(-r[n]):.12g};" for r in B]
        o=subprocess.run(['lp_solve','-S3'],input="\n".join(L)+"\n",capture_output=True,text=True).stdout
        if 'unbounded' in o: raise SystemExit('piece B unbounded')
        m=re.search(r'function:\s+(\S+)',o); ub.append(int(float(m.group(1))+1e-6) if m else -1)
    pts=[q for q in itertools.product(*[range(0,u+1) for u in ub]) if all(sum(r[i]*q[i] for i in range(n))+r[n]>=0 for r in B)]
    keys=[(2*(2*q[0]+rr[0]),2*(2*q[1]+rr[1]))+tuple(2*q[2+i]+rr[2+i] for i in range(3)) for q in pts]
    out=subprocess.run(['/home/user/s44/fast/fev2','/home/user/s44/fast/ev.txt'],input='\n'.join(' '.join(map(str,p)) for p in keys),capture_output=True,text=True).stdout.strip().split('\n') if keys else []
    vals=[sum(W.get(int(x.split(':')[0]),0)*int(x.split(':')[1]) for x in l.split(' : ')[1].split()) for l in out]
    print(cell,'piece q2<=1: box',ub,'integer points',len(pts),keys,'true values',[float(v) for v in vals],'all >=0',all(v>=0 for v in vals),flush=True)
