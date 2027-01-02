import sys
sys.argv=['fill5.py','c6_015444.pkl','0','4']
SRC5=open('/tmp/fill/fill5.py').read(); src=SRC5
exec(SRC5.split('# fingerprints of known covers')[0])
exec(src.split("CAL=pickle.load(open(CALF,'rb')) if os.path.exists(CALF) else {}")[1].split("cfs=list(known)")[0]) if False else None
CALF=OUT+'/cal_'+b[:-4]+'.pkl'; CAL=pickle.load(open(CALF,'rb'))
exec(SRC5[SRC5.index("from orb import hmove as _hm"):SRC5.index("t0=time.time(); tried=set()")])
FINY=[y for y in ORDER if y!=1]
LIB=[(ym,yc,'in',ccw) for ym in FINY for yc in FINY if ym!=yc for ccw in (True,False)]
tgt=next(iter(missing)); jobs=[]
for lt in LIB:
    if pred_lt(list(known)[0],lt) is None: continue
    for c in known:
        if pred_lt(c,lt)==tgt: jobs.append((c,lt))
log('jobs to the last missing tuple',len(jobs),[j[1] for j in jobs])
import qwrap
for STEPv in [0.02]:
    STEP=STEPv
    for c,lt in jobs:
        U=renorm(np.array([known[c]]),B0); r=par_qrun(list(U),loop_cfgs(*lt))[0]
        log('STEP',STEPv,lt,'ok',r[0],'steps',r[1])
        if r[0]:
            t=tup_of(r[2])[0]; W,d=Wd_from(r[2],r[4]); f=fp(W,d)
            log('  tuple',t==tgt,'None' if t is None else '')
            if t==tgt or t is None:
                k=len(glob.glob(OUT+'/q_'+b[:-4]+'_*.pkl'))
                pickle.dump({'tuple':tgt,'u':r[2],'uq':r[3],'odd':r[4],'W':W,'d':d,'how':'tuple' if t==tgt else 'predicted(last)','src':c,'loop':lt,'key':CAL.get(('word',)+lt),'judge':None,'prof':prof},open(OUT+'/q_%s_%04d.pkl'%(b[:-4],k),'wb'))
                log('  saved'); sys.exit(0)
