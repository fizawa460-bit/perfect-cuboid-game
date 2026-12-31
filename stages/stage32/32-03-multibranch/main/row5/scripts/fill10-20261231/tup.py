import sys,pickle,glob,collections,numpy as np
sys.path.insert(0,'/tmp/g2/wk/speedup-20261118')
import monodromy as md
S='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2'
b=sys.argv[1]; n=10
recs=[]
for f in sorted(glob.glob(S+'/run10*/'+b))+[S+'/covers10/'+b]:
    try: B=pickle.load(open(f,'rb'))
    except Exception: continue
    for k,(x,an,au) in enumerate(B['covers']):
        recs.append((f,k,np.array(x,complex)))
print(b,'covers',len(recs),flush=True)
out={}
for i in range(0,len(recs),40):
    ch=recs[i:i+40]; X=np.array([r[2] for r in ch]); p,q=X[:,:n+1],X[:,n+1:]
    try: tl=md.tuples(p,q)
    except Exception:
        tl=[]
        for k in range(len(ch)):
            try: tl.append(md.tuples(p[k:k+1],q[k:k+1])[0])
            except Exception: tl.append(None)
    for r,t in zip(ch,tl):
        cf=md.canon(t)[0] if t is not None else None
        out.setdefault(cf,[]).append((r[0],r[1]))
pickle.dump(out,open('tup_'+b,'wb'))
print(b,'distinct tuples',len([k for k in out if k is not None]),'none',len(out.get(None,[])),flush=True)
