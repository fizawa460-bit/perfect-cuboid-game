import sys,subprocess,itertools
sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4])
tot=0;fails=0
for cs in itertools.combinations_with_replacement(range(1,cmax+1),k):
    out=subprocess.run(['./latc',sk,str(S)]+[str(c) for c in cs],capture_output=True,text=True).stdout
    M={}
    for l in out.split('\n'):
        if l: s,t,v=map(int,l.split()); M[(s,t)]=v
    g=lambda s,t:M.get((s,t),0)
    f=0
    for t in range(0,S-1,2):
        acc=0
        for s in range(0,S-1,2):
            acc+=g(s+1,t+1)-g(s,t)
            if acc<0: f+=1
    tot+=1
    if f: fails+=1; print('FAIL',cs,f,flush=True)
print('rests',tot,'with fails',fails)
