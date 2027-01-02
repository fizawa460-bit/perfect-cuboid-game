# Build the compact reproduction bundle (gzip'd JSON, doubles written with repr => bit-exact round trip).
import sys, os, json, gzip, hashlib, pickle, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import symfix as F
GG='/tmp/gg2'; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'repro')
BINS={'gapB3':f'{GG}/fork_gapB/simple3.bin','gapB4':f'{GG}/fork_gapB/simple4.bin','gapB5':f'{GG}/fork_gapB/simple5.bin',
      'n8ord':f'{GG}/fork_gap624/simple2.bin','n8unord':f'{GG}/fork_gap624/simple2.bin','n24small':f'{GG}/fork_gap624/simple6.bin',
      't022222':f'{GG}/fork_gap624c_data/simple6_t022222.bin','t112222':f'{GG}/fork_gap624c_data/simple6_t112222.bin'}
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
def cov_json(cv): return dict(lab=[int(x) for x in cv['lab']],mult=[int(x) for x in cv['mult']],c=[[float(z.real),float(z.imag)] for z in cv['c']],r=[float(x) for x in cv['r']])
def simple_rec(cv): return np.array([[cv['c'][j].real,cv['c'][j].imag,cv['r'][j]] for j,k in enumerate(cv['mult']) if k==1],float)
man={}
for name in BINS:
    m,covs,need,sup,_=F.load(name); cfg=F.DATASETS[name]; N=2*m+4
    binb=np.frombuffer(open(BINS[name],'rb').read(),float).reshape(-1,N,3)
    for ci,cv in covs.items(): assert np.array_equal(binb[ci],simple_rec(cv)), (name,ci)   # bundle = gap input, bitwise
    B=dict(name=name,m=m,superseded=sup,covers={str(k):cov_json(v) for k,v in covs.items()},need={str(k):[list(t) for t in v] for k,v in need.items()},
           source=dict(gap_input_bin=os.path.basename(BINS[name]),gap_input_sha256=sha(BINS[name]),surv=os.path.basename(cfg['surv']),surv_sha256=sha(cfg['surv'])))
    fn=f'{OUT}/bundle_{name}.json.gz'; json.dump(B,gzip.open(fn,'wt'),separators=(',',':'))
    man[os.path.basename(fn)]=dict(covers=len(covs),legs=sum(len(v) for v in need.values()),bytes=os.path.getsize(fn))
    if cfg['kind']=='cert':   # all representatives, to rerun gapx from scratch
        CD=pickle.load(open(cfg['cert'],'rb')); reps=[]
        for k in CD['reps']:
            rec=CD['recs'][k]; reps.append(cov_json(dict(lab=rec['lab'],mult=rec['mult'],c=rec['c'],r=rec['r'])))
        R=dict(name=name,m=m,reps=reps,gap_input_sha256=sha(BINS[name]),surv_sha256=sha(cfg['surv']))
        fn=f'{OUT}/reps_{name}.json.gz'; json.dump(R,gzip.open(fn,'wt'),separators=(',',':'))
        man[os.path.basename(fn)]=dict(reps=len(reps),bytes=os.path.getsize(fn))
json.dump(man,open(f'{OUT}/MANIFEST.json','w'),indent=1); print(json.dumps(man,indent=1))
