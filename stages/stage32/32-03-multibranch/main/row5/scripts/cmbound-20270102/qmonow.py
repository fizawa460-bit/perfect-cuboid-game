import sys,subprocess,numpy as np,pickle,glob,os
sys.path.insert(0,'/tmp/g2/wk/speedup-20261118')
import monodromy as md
def qtuple(uq,n=10,prof=None):
    p=uq[:n+1]; q=uq[n+1:2*n+2]
    inp=str(n)+'\n'+'\n'.join(a+' '+b for a,b in p)+'\n'+'\n'.join(a+' '+b for a,b in q)+'\n'
    inp+='%.17e %.17e\n%.17e\n'%(md.W0.real,md.W0.imag,md.R)
    inp+='\n'.join('%.17e %.17e'%(v.real,v.imag) for _,v in md.FIN)+'\n'
    pc=np.array([complex(float(a),float(b)) for a,b in p]); qc=np.array([complex(float(a),float(b)) for a,b in q])
    r0=np.roots((pc-md.W0*qc)[::-1])
    r0=r0+1e-9*(np.arange(len(r0))+1)*np.exp(1j*np.arange(len(r0)))   # separate exact duplicates
    inp+='\n'.join('%.17e %.17e'%(z.real,z.imag) for z in r0)+'\n'
    out=subprocess.run(['/tmp/fill/q/qmono'],input=inp,capture_output=True,text=True,timeout=600).stdout.strip().split('\n')
    if out[0].startswith('FAIL'): return None,out[0]
    g={}
    for (y,_),line in zip(md.FIN,out): g[y]=[int(x) for x in line.split()]
    order=sorted([y for y,_ in md.FIN],key=lambda y: np.angle(dict(md.FIN)[y]-md.W0))
    P=list(range(n))
    for y in order: P=[g[y][P[x]] for x in range(n)]
    inv=[0]*n
    for x in range(n): inv[P[x]]=x
    g[1]=inv; t=tuple(tuple(g[y]) for y in range(6))
    if prof is not None and not md.check(t,prof): return None,'check failed'
    return md.canon(t)[0],'ok'
if __name__=='__main__':
    F='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/fill10/'
    import collections; C=collections.Counter()
    files=sorted(glob.glob(F+'q_c6_*.pkl'))
    seen=set()
    for f in files:
        D=pickle.load(open(f,'rb'))
        key=(tuple(D['prof']),D['tuple'])
        if key in seen: continue
        seen.add(key)
        t,msg=qtuple(D['uq'],prof=D['prof'])
        res='match' if t==D['tuple'] else ('fail:'+msg if t is None else 'DIFFERENT')
        C[(D['how'].split('(')[0],res)]+=1
        print(os.path.basename(f),D['how'],res,flush=True)
    print(C)
