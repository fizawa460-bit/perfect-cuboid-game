import sys,pickle,os,numpy as np
p=sys.argv[1]
sys.argv=['fill5.py','c6_%s.pkl'%p,'0','1']
src=open('/tmp/fill/fill5.py').read(); exec(src.split('# fingerprints of known covers')[0])
exec(open('/tmp/fill/qjudge.py').read().replace("if __name__=='__main__':","if False:"))
def judge_zs(zs,ds):
    Wd=np.array([complex(float(a),float(b)) for a,b in zs]); Wd=(Wd-complex(0.3137,0.2718))/(Wd-complex(-0.5772,1.4142))
    mu=np.mean(Wd); r=max(abs(Wd-mu)); out=[]
    for m0 in [wlstar.base(Wd)[1], mu+2j*r, mu-2*r]:
        try: W,R=run(zs,ds,m0,'1e-24'); out.append(judge_R2(R))
        except Exception as e: out.append(None)
    mins=min(abs(Wd[j]-Wd[k]) for j in range(6) for k in range(j+1,6))
    return out,mins
def zs_ds_from_quad(uq,odd):
    zs=[s for y in [2,3,4,5] for s in odd[y][0]]
    ds=('%.17e'%S.fixed[KD].real,'%.17e'%S.fixed[KD].imag) if KD<3 else uq[2*n+2+KD-3]
    return zs,ds
recs=[]
for f in pickle.load(open('qlist_%s.pkl'%p,'rb')):
    D=pickle.load(open(f,'rb')); recs.append((os.path.basename(f),D['tuple'],D['how'],D['u'],D['uq'],D['odd']))
for f in pickle.load(open('nlist_%s.pkl'%p,'rb')):
    D=pickle.load(open(f,'rb')); recs.append((os.path.basename(f),D['tuple'],'tuple(double tracker)',D['u'],None,None))
if p=='015444':
    for k,lst in pickle.load(open('/tmp/fill/unjudged_015444.pkl','rb')).items():
        f,i=lst[0]; x,an,au=pickle.load(open(f,'rb'))['covers'][i]
        u=to_u(np.array(x,complex),an); recs.append(('unjudged:'+f.split('/')[-2]+':%d'%i,k,'run cover',u,None,None))
OUTR=[]
for name,t,how,u,uq,odd in recs:
    if uq is None:
        r=qrun(S,ys,list(renorm(np.array([u]),B0)),[B0])[0]
        if not r[0]: print(name,'quad newton failed'); continue
        uq,odd=r[3],r[4]
    zs,ds=zs_ds_from_quad(uq,odd)
    res,mins=judge_zs(zs,ds); ok=[x for x in res if x and x[3][0]<1e-3]
    if not ok: print(name,'no valid judgement'); OUTR.append((name,t,how,None,mins)); continue
    taus=[x[1] for x in ok]; dt=max(abs(a-b) for a in taus for b in taus) if len(taus)>1 else float('nan')
    s=min(x[2] for x in ok)
    print(name,how,'minsep %.1e'%mins,'nbase %d'%len(ok),'dtau %.1e'%dt,'s %.1e'%s,'ratio %.1e'%(s/max(dt,1e-16)),'tau',np.round(taus[0],10),flush=True)
    OUTR.append((name,t,how,res,mins))
pickle.dump(OUTR,open('/tmp/fill/qjall_%s.pkl'%p,'wb'))
