# instance value (group 2001) == 840 * fev weighted value, at integer points inside the 12 cells (points taken from the failed leaves and random ones)
import pickle,glob,random,subprocess,sys,itertools,os
from fractions import Fraction as Fr
mem=pickle.load(open('groups_2001.pkl','rb'))[0][2001]
insts={os.path.basename(f)[:-4]:pickle.load(open(f,'rb')) for f in glob.glob('inst/*.pkl')}
def gv(g,y): return sum(Fr(g[i])*y[i] for i in range(5))+Fr(g[5])
def inst_val(terms,y):
    tot=0; B=4*max(y)+12
    for mu,nf,rows in terms:
        R=[(gv(g,y),c) for g,c in rows]
        if nf==0: cnt=1 if all(v>=0 for v,c in R) else 0
        elif nf==1: cnt=sum(1 for z in range(-B,B) if all(v-c[0]*z>=0 for v,c in R))
        else: cnt=sum(1 for z1 in range(-B,B) for z2 in range(-B,B) if all(v-c[0]*z1-c[1]*z2>=0 for v,c in R))
        tot+=mu*cnt
    return tot
random.seed(7); done=0; bad=0; per={}
SIG=[(a,b,d) for a in (1,-1) for b in (1,-1) for d in (1,-1)]
while done<int(sys.argv[1]):
    y=[random.randint(0,4),random.randint(0,4)]+sorted(random.randint(0,5) for _ in range(3)); r=[random.randint(0,1) for _ in range(5)]
    sig,tau=2*y[0]+r[0],2*y[1]+r[1]; cc=[2*y[2+i]+r[2+i] for i in range(3)]
    if not(cc[0]>=1 and cc[0]<=cc[1]<=cc[2]): continue
    s,t=2*sig,2*tau; hs=[2*(a*cc[0]+b*cc[1]+d*cc[2])-2 for a,b,d in SIG]
    if s+t in hs: continue
    nm=f'c1_{"".join(map(str,r))}_{"".join("1" if s+t-h>=2 else "0" for h in hs)}'
    if nm not in insts or per.get(nm,0)>=3: continue
    per[nm]=per.get(nm,0)+1; done+=1
    iv=inst_val(insts[nm][0],y)
    o=subprocess.run(['/home/user/s44/fast/fev2','/home/user/s44/fast/ev.txt'],input=f"{s} {t} {cc[0]} {cc[1]} {cc[2]}",capture_output=True,text=True).stdout
    d={int(k):int(v) for k,v in (x.split(':') for x in o.split(' :')[1].split())}
    tv=sum(Fr(w)*d.get(h,0) for h,w in mem.items())*840
    bad+=iv!=tv; print(nm,(s,t,*cc),iv==tv,flush=True)
print('checked',done,'mismatch',bad)
