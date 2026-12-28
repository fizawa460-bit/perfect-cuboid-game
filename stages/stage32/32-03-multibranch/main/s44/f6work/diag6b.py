import subprocess,sys
EV,NX,BIN,SM=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); cs=[tuple(map(int,x.split(','))) for x in sys.argv[5:]]
pts=[]; lines=[]
for c in cs:
    for d in range(-SM,SM+1,2):
        s0,t0=max(d,0),max(-d,0); L=[]; j=0
        while s0+2*j<=SM and t0+2*j<=SM: L.append((s0+2*j,t0+2*j)+c); j+=1
        lines.append(L); pts+=L
out=subprocess.run([BIN,EV,NX],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
val={p:int(l.split(': ')[1].split()[0]) for p,l in zip(pts,out)}
nd=sum(1 for p in pts if val[p]<0); nneg=0; worst=(0,None)
for L in lines:
    acc=0; pos=0
    for p in L:
        acc+=val[p]; pos+=max(val[p],0)
        if acc<0: nneg+=1
        if pos>0 and (pos-acc)/pos>worst[0]: worst=((pos-acc)/pos,p)
print('c',cs,'points',len(pts),'points with Δ<0',nd,'negative partial sums',nneg,'worst ratio',worst)
