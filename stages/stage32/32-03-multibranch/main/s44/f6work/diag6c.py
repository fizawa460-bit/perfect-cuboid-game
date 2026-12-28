import subprocess,sys
EV,NX,BIN,SM=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); c=tuple(map(int,sys.argv[5].split(','))); ds=[int(x) for x in sys.argv[6].split(',')]
pts=[]; lines=[]
for d in ds:
    s0,t0=max(d,0),max(-d,0); L=[]; j=0
    while s0+2*j<=SM and t0+2*j<=SM: L.append((s0+2*j,t0+2*j)+c); j+=1
    lines.append(L); pts+=L
out=subprocess.run([BIN,EV,NX],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
val={p:int(l.split(': ')[1].split()[0]) for p,l in zip(pts,out)}
for d,L in zip(ds,lines):
    acc=0; mn=None; negs=0
    for p in L:
        acc+=val[p]; negs+=val[p]<0
        if mn is None or acc<mn[0]: mn=(acc,p)
    print('c',c,'diagonal s-t =',d,'points with Δ<0',negs,'min running sum',mn[0],'at',mn[1][:2],'final',acc)
