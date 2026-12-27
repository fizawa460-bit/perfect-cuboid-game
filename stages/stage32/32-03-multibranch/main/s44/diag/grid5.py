import subprocess,itertools,sys
CM,SM=int(sys.argv[1]),int(sys.argv[2])
neg=0; zeros=[]; npts=0; worst=None
for c in itertools.combinations_with_replacement(range(1,CM+1),3):
    pts=[]; lines=[]
    for d in range(-SM,SM+1,2):
        s0,t0=max(d,0),max(-d,0); Ln=[]; j=0
        while s0+2*j<=SM and t0+2*j<=SM: Ln.append((s0+2*j,t0+2*j)+c); j+=1
        lines.append(Ln); pts+=Ln
    out=subprocess.run(['./fevn','ev5.txt','5'],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
    val={p:int(l.split(': ')[1].split()[0]) for p,l in zip(pts,out)}
    for Ln in lines:
        acc=0; nz=False
        for p in Ln:
            acc+=val[p]; npts+=1; nz=nz or val[p]!=0
            if acc<0: neg+=1; print('NEG',p,acc,flush=True)
            elif acc==0 and nz: zeros.append(p)
print('c sets up to',CM,'running sums',npts,'negative',neg,'zero (after a nonzero term)',len(zeros),zeros[:20])
