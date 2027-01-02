import sys,pickle,glob,os,numpy as np
sys.argv=['x']; exec(open('/tmp/fill/qleg.py').read())
fails=[]; single=[]
for fn in glob.glob('/tmp/fill/judgegen_j11*_*.pkl'):
    for f,r in pickle.load(open(fn,'rb')):
        if r is None: fails.append(f)
        elif r['nbase']<2: single.append(f)
D_='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/gen11_015554'
judged={os.path.basename(f) for fn in glob.glob('/tmp/fill/judgegen_j11*_*.pkl') for f,r in pickle.load(open(fn,'rb'))}
extra=[f for f in glob.glob(D_+'/leg_*.pkl') if os.path.basename(f) not in judged]
print('fails',len(fails),'single',len(single),'unjudged',len(extra))
out=[]
for f in fails+single+extra:
    D=pickle.load(open(f,'rb')); n=D['n']; prof=D['prof']
    S=sysfor(n,prof); ys_=list(S.ys); others=[2,3,4,5]; KD=[k for k in range(len(ys_)) if ys_[k]==1][0]
    zs=[s for y in others for s in D['odd'][y][0]]
    if any(D['odd'][y][1] for y in others) or len(zs)!=6: print(os.path.basename(f),'odd point at infinity'); out.append((f,None)); continue
    ds=('%.17e'%S.fixed[KD].real,'%.17e'%S.fixed[KD].imag)
    Wd=np.array([complex(float(a),float(b)) for a,b in zs]); Wd=(Wd-complex(0.3137,0.2718))/(Wd-complex(-0.5772,1.4142))
    mu=np.mean(Wd); rr=max(abs(Wd-mu)); res=[]
    for k in range(8):
        m0=mu+rr*(1.3+0.25*k)*np.exp(1j*(0.2+0.77*k))
        try: W,R=run(zs,ds,m0,'1e-20'); z=judge_R2(R); res.append(z) if z[3][0]<1e-3 else None
        except Exception: pass
    if not res: print(os.path.basename(f),'still none'); out.append((f,None)); continue
    ts=[canon_tau(z[1]) for z in res]; dt=max(abs(a-b) for a in ts for b in ts) if len(ts)>1 else np.nan
    d,form=cm_dist(ts[0],2890); mins=min(abs(Wd[j]-Wd[k]) for j in range(6) for k in range(j+1,6))
    print(os.path.basename(f),'nbase %d dtau %.1e cmdist %.2e minsep %.1e'%(len(res),dt,d,mins),flush=True)
    out.append((f,dict(N=1100,fmax=2890,tau=ts[0],dtau=dt,nbase=len(res),cmdist=d,form=form,minsep=mins,tuple=D['tuple'])))
pickle.dump(out,open('/tmp/fill/judgegen_fix11.pkl','wb'))
