import subprocess,numpy as np,os,tempfile
QT='/tmp/fill/q/qtrack'
def fmt(z): return '%.17e %.17e'%(z.real,z.imag)
def qrun(S,ys,U,cfgs,n=10,timeout=None):
    lines=['%d %d'%(n,len(ys)),' '.join(str(int(y)) for y in ys)]
    lines+= [fmt(z) for z in S.fixed]; lines+=[fmt(z) for z in S.L]
    lines.append(str(len(cfgs)))
    for W in cfgs:
        lines.append(' '.join(fmt(W[y,0]) if W[y,1]!=0 else fmt(1+0j) for y in range(6)))
    lines.append(str(len(U)))
    for u in U: lines+=([x for x in u] if isinstance(u,list) else [fmt(z) for z in u])
    pr=subprocess.run([QT],input='\n'.join(lines)+'\n',capture_output=True,text=True,timeout=timeout)
    if os.environ.get('QDBG'): open('/tmp/fill/q/last_in.txt','w').write('\n'.join(lines)+'\n'); print(pr.stderr[:2000])
    out=pr.stdout.split('\n')
    res=[]; k=0; m=len(U[0]) if len(U) else 0
    for i in range(len(U)):
        st,steps=out[k].split(); k+=1
        v=[]
        for j in range(m):
            a,b=out[k].split(); k+=1; v.append((a,b))
        u=np.array([complex(float(a),float(b)) for a,b in v])
        odd=None
        if st=='1':
            odd={}
            for y in range(6):
                parts=out[k].split(); k+=1; deg=int(parts[3]); ninf=int(parts[5]); zs=[]
                for j in range(deg):
                    a,b=out[k].split(); k+=1; zs.append((a,b))
                odd[y]=(zs,ninf)
        res.append((st=='1',int(steps),u,v,odd))
    return res
