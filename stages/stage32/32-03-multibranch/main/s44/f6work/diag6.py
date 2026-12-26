# diagonal partial sums of Δ from the axis (sufficient for A<=D in every box): sum_{j<=J} Δ(s0+2j, t0+2j) >= 0 ?
import subprocess,sys,itertools,random
random.seed(int(sys.argv[1])); NC=int(sys.argv[2]); CM=int(sys.argv[3]); SM=int(sys.argv[4]); EV=sys.argv[5]; NX=sys.argv[6]; BIN=sys.argv[7]
nf=int(NX)-2
cs=set()
while len(cs)<NC: cs.add(tuple(sorted(random.randint(1,CM) for _ in range(nf))))
pts=[]; lines=[]
for c in cs:
    for d in range(-SM,SM+1,2):
        s0,t0=max(d,0),max(-d,0); L=[]
        j=0
        while s0+2*j<=SM and t0+2*j<=SM: L.append((s0+2*j,t0+2*j)+c); j+=1
        lines.append(L); pts+=L
out=subprocess.run([BIN,EV,NX],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
val={}
for p,l in zip(pts,out): val[p]=int(l.split(': ')[1].split()[0]) if ' : ' in l or ': ' in l else 0
worst=None; nneg=0; nlines=0
for L in lines:
    acc=0; pos=0
    for p in L:
        v=val[p]; acc+=v; pos+=max(v,0)
        if acc<0: nneg+=1; print('NEG partial sum',p,acc)
        if pos>0:
            r=(pos-acc)/pos
            if worst is None or r>worst[0]: worst=(r,p)
    nlines+=1
print('c sets',len(cs),'diagonals',nlines,'negative partial sums',nneg,'worst (negative part)/(positive part)',worst)
