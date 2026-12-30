import numpy as np, sys, pickle, glob, os, time, collections
sys.path.insert(0,'/tmp/g2')
src=open('/tmp/g2/jvals.py').read(); src=src[:src.index('PAIRS =')]; exec(src)
from periods import complement_test
import periods as PP
S='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2'
TG={'c6_015435.pkl':80,'c6_015444.pkl':555,'c6_015453.pkl':80,'c6_015543.pkl':80}
fp=pickle.load(open('/tmp/g2/fp10.pkl','rb'))
exec(open('/tmp/g2/cfp.py').read().split('for f in sorted')[0])
reps={b:[] for b in TG}
for b in TG:
    for c in pickle.load(open('/tmp/g2/cfp_'+b,'rb')):
        if c is None or not np.isfinite(c): continue
        if not any(abs(c-d)<=1e-7*max(1,abs(d)) for d in reps[b]): reps[b].append(c)
def ckey(an): return tuple(sorted(np.round(np.concatenate([np.array(an[y][1],complex) for y in range(6)]),6).tolist(),key=lambda z:(z.real,z.imag)))
seen={b:set() for b in TG}
for b in TG:
    A=pickle.load(open(S+'/covers10/'+b,'rb'))
    for x,an,au in A['covers']: seen[b].add(ckey(an))
LOG=open(S+'/covers10/loop10.log','a')
def analyse(x,an,n):
    crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    mobL=lambda z: complex((z-R1)/(z-R2))
    W=np.array([mobL(RF.polish_root(a_,b_,y,z)) for y in [2,3,4,5] for z in an[y][0]])
    kd=[k for k in range(len(ysl)) if ysl[k]==(0 if an[0][1] else 1)][0]
    d=mobL(cr_[kd]); return W,d,rs_
while True:
    for b in TG:
        newcov=[]
        for src in glob.glob(S+'/run10*/'+b):
            try: B=pickle.load(open(src,'rb'))
            except Exception: continue
            for t,cv in zip(B['tuples'],B['covers']):
                k=ckey(cv[1])
                if k not in seen[b]: seen[b].add(k); newcov.append((t,cv))
        if not newcov: continue
        A=pickle.load(open(S+'/covers10/'+b,'rb'))
        for t,cv in newcov:
            x,an,au=cv
            try:
                W,d,rs=analyse(x,an,10); j=jE2(W,d)
            except Exception as e:
                LOG.write('ERR %s %s\n'%(b,e)); continue
            A['covers'].append(cv); A['tuples'].append(t); fp[b].append(j)
            try: cc=cinv(x,an)
            except Exception: cc=None
            if cc is None or any(abs(cc-c)<=1e-7*max(1,abs(c)) for c in reps[b]): continue
            reps[b].append(cc)
            res=complement_test(W,d,D=1,N=6000)
            if (not res['ok']) or (not res['om1_CM_Qi']):
                PP.TOLR=1e-7; res=complement_test(W,d,D=1,N=6000); PP.TOLR=None
            st='OK' if res['ok'] and not res['comp_CM'] else ('HIT' if res['ok'] else 'FAIL')
            LOG.write('%s %s idx %d j %s %s\n'%(st,b,len(A['covers'])-1,j,res.get('tau2')))
        pickle.dump(A,open(S+'/covers10/'+b+'.tmp','wb')); os.replace(S+'/covers10/'+b+'.tmp',S+'/covers10/'+b)
        pickle.dump(fp,open('/tmp/g2/fp10.pkl','wb'))
    LOG.write('%s distinct %s total %d\n'%(time.strftime('%H:%M:%S',time.gmtime()),{b:len(r) for b,r in reps.items()},sum(len(r) for r in reps.values()))); LOG.flush()
    time.sleep(240)
